"""Switches on one idea after another in the tiny engine and measures what each one does.

    python labs/tiny-engine/measure.py            # about two minutes, prints and writes results.json
    python labs/tiny-engine/measure.py batching   # one experiment

Counts (steps, tokens, empty seats) are the same on every run. Seconds depend on the machine, so each run is repeated and the middle is kept.
"""
import json
import os
import platform
import statistics as st
import sys
import time
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")                       # one processor core, so that runs can be compared
import numpy as np

import tiny_engine as T

HERE = Path(__file__).parent
QUESTIONS = ["Why is the sky blue?", "Name three uses of copper.", "What is a bank?", "Explain what a wafer is in one sentence.", "Who wrote Hamlet?", "Give me a tip for better sleep.",
             "What does a pump do?", "Why do leaves turn red?", "What is inflation?", "How far away is the moon?", "Name a prime number above ten.", "What is glass made of?"]
LENGTHS = [6, 30, 8, 18, 6, 36, 8, 24, 6, 12, 30, 8]                     # longest answers: uneven, like real ones
RULES = "You answer questions for the customers of a small hardware store. " + " ".join(f"Rule {i}: {t}" for i, t in enumerate((
    "Be polite and answer in at most two sentences.", "Never promise a delivery date.", "If a question is about paint, ask whether it is for indoors or outdoors.", "Prices are in dollars and do not include tax.",
    "The store opens at eight in the morning and closes at six in the evening, except on Sunday.", "Tools can be returned within thirty days if they were not used.", "Do not give advice on electrical work in the wall. Name a licensed electrician instead.",
    "If you do not know the answer, say so and offer to ask a colleague.", "Lumber is cut to size for free, up to ten cuts for each order.", "Mention the weekly special only if the customer asks for it."), 1))
STORY = ("The old harbor lies on the north side of the town. Every morning the fishing boats leave before sunrise and return around noon. The catch is sold in a long wooden hall next to the pier. "
         "In summer the hall is full of visitors, and the smell of fried fish hangs over the square. In winter only the regular buyers come, and the hall closes early.")
PLACES = ["Paris", "Tokyo", "a small village in the Alps", "Lagos", "Lima", "a town by the sea", "Oslo", "Cairo"]


TIMES = 3


def middle(run, times=0):
    """Run an experiment a few times. Counts must agree; the seconds are the middle of the runs."""
    r = [run() for _ in range(times or TIMES)]
    return {k: st.median(q[k] for q in r) if k.startswith("seconds") else r[0][k] for k in r[0]}


def remember(m, w):
    """1 and 2. Write 48 tokens with and without notes."""
    def go(cache):
        e = T.Engine(m, cache=cache); r = e.add(w.chat(QUESTIONS[0]), 48); s = e.run()
        return dict(seconds=s, steps=len(e.log), tokens_run=sum(q[1] for q in e.log), answer=w.text(r.answer))
    out = {n: middle(lambda: go(c)) for n, c in (("read everything again", False), ("keep notes", True))}
    out["same answer"] = out["keep notes"]["answer"] == out["read everything again"].pop("answer")
    return out


def batching(m, w):
    """3. Twelve questions, four seats: one at a time, in groups, and with seats refilled at once."""
    def go(kind):
        e = T.Engine(m, batching=kind, seats=4); q = [e.add(w.chat(t), n) for t, n in zip(QUESTIONS, LENGTHS)]; s = e.run(); seats = 1 if kind == "one" else 4
        return dict(seconds=s, steps=len(e.log), tokens_written=sum(len(r.answer) for r in q), seats_empty=round(1 - sum(x[0] for x in e.log) / seats / len(e.log), 3), taken=[x[0] for x in e.log], answers=[r.answer for r in q])
    out = {k: middle(lambda: go(k)) for k in ("one", "group", "continuous")}
    out["same answers"] = sum(a == b for a, b in zip(out["one"]["answers"], out["continuous"].pop("answers"))); out["one"].pop("answers"); out["group"].pop("answers")
    return out


def pages(m, w):
    """4. Memory for 512 tokens. A server that does not know the answers must guess how much room to keep. The longest answer here has 36 tokens."""
    def go(reserve, long=1, pages=32):
        e = T.Engine(m, pages=pages, seats=12, reserve=reserve); q = [e.add(w.chat(t), n * long) for t, n in zip(QUESTIONS, LENGTHS)]; s = e.run()
        return dict(seconds=s, steps=len(e.log), most_at_once=max(x[0] for x in e.log), evicted=e.evicted, tokens_read_twice=e.lost, tokens_written=sum(len(r.answer) for r in q), seats=[x[0] for x in e.log])
    out = {n: middle(lambda: go(c)) for n, c in (("one stretch each", 96), ("pages", 0))}
    out |= {f"stretches with room for {c}": middle(lambda: go(c), 1) for c in (48, 36)} | {"pages, long answers in little memory": middle(lambda: go(0, 3, 20), 1)}      # the last run must send somebody away
    out["seconds for one step"] = {}                                       # the price of paging: notes that do not lie in a row must be collected first
    for n, order in (("pages in a row", 1), ("pages scattered", -1)):
        memory = T.Memory(m, 80); table = sorted(memory.take(64))[::order]; m.run([([5] * 1000, 0, table)], memory); s = []
        for _ in range(15):
            a = time.perf_counter(); m.run([([7], 1000, table)], memory); s.append(time.perf_counter() - a)
        out["seconds for one step"][n] = st.median(s)
    return out


