"""Lab: how much of the input can a prefix cache reuse, and what happens when memory runs short?

    python labs/prefix-cache/lab.py        # a few seconds on a laptop CPU

What it shows
  1. With enough memory, reuse follows a formula: only the text added since the last step is new.
  2. When memory runs short, reuse fades if users pause for uneven times. It collapses if they return in strict rotation,
     because the notes dropped are always the ones needed next.
  3. A small fall in reuse is a large rise in work: 97% to 88% means three to four times as much to read.
  4. One changed character at the start of the prompt has the same effect as no cache at all.

The simulation is shared with docs/interactive/prefix-cache-simulator.html; tests/test_cards.py compares the two.
"""
from __future__ import annotations
import argparse
import importlib.util
import json
import math
from pathlib import Path

HERE = Path(__file__).parent
_s = importlib.util.spec_from_file_location("batching", HERE.parent / "batching/lab.py")
_b = importlib.util.module_from_spec(_s); _s.loader.exec_module(_b)
Random = _b.Random
BLOCK = 1024      # tokens. Engines use smaller blocks (64 by default in vLLM 0.36.0), so they lose less at the edges


def simulate(users: int, shared: int, growth: int, steps: int, capacity: int, pause: float = 60.0, ttl: float = 0.0,
             breaks: bool = False, regular: bool = False, sessions: int = 3, seed: int = 11, trace: int = 0) -> dict:
    """Each user runs `sessions` sessions, one after another. Step k sends the shared opening plus k * growth tokens of history.

    capacity: tokens of notes that fit. When it is full, the least recently used block goes first, and a session loses its end before its start.
    ttl: seconds after which an unused block no longer counts (0 = no limit). breaks: something at the very start changes on every request.
    regular: every pause has the same length, so users return in strict rotation. Otherwise pauses are uneven, with the same average.
    """
    rnd, cache = Random(seed), {}                           # cache: block -> time of last use, oldest first
    clock = [[pause * (u / users if regular else rnd()), u, 0] for u in range(users)]   # next request of each user: [time, user, requests so far]
    room, common = capacity // BLOCK, shared // BLOCK
    read = reused = requests = 0
    log = []
    while clock:
        i = min(range(len(clock)), key=lambda j: (clock[j][0], clock[j][1]))
        now, u, done = clock[i]
        session, step = done // steps, done % steps + 1
        total = shared + step * growth
        blocks = [(-1, b) if b < common else (u * sessions + session, b) for b in range(total // BLOCK)]
        if breaks:
            blocks = [(-2 - requests, b) for b in range(total // BLOCK)]
        hit = 0
        for k in blocks:                                    # walk from the start and stop at the first gap
            if k not in cache or (ttl and now - cache[k] > ttl):
                break
            hit += 1
        for k in reversed(blocks):                          # the end counts as used first, so it is also dropped first
            cache.pop(k, None)
            cache[k] = now
        while len(cache) > room:
            cache.pop(next(iter(cache)))
        read += total; reused += hit * BLOCK; requests += 1
        if len(log) < trace:
            log.append([u, step, total, hit * BLOCK])
        if done + 1 == steps * sessions:
            clock.pop(i)
        else:
            clock[i] = [now + pause * (1 if regular else -math.log(1 - rnd())), u, done + 1]
    return dict(reuse=reused / read, input=read / requests, new=(read - reused) / requests, requests=requests, trace=log)


def reuse_formula(users: int, shared: int, growth: int, steps: int, sessions: int = 3) -> float:
    """Unlimited memory, lengths that fill whole blocks: every step reuses everything except its own new text; the shared part is read once."""
    n = users * sessions
    total = n * (steps * shared + growth * steps * (steps + 1) / 2)
    new = shared + n * steps * growth
    return 1 - new / total


def random_openings(openings: int, requests: int, capacity: int, opening: int = 8192, rest: int = 256, answer: int = 128, block: int = 128, seed: int = 1) -> float:
    """The test in PrefixBench (arXiv 2609.19657), table 3: requests pick one of several long openings at random. Returns the share of input reused.

    The paper does not state `rest` and `answer` for this table. 256 follows from its first result; 128 is our assumption.
    Blocks of 128 tokens instead of the 16 in the test give the same shares within half a point and run eight times faster.
    """
    rnd, cache, room = Random(seed), {}, capacity // block
    n, extra = opening // block, (rest + answer) // block
    hits = 0
    for q in range(requests):
        o = int(rnd() * openings)
        hit = 0
        while hit < n and (o, hit) in cache:
            hit += 1
        hits += hit * block
        for b in range(hit):
            cache.pop((o, b))                               # in use: cannot be dropped
        fresh = [(o, b) for b in range(n)] + [(-1 - q, b) for b in range(extra)]
        while len(cache) + len(fresh) > room:
            cache.pop(next(iter(cache)))
        for k in reversed(fresh):
            cache[k] = q
    return hits / (requests * (opening + rest))


PREFIXBENCH = [(4, 48, .889), (16, 48, .466), (64, 192, .126), (128, 384, .056)]      # openings, requests, share measured on vLLM 0.21


def working_set(users: int, shared: int, growth: int, steps: int) -> float:
    """Tokens that must stay in memory for every user to find their notes, halfway through a session."""
    return shared + users * growth * steps / 2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args()
    shared, growth, steps = 20 * BLOCK, 2 * BLOCK, 40
    out = {"formula": [], "cliff": [], "breaks": {}}
    print("1. Unlimited memory: the simulation against the formula (20K shared opening, 2K added at each step)")
    for n in ((5, 40) if a.quick else (5, 10, 20, 40, 80)):
        s, f = simulate(8, shared, growth, n, 10 ** 9)["reuse"], reuse_formula(8, shared, growth, n)
        out["formula"].append(dict(steps=n, simulated=s, formula=f))
        print(f"   {n:>2} steps: simulated {s:.2%}, formula {f:.2%}")
    print("2. Memory runs short: 16 users, 40 steps, memory for a share of what the users need")
    need = working_set(16, shared, growth, steps)
    for share in ((.25, 1, 2) if a.quick else (.1, .25, .4, .5, .6, .75, .9, 1, 1.25, 1.5, 2, 3)):
        u, r = (simulate(16, shared, growth, steps, int(need * share), regular=x) for x in (False, True))
        out["cliff"].append(dict(share=share, capacity=int(need * share), uneven=u["reuse"], rotation=r["reuse"], new_uneven=u["new"], new_rotation=r["new"]))
        print(f"   {share:>4.0%}: {u['reuse']:.0%} reused with uneven pauses, {r['reuse']:.0%} in strict rotation; {u['new']:,.0f} and {r['new']:,.0f} new tokens for each request")
    ok, bad = simulate(8, shared, growth, steps, 10 ** 9), simulate(8, shared, growth, steps, 10 ** 9, breaks=True)
    out["breaks"] = dict(good=ok["reuse"], bad=bad["reuse"], new_good=ok["new"], new_bad=bad["new"])
    print(f"3. A changing first line: {ok['new']:,.0f} new tokens for each request become {bad['new']:,.0f}, {bad['new'] / ok['new']:.0f} times more reading")
    print("4. The dropping rule against a published test: vLLM 0.21, room for 79,280 tokens (PrefixBench, table 3)")
    out["prefixbench"] = []
    for n, reqs, seen in PREFIXBENCH:
        got = sum(random_openings(n, reqs, 79_280, seed=k) for k in range(1, 21)) / 20
        out["prefixbench"].append(dict(openings=n, simulated=got, measured=seen))
        print(f"   {n:>3} openings: simulated {got:.1%}, measured {seen:.1%}")
    if not a.quick:
        (HERE / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


if __name__ == "__main__":
    main()
