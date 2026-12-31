"""A tiny inference engine. It runs a small open model on a laptop CPU, and it can be read in one sitting.

    python labs/tiny-engine/tiny_engine.py --prompt "Why is the sky blue?"

Page 3.17 (docs/part-3-frameworks/3.17-tiny-engine.md) walks through it. The file is in the order of the page:

    1. The model          turns tokens into odds for the next token
    2. The memory         keeps the model's notes (the KV cache) in small pages, and finds old ones again
    3. The guessers       propose several tokens ahead (speculative decoding)
    4. The template       allows only tokens that fit a given form (structured output)
    5. The engine         plans each step: who gets how many tokens

Every idea is a switch in `Engine(...)`, so its effect can be measured alone: see measure.py. Only numpy is needed, plus the
`tokenizers` package to turn text into tokens. What is missing against a real engine stands in README.md.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import time
import urllib.request
from collections import OrderedDict, deque
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

HUB = "https://huggingface.co/HuggingFaceTB/SmolLM2-{}-Instruct/resolve/{}/{}"
VERSION = {"135M": "12fd25f77366fa6b3b4b768ec3050bf629380bac", "360M": "a10cc1512eabd3dde888204e902eca88bddb4951"}      # Apache 2.0
CACHE = Path.home() / ".cache/tiny-engine"
PAGE = 16                                          # tokens in one page of notes. vLLM 0.36.0 uses 64


# ---------------------------------------------------------------------------------------------------------------------
# 1. THE MODEL
# ---------------------------------------------------------------------------------------------------------------------
def normalize(x, weight, eps):
    """Bring every row to the same size, so that no layer shouts louder than the others."""
    return x / np.sqrt((x * x).mean(-1, keepdims=True) + eps) * weight


def softmax(x):
    """Turn scores into shares that add up to one."""
    x = np.exp(x - x.max(-1, keepdims=True))
    return x / x.sum(-1, keepdims=True)


class Model:
    """The Llama design: the same few steps, repeated in every layer."""

    def __init__(self, config, weights):
        self.layers, self.heads = config["num_hidden_layers"], config["num_attention_heads"]
        self.groups = config["num_key_value_heads"]                        # heads that share one set of notes
        self.size = config["hidden_size"] // self.heads                    # numbers in one head
        self.eps, self.w = config["rms_norm_eps"], weights
        self.dtype = weights["model.embed_tokens.weight"].dtype
        self.waves = 1.0 / config["rope_theta"] ** (np.arange(0, self.size, 2) / self.size)

    @classmethod
    def load(cls, size="135M"):
        """Read a model file. The format starts with a table of contents; after it come the numbers, 16 bits each."""
        folder = CACHE / size
        for name in ("config.json", "tokenizer.json", "model.safetensors"):
            if not (folder / name).exists():
                folder.mkdir(parents=True, exist_ok=True); print("downloading", name)
                urllib.request.urlretrieve(HUB.format(size, VERSION[size], name), folder / name)
        raw = np.memmap(folder / "model.safetensors", np.uint8, "r")
        length = int.from_bytes(raw[:8].tobytes(), "little")
        contents, weights = json.loads(raw[8:8 + length].tobytes()), {}
        for name, entry in contents.items():
            if name != "__metadata__":
                a, b = entry["data_offsets"]
                half = raw[8 + length + a:8 + length + b].view(np.uint16).astype(np.uint32)
                weights[name] = (half << 16).view(np.float32).reshape(entry["shape"])      # BF16 is the front half of a 32-bit number
        return cls(json.loads((folder / "config.json").read_text()), weights)

    @classmethod
    def random(cls, vocab=300, layers=2, heads=4, groups=2, size=8, seed=0):
        """A model that has learned nothing. The tests use it, so that they need no download."""
        r, width = np.random.default_rng(seed), heads * size
        shapes = dict(q=(width, width), k=(groups * size, width), v=(groups * size, width), o=(width, width))
        w = {"model.embed_tokens.weight": r.normal(size=(vocab, width)), "model.norm.weight": np.ones(width)}
        for i in range(layers):
            p = f"model.layers.{i}."
            w |= {f"{p}self_attn.{n}_proj.weight": r.normal(size=s) / width ** .5 for n, s in shapes.items()}
            w |= {f"{p}mlp.{n}_proj.weight": r.normal(size=s) / width ** .5 for n, s in (("gate", (4 * width, width)), ("up", (4 * width, width)), ("down", (width, 4 * width)))}
            w |= {f"{p}{n}_layernorm.weight": np.ones(width) for n in ("input", "post_attention")}
        return cls(dict(num_hidden_layers=layers, num_attention_heads=heads, num_key_value_heads=groups, hidden_size=width, rms_norm_eps=1e-5, rope_theta=10000), w)

    def rotate(self, x, positions):
        """Mark each token with its place in the text, by turning pairs of numbers like the hands of a clock."""
        angle = positions[:, None] * self.waves
        cos, sin = (np.concatenate([f(angle)] * 2, -1)[:, None].astype(self.dtype) for f in (np.cos, np.sin))
        a, b = np.split(x, 2, -1)
        return x * cos + np.concatenate([-b, a], -1) * sin

    def run(self, pieces, memory):
        """One step. `pieces` is a list of (tokens, start, table): new tokens of one request, their place in its text, and its pages.

        The tokens of all requests go through the large multiplications together. Only in the attention step does each request
        look at its own notes. Orca (2022) called this selective batching. Returns one row of odds for every new token.
        """
        w, H, G, S = self.w, self.heads, self.groups, self.size
        x = w["model.embed_tokens.weight"][np.concatenate([np.asarray(t) for t, _, _ in pieces])]
        places = np.concatenate([np.arange(s, s + len(t)) for t, s, _ in pieces])
        for i in range(self.layers):
            p = f"model.layers.{i}."
            h = normalize(x, w[p + "input_layernorm.weight"], self.eps)
            q = self.rotate((h @ w[p + "self_attn.q_proj.weight"].T).reshape(-1, H, S), places)
            k = self.rotate((h @ w[p + "self_attn.k_proj.weight"].T).reshape(-1, G, S), places)
            v = (h @ w[p + "self_attn.v_proj.weight"].T).reshape(-1, G, S)
            out, at = np.empty((len(x), H * S), x.dtype), 0
            for tokens, start, table in pieces:                            # each request, with its own notes
                n = len(tokens); here = slice(at, at + n); at += n
                memory.write(i, table, start, k[here], v[here])
                K, V = memory.read(i, table, start + n)                    # (groups, all tokens so far, size)
                ask = q[here].reshape(n, G, H // G, S).transpose(1, 2, 0, 3).reshape(G, -1, S)
                score = (ask @ K.transpose(0, 2, 1) / S ** .5).reshape(G, H // G, n, start + n)
                if n > 1:                                                  # nobody may look at later tokens
                    score += np.triu(np.full((n, start + n), -1e9, x.dtype), start + 1)
                found = softmax(score) @ V[:, None]
                out[here] = found.transpose(2, 0, 1, 3).reshape(n, H * S)
            x = x + out @ w[p + "self_attn.o_proj.weight"].T
            h = normalize(x, w[p + "post_attention_layernorm.weight"], self.eps)
            gate = h @ w[p + "mlp.gate_proj.weight"].T
            x = x + (gate / (1 + np.exp(-gate)) * (h @ w[p + "mlp.up_proj.weight"].T)) @ w[p + "mlp.down_proj.weight"].T
        return x

    def odds(self, x):
        """Scores for every word in the vocabulary, for the given rows."""
        return normalize(x, self.w["model.norm.weight"], self.eps) @ self.w["model.embed_tokens.weight"].T


# ---------------------------------------------------------------------------------------------------------------------
# 2. THE MEMORY
# ---------------------------------------------------------------------------------------------------------------------
class Memory:
    """Room for the notes of all requests, cut into pages. A request holds a table: the list of its pages, in order."""

    def __init__(self, model, pages, reuse=False):
        shape = (model.layers, model.groups, pages * PAGE, model.size)
        self.k, self.v = np.zeros(shape, model.dtype), np.zeros(shape, model.dtype)
        self.free = list(range(pages))[::-1]                               # empty pages
        self.reuse, self.users = reuse, [0] * pages                        # how many requests hold each page
        self.name_of, self.page_of = {}, {}                                # page <-> fingerprint of its text
        self.idle = OrderedDict()                                          # finished pages that still remember; oldest first
        self.pages = pages

    def room(self):
        return len(self.free) + len(self.idle)

    def take(self, count, together=False):
        """Hand out pages, or None if there is no room. An idle page is wiped only when nothing else is left."""
        if together:                                                       # one unbroken stretch, as before PagedAttention
            free = sorted(self.free)
            for i in range(len(free) - count + 1):
                if free[i + count - 1] - free[i] == count - 1:
                    run = free[i:i + count]; self.free = [p for p in self.free if p not in set(run)]
                    for p in run:
                        self.users[p] = 1
                    return run
            return None
        if self.room() < count:
            return None
        got = []
        for _ in range(count):
            if self.free:
                p = self.free.pop()
            else:
                p, _ = self.idle.popitem(last=False)                       # the page unused for longest
                del self.page_of[self.name_of.pop(p)]
            self.users[p] = 1; got.append(p)
        return got

    def give_back(self, table):
        """A request is done with its pages. Named pages stay readable until somebody needs the room."""
        for p in reversed(table):                                          # the end of a text is forgotten before its start
            self.users[p] -= 1
            if self.users[p] == 0:
                if p in self.name_of:
                    self.idle[p] = True
                else:
                    self.free.append(p)

    def names(self, tokens):
        """Fingerprints of the full pages. Each covers its own tokens and everything before them."""
        chain, out = b"", []
        for i in range(0, len(tokens) - PAGE + 1, PAGE):
            chain = hashlib.sha256(chain + np.asarray(tokens[i:i + PAGE], np.int32).tobytes()).digest(); out.append(chain)
        return out

    def find(self, tokens):
        """Pages that already hold the opening of this text. At least one token is always left to compute."""
        table = []
        for name in self.names(tokens[:-1]) if self.reuse else ():
            p = self.page_of.get(name)
            if p is None:
                break
            table.append(p)
        for p in table:
            self.users[p] += 1; self.idle.pop(p, None)
        return table

    def remember(self, tokens, table, done):
        """Name every page that is now full, so that later requests can find it."""
        if self.reuse:
            for name, p in zip(self.names(tokens[:done]), table):
                if p not in self.name_of and name not in self.page_of:
                    self.name_of[p] = name; self.page_of[name] = p

    def where(self, table, a, b):
        """The places of tokens a to b. One slice if the pages lie in a row, else a list."""
        first = table[a // PAGE]
        used = table[a // PAGE:(b - 1) // PAGE + 1]
        if used == list(range(first, first + len(used))):
            return slice(first * PAGE + a % PAGE, first * PAGE + a % PAGE + b - a)
        t = np.arange(a, b)
        return np.asarray(table)[t // PAGE] * PAGE + t % PAGE

    def write(self, layer, table, start, k, v):
        at = self.where(table, start, start + len(k))
        self.k[layer][:, at], self.v[layer][:, at] = k.transpose(1, 0, 2), v.transpose(1, 0, 2)

    def read(self, layer, table, end):
        at = self.where(table, 0, end)
        return self.k[layer][:, at], self.v[layer][:, at]


# ---------------------------------------------------------------------------------------------------------------------
# 3. THE GUESSERS
# ---------------------------------------------------------------------------------------------------------------------
class CopyGuesser:
    """Guess that the text goes on as it did the last time the same three tokens appeared. Costs nothing."""

    def __init__(self, look=3, ahead=8):
        self.look, self.ahead = look, ahead

    def guess(self, request):
        t, n = request.tokens, self.look
        for i in range(len(t) - n - 1, -1, -1):
            if t[i:i + n] == t[-n:]:
                return t[i + n:i + n + self.ahead]
        return []


class SmallModelGuesser:
    """Let a smaller model write a few tokens ahead. It keeps notes of its own."""

    def __init__(self, model, ahead=4, pages=256):
        self.model, self.ahead, self.memory, self.seen = model, ahead, Memory(model, pages), {}

    def guess(self, request):
        table, old = self.seen.get(request.number, ([], []))
        tokens, out = list(request.tokens), []
        need = -(-(len(tokens) + self.ahead) // PAGE) - len(table)
        table = table + (self.memory.take(need) if need > 0 else [])
        done = next((i for i, (a, b) in enumerate(zip(old, tokens)) if a != b), min(len(old), len(tokens)))
        done = min(done, len(tokens) - 1)                                  # notes after a wrong guess are worthless
        for _ in range(self.ahead):
            x = self.model.run([(tokens[done:], done, table)], self.memory); done = len(tokens)
            out.append(int(self.model.odds(x[-1:])[0].argmax())); tokens.append(out[-1])
        self.seen[request.number] = (table, tokens[:done])
        return out

    def forget(self, request):
        self.memory.give_back(self.seen.pop(request.number, ([], []))[0])


# ---------------------------------------------------------------------------------------------------------------------
# 4. THE TEMPLATE
# ---------------------------------------------------------------------------------------------------------------------
TEXT, NUMBER = "text", "number"


class Template:
    """A form with gaps, such as  '{"city": "' TEXT '", "people": ' NUMBER '}'.  A gap can also be a list of allowed words.

    The place in the form is a pair (part, how far we are in it). For each place we work out once which tokens may come next.
    """

    def __init__(self, parts, vocabulary, end):
        self.parts = [(p,) if isinstance(p, str) and p not in (TEXT, NUMBER) else p for p in parts]      # fixed text is a choice of one
        self.vocabulary, self.end, self.masks = vocabulary, end, {}

    def move(self, place, letter):
        """The place after one more letter, or None if the letter does not fit."""
        part, soFar = place
        if part == len(self.parts):
            return None
        p = self.parts[part]
        if p in (TEXT, NUMBER):
            ends = {w[0] for w in self.parts[part + 1]}                    # the first letter of what follows closes the gap
            if letter in ends and soFar:
                return self.move((part + 1, ""), letter)
            fits = letter in "0123456789" and soFar != "0" and len(soFar) < 9 if p == NUMBER else letter.isprintable() and letter not in '"\\'      # JSON does not allow 007
            return (part, soFar + letter if p == NUMBER else "x") if fits else None
        word = soFar + letter
        if word in p:
            return (part + 1, "")
        return (part, word) if any(w.startswith(word) for w in p) else None

    def after(self, place, token):
        for letter in self.vocabulary[token]:
            place = place and self.move(place, letter)
        return place

    def mask(self, place):
        """Which tokens may come next: a row of true and false, one for each word of the vocabulary."""
        if place not in self.masks:
            ok = np.zeros(len(self.vocabulary), bool)
            if place[0] == len(self.parts):
                ok[self.end] = True
            else:
                for t, word in enumerate(self.vocabulary):
                    ok[t] = bool(word) and t != self.end and self.after(place, t) is not None
            self.masks[place] = ok
        return self.masks[place]


# ---------------------------------------------------------------------------------------------------------------------
# 5. THE ENGINE
# ---------------------------------------------------------------------------------------------------------------------
@dataclass(eq=False)
class Request:
    number: int
    tokens: list                                                           # the prompt, and later the answer behind it
    limit: int                                                             # longest answer
    template: Template | None = None
    prompt: int = 0
    done: int = 0                                                          # tokens whose notes are in memory
    table: list = field(default_factory=list)
    place: tuple = (0, "")
    reused: int = 0
    guessed: int = 0
    kept: int = 0
    finished: bool = False
    times: list = field(default_factory=list)                              # when each token of the answer was ready

    @property
    def answer(self):
        return self.tokens[self.prompt:]


class Engine:
    """Plans and runs one step after another until every request has its answer.

    cache       keep the notes between steps. Without it, everything is read again for every token
    batching    "one": one request at a time. "group": a group starts and ends together. "continuous": seats are refilled at once
    seats       requests that may run at the same time
    reserve     give each request one unbroken stretch, with room for so many tokens of answer. 0: hand out pages as the text grows
    reuse       find the notes of earlier requests that began with the same text
    budget      most tokens in one step. A long prompt is cut to fit, so that others can go on writing
    guesser     proposes tokens ahead. The model checks them all in one step
    """

    def __init__(self, model, pages=256, cache=True, batching="continuous", seats=8, reserve=0, reuse=False, budget=512, guesser=None, end=2):
        self.model, self.memory = model, Memory(model, pages, reuse)
        self.cache, self.batching, self.seats = cache, batching, 1 if batching == "one" else seats
        self.reserve, self.budget, self.guesser, self.end = reserve, budget, guesser, end
        self.waiting, self.running, self.finished = deque(), [], []
        self.log = []                                                      # one line for each step: seats taken, tokens, pages in use
        self.evicted, self.lost = 0, 0                                     # requests sent away, and tokens that had to be read twice

    def add(self, tokens, limit=64, template=None):
        r = Request(len(self.waiting) + len(self.running) + len(self.finished), list(tokens), limit, template, prompt=len(tokens))
        self.waiting.append(r)
        return r

    # ---- planning -------------------------------------------------------------------------------------------------
    def grow(self, r, end):
        """Make sure that request r has pages up to token `end`. If memory is full, the request admitted last must leave."""
        need = -(-end // PAGE) - len(r.table)
        while need > 0:
            got = self.memory.take(need)
            if got is not None:
                r.table += got
                return True
            last = self.running[-1]
            self.running.pop(); self.memory.give_back(last.table)
            self.lost += last.done; last.table, last.done = [], 0          # its notes are lost; its text is not
            self.waiting.appendleft(last); self.evicted += 1
            if last is r:
                return False
        return True

    def admit(self):
        """Give free seats to waiting requests, as long as there is room for them."""
        if self.batching == "group" and self.running:                      # a group must end together
            return
        while self.waiting and len(self.running) < self.seats:
            r = self.waiting[0]
            if self.reserve:
                table = self.memory.take(-(-(r.prompt + max(self.reserve, r.limit)) // PAGE), together=True)
                if table is None:
                    if not self.running:
                        raise MemoryError("this request can never fit")
                    return
                r.table = table
            else:
                r.table = self.memory.find(r.tokens)
                r.done = len(r.table) * PAGE; r.reused = max(r.reused, r.done)
                promised = sum(max(0, -(-len(q.tokens) // PAGE) - len(q.table)) for q in self.running)      # pages that others will take in this very step
                if self.memory.room() < -(-len(r.tokens) // PAGE) - len(r.table) + promised + len(self.running):      # and a spare page for each neighbor
                    self.memory.give_back(r.table); r.table, r.done = [], 0
                    if not self.running:
                        raise MemoryError("this request can never fit")
                    return
            self.running.append(self.waiting.popleft())

    def plan(self):
        """Who gets how many tokens in this step? Writers go first with one token each. Readers share what is left."""
        self.admit()
        plan, left = [], self.budget
        for r in sorted(self.running, key=lambda r: len(r.tokens) - r.done > 1):
            if r not in self.running or r.finished:                        # it has just lost its seat, or it waits for its group
                continue
            if not self.cache:
                r.done = 0
            known, guess = len(r.tokens) - r.done, []
            if self.guesser and known == 1 and not r.template:
                guess = self.guesser.guess(r)[:max(0, r.limit - len(r.answer) - 1)]
            n = min(known, left) if self.cache else known
            if n <= 0 or not (self.reserve or self.grow(r, r.done + n + len(guess))):
                continue
            plan.append((r, r.tokens[r.done:r.done + n] + guess, guess)); left -= n
        return [(r, t, g) for r, t, g in plan if r in self.running]        # somebody planned early may have been sent away later

    # ---- running --------------------------------------------------------------------------------------------------
    def choose(self, r, scores):
        """The likeliest token, or the likeliest one that the template allows."""
        if r.template:
            scores = np.where(r.template.mask(r.place), scores, -np.inf)
        return int(scores.argmax())

    def step(self):
        """Plan, run the model once, and record what came out. Returns False when there is nothing left to do."""
        work = self.plan()
        if not work:
            return bool(self.waiting or any(not r.finished for r in self.running))
        rows = self.model.run([(t, r.done, r.table) for r, t, _ in work], self.memory)
        wanted, at = [], 0                                                 # scores are needed only where a text ends
        for r, tokens, guess in work:
            at += len(tokens); ends = r.done + len(tokens) - len(guess) == len(r.tokens)
            wanted += range(at - len(guess) - 1, at) if ends else ()
        scores, now, i = self.model.odds(rows[wanted]) if wanted else None, time.perf_counter(), 0
        self.log.append((sum(not r.finished for r in self.running), sum(len(t) for _, t, _ in work), self.memory.pages - self.memory.room()))
        for r, tokens, guess in work:
            r.done += len(tokens) - len(guess)
            if r.done < len(r.tokens):                                     # a long prompt, not yet read to its end
                continue
            for j, g in enumerate([*guess, None]):                         # check the guesses one after the other
                token = self.choose(r, scores[i + j])
                self.record(r, token, now)
                if token != g or r.finished:                               # the first wrong guess is replaced by the right token
                    break
                r.done += 1; r.kept += 1
            i += len(guess) + 1; r.guessed += len(guess)
            self.memory.remember(r.tokens, r.table, r.done)
        self.leave()
        return True

    def record(self, r, token, now):
        r.tokens.append(token); r.times.append(now)
        if r.template:
            r.place = r.template.after(r.place, token) if token != self.end else r.place
        r.finished = token == self.end or len(r.answer) >= r.limit

    def leave(self):
        """Finished requests free their seats and pages. In a group, everyone waits for the slowest."""
        if self.batching == "group" and not all(r.finished for r in self.running):
            return
        for r in [r for r in self.running if r.finished]:
            self.running.remove(r); self.finished.append(r); self.memory.give_back(r.table)
            if hasattr(self.guesser, "forget"):
                self.guesser.forget(r)

    def run(self):
        """Run until all answers are written. Returns the seconds it took."""
        start = time.perf_counter()
        while self.step():
            pass
        self.finished.sort(key=lambda r: r.number)
        return time.perf_counter() - start


# ---------------------------------------------------------------------------------------------------------------------
# TEXT IN, TEXT OUT
# ---------------------------------------------------------------------------------------------------------------------
class Words:
    """Turns text into tokens and back, with the model's own dictionary."""

    def __init__(self, size="135M"):
        from tokenizers import Tokenizer
        t = Tokenizer.from_file(str(CACHE / size / "tokenizer.json"))
        self.t = t.compile() if hasattr(t, "compile") else t   # since version 1.0 of the library it must be built first

    def chat(self, question, system="You are a helpful AI assistant named SmolLM, trained by Hugging Face"):
        return self.t.encode(f"<|im_start|>system\n{system}<|im_end|>\n<|im_start|>user\n{question}<|im_end|>\n<|im_start|>assistant\n", add_special_tokens=False).ids

    def text(self, tokens):
        return self.t.decode(tokens)

    def vocabulary(self):
        """The letters of every token. Special tokens and broken letters count as empty."""
        words = [self.t.decode([i], skip_special_tokens=True) for i in range(self.t.get_vocab_size())]
        return ["" if "\ufffd" in w else w for w in words]


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Ask the tiny engine a question.")
    a.add_argument("--prompt", default="Why is the sky blue?"); a.add_argument("--limit", type=int, default=80)
    a = a.parse_args(); model = Model.load(); words = Words(); engine = Engine(model, reuse=True, guesser=CopyGuesser())
    r = engine.add(words.chat(a.prompt), a.limit); seconds = engine.run()
    print(words.text(r.answer)); print(f"\n{len(r.answer)} tokens in {seconds:.1f} seconds, {len(r.answer) / seconds:.0f} a second")