def reuse(m, w):
    """5. Six customers ask a question under the same store rules."""
    def go(on, seats=1):
        e = T.Engine(m, reuse=on, seats=seats); q = [e.add(w.chat(t, RULES), 8) for t in QUESTIONS[:6]]; s = e.run()
        return dict(seconds=s, prompt_tokens=[r.prompt for r in q], reused=[r.reused for r in q], tokens_run=sum(x[1] for x in e.log), answers=[r.answer for r in q])
    out = {n: middle(lambda: go(c)) for n, c in (("read again", False), ("reuse", True))}
    out["same answers"] = sum(a == b for a, b in zip(out["read again"].pop("answers"), out["reuse"].pop("answers")))
    out["reuse, but all six at once"] = {k: v for k, v in middle(lambda: go(True, 6), 1).items() if k != "answers"}                                 # nobody has read the rules yet
    return out


def chunks(m, w):
    """6. One request is writing when a long prompt arrives. How long is the writer interrupted?"""
    def go(budget):
        e = T.Engine(m, budget=budget, pages=400); r = e.add(w.chat(QUESTIONS[0]), 40)
        for _ in range(8):
            e.step()
        late = e.add(w.chat("Summarize: " + STORY * 6), 4); began = r.times[-1]; e.run(); gap = max(b - a for a, b in zip(r.times[7:], r.times[8:]))
        return dict(seconds_longest_pause=gap, seconds_first_word_of_the_long_one=late.times[0] - began, prompt=late.prompt, largest_step=max(q[1] for q in e.log))
    return {str(b): middle(lambda: go(b)) for b in (2048, 256, 64)}


def guess(m, w):
    """7. Guess ahead by copying: once where the answer repeats the prompt, once where it does not."""
    tasks = {"copy a text": "Repeat this text word for word: " + STORY, "free answer": QUESTIONS[0]}

    def go(task, guesser):
        e = T.Engine(m, guesser=guesser); r = e.add(w.chat(tasks[task]), 72); s = e.run()
        return dict(seconds=s, steps=len(e.log), tokens_written=len(r.answer), guessed=r.guessed, kept=r.kept, answer=r.answer)
    out = {t: {n: middle(lambda: go(t, g)) for n, g in (("plain", None), ("guess", T.CopyGuesser()))} for t in tasks}
    for t in out.values():
        t["same answer"] = t["plain"].pop("answer") == t["guess"].pop("answer")
    return out


def helper(m, w):
    """7b. Let the small model guess for its larger sister, which has 2.7 times as many weights. Downloads 0.7 GB. Not part of the normal run."""
    big = T.Model.load("360M")

    def go(guesser):
        e = T.Engine(big, guesser=guesser and guesser(m)); r = e.add(w.chat(QUESTIONS[0]), 48); s = e.run()
        return dict(seconds=s, steps=len(e.log), tokens_written=len(r.answer), guessed=r.guessed, kept=r.kept, answer=r.answer)
    out = {n: middle(lambda: go(g)) for n, g in (("plain", None), ("guess", T.SmallModelGuesser))}
    out["same answer"] = out["plain"].pop("answer") == out["guess"].pop("answer")
    return out


def template(m, w):
    """8. Ask for a small form in JSON, with and without a template. Once with a short question, once with one that states every rule."""
    form = T.Template(['{"place": "', T.TEXT, '", "season": "', ["spring", "summer", "autumn", "winter"], '", "days": ', T.NUMBER, "}"], w.vocabulary(), 2)
    asks = {"short question": 'Plan a trip to {}. Answer only with JSON with the keys "place", "season" and "days".',
            "all rules stated": 'Plan a trip to {}. Answer only with JSON with three keys: "place", "season" (one of spring, summer, autumn, winter) and "days" (a whole number).'}

    def go(ask, on):
        e = T.Engine(m); q = [e.add(w.chat(ask.format(p)), 60, form if on else None) for p in PLACES]; s = e.run(); readable = exact = 0
        for r in q:
            try:
                d = json.loads(w.text([t for t in r.answer if t != 2]))
            except ValueError:
                continue
            readable += 1; exact += isinstance(d, dict) and set(d) == {"place", "season", "days"} and d["season"] in ("spring", "summer", "autumn", "winter") and isinstance(d["days"], int)
        return dict(seconds=s, readable=readable, exact=exact, of=len(q), steps=len(e.log), example=w.text(q[1].answer))
    go(asks["short question"], True)                                       # the first run works out the masks
    return {a: {n: middle(lambda: go(x, c), 1) for n, c in (("free", False), ("with a template", True))} for a, x in asks.items()} | {"places in the form": len(form.masks)}


ALL = dict(remember=remember, batching=batching, pages=pages, reuse=reuse, chunks=chunks, guess=guess, helper=helper, template=template)

if __name__ == "__main__":
    if "once" in sys.argv:                                                 # a quick look, one run of each
        sys.argv.remove("once"); TIMES = 1
    m, w = T.Model.load(), T.Words(); names = sys.argv[1:] or [n for n in ALL if n != "helper"]; out = {}
    for n in names:
        out[n] = ALL[n](m, w); print(n, json.dumps(out[n], indent=1)[:3000])
    if TIMES > 1:                                                          # keep the numbers for the page and its pictures
        f = HERE / "results.json"; old = json.loads(f.read_text()) if f.exists() else {}
        out["machine"] = dict(python=platform.python_version(), numpy=np.__version__, system=platform.system(), cores=os.environ["OPENBLAS_NUM_THREADS"])
        f.write_text(json.dumps(old | out) + "\n")
