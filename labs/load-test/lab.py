"""Why the same server passes one load test and fails another. Uses the planner, the seats and the memory of labs/tiny-engine.

Only the arithmetic is replaced by a clock: one step costs A + B for each token + C for each request, fitted on the tiny engine's real model.
Closed loop: a fixed number of users, and each waits for an answer before asking again. Open loop: requests come by chance, ready or not.

    python labs/load-test/lab.py            # about 15 seconds, needs numpy; add --save to write results.json
    python labs/load-test/lab.py --size     # how many requests does a test need?
    python labs/load-test/lab.py --seats    # does the gap close on a larger server?
"""
import json
import os
import random
import sys
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tiny-engine"))
import numpy as np
import tiny_engine as T

SEATS, PROMPT, REQUESTS = 8, 48, 3000
FIT = json.loads(Path(__file__).with_name("fit.json").read_text(encoding="utf-8")); A, B, C = FIT["a"], FIT["b"], FIT["c"]


class Clock:
    """Stands in for the model. It does no arithmetic. It only lets time pass."""
    layers, groups, size, dtype = 1, 1, 2, np.float32

    def __init__(self):
        self.now = 0.0

    def run(self, pieces, memory):
        n = sum(len(t) for t, _, _ in pieces); self.now += A + B * n + C * len(pieces)
        return np.zeros((n, 1), np.float32)

    def odds(self, x):
        return np.tile(np.array([0, 1.0], np.float32), (len(x), 1))  # always the same word, never the end mark


def jobs(n=REQUESTS, seed=7):
    r = random.Random(seed)
    return [([r.randrange(2, 300) for _ in range(PROMPT)], r.choice([4, 6, 8, 12, 16, 24, 32, 48])) for _ in range(n)]


def by_chance(rate, n=REQUESTS, seed=11):
    r = random.Random(seed); t, out = 0.0, []
    for _ in range(n):
        t += r.expovariate(rate); out.append(t)
    return [x * n / rate / out[-1] for x in out]


def serve(work, arrive=None, users=None, at_most=None, seats=SEATS):
    """Returns one (due, sent, first word, end) for each request. at_most: the tester keeps at most so many requests under way."""
    m = Clock(); e = T.Engine(m, pages=512, seats=seats, budget=512); todo, queue, live, done = list(range(len(work))), [], {}, []
    while todo or queue or live:
        t = m.now
        if arrive is not None:
            while todo and arrive[todo[0]] <= t:
                queue.append(todo.pop(0))
            while queue and (at_most is None or len(live) < at_most):
                i = queue.pop(0); q = e.add(*work[i]); live[id(q)] = (q, arrive[i], t)
            if not live:
                m.now = arrive[todo[0]]; continue
        else:
            while todo and len(live) < users:
                q = e.add(*work[todo.pop(0)]); live[id(q)] = (q, t, t)
        e.step()
        for k, (q, due, sent) in list(live.items()):
            if q.times and not hasattr(q, "first"):
                q.first = m.now
            if q.finished:
                done.append((due, sent, q.first, m.now)); del live[k]
    return done


def report(done):
    p = lambda v, k: round(float(np.percentile(v, k)), 3); felt = [f - d for d, _, f, _ in done]; told = [f - s for _, s, f, _ in done]
    return dict(per_second=round(len(done) / (max(x[3] for x in done) - min(x[0] for x in done)), 3), middle=p(felt, 50), slowest_1pct=p(felt, 99), reported_middle=p(told, 50), reported_slowest_1pct=p(told, 99))


def everything():
    w = jobs(); out = dict(seats=SEATS, requests=REQUESTS, closed={}, open={}, hidden={})
    for u in (1, 2, 4, 8, 16):
        out["closed"][u] = report(serve(w, users=u))
    top = max(r["per_second"] for r in out["closed"].values()); exact = len(w) / (lambda d: max(x[3] for x in d) - min(x[0] for x in d))(serve(w, users=8)); out["capacity"] = top
    for share in (.2, .4, .6, .8, .9, 1.0, 1.1):
        out["open"][share] = report(serve(w, arrive=by_chance(share * exact)))
    for share in (.6, .8, .9, 1.1):
        out["hidden"][share] = report(serve(w, arrive=by_chance(share * exact), at_most=8))
    lo, hi = .05, 1.0                                                # the load at which 99 of 100 first words come within one second
    for _ in range(12):
        mid = (lo + hi) / 2; ok = report(serve(w, arrive=by_chance(mid * exact)))["slowest_1pct"] <= 1; lo, hi = (mid, hi) if ok else (lo, mid)
    out["promise"] = dict(open=round(lo * exact, 2), closed=max(r["per_second"] for r in out["closed"].values() if r["slowest_1pct"] <= 1), share=round(lo, 2))
    return out


def sizes(exact):
    """The same server at 80% load, tested again and again. How far apart are the results?"""
    out = {}
    for n, repeats in ((100, 200), (300, 200), (1000, 60)):
        v = [report(serve(jobs(n, 100 + k), arrive=by_chance(.8 * exact, n, 500 + k)))["slowest_1pct"] for k in range(repeats)]
        out[n] = [round(float(np.percentile(v, p)), 2) for p in (5, 50, 95)]
    return out


def by_seats():
    """At which share of its capacity do the slowest 1% wait twice as long as the closed loop says?"""
    w, out = jobs(), {}
    for s in (4, 8, 16, 32, 64):
        done = serve(w, users=s, seats=s); full = len(w) / (max(x[3] for x in done) - min(x[0] for x in done)); goal = 2 * report(done)["slowest_1pct"]; lo, hi = .05, 1.0
        for _ in range(7):
            mid = (lo + hi) / 2; ok = report(serve(w, arrive=by_chance(mid * full), seats=s))["slowest_1pct"] <= goal; lo, hi = (mid, hi) if ok else (lo, mid)
        out[s] = round(lo, 2)
    return out


if __name__ == "__main__":
    if "--seats" in sys.argv:
        s = by_seats(); print("share of capacity at which the slowest 1% wait twice the closed-loop figure:", s)
        if "--save" in sys.argv:
            Path(__file__).with_name("seats.json").write_text(json.dumps(s) + "\n", encoding="utf-8")
        sys.exit()
    if "--size" in sys.argv:
        s = sizes(2.2777)
        for n, (a, b, c) in s.items():
            print(f"{n:5} requests: slowest 1% between {a} and {c} s in nine runs of ten, {b} in the middle")
        if "--save" in sys.argv:
            Path(__file__).with_name("sizes.json").write_text(json.dumps(s) + "\n", encoding="utf-8")
        sys.exit()
    r = everything()
    for u, x in r["closed"].items():
        print(f"closed loop, {u:2} users      {x['per_second']:.2f} a second   first word: middle {x['middle']:6.2f} s, slowest 1% {x['slowest_1pct']:7.2f} s")
    for s, x in r["open"].items():
        print(f"open loop, {s:4.0%} of capacity {x['per_second']:.2f} a second   first word: middle {x['middle']:6.2f} s, slowest 1% {x['slowest_1pct']:7.2f} s")
    for s, x in r["hidden"].items():
        print(f"tester sends 8 at most, {s:4.0%}   reported slowest 1% {x['reported_slowest_1pct']:.2f} s, felt {x['slowest_1pct']:.2f} s")
    print(f"99 of 100 within one second: closed loop says {r['promise']['closed']:.2f} a second, open loop {r['promise']['open']:.2f} ({r['promise']['share']:.0%})")
    if "--save" in sys.argv:
        Path(__file__).with_name("results.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8")
