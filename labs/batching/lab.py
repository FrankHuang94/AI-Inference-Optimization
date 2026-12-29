"""Lab: static against continuous batching, checked against a formula.

    python labs/batching/lab.py            # about 10 seconds on a laptop CPU

What it shows
  1. Static batching wastes the slots of requests that finish early. With answers of random length, the share of useful
     work is (average length) / (average of the longest in the batch). The simulation matches that formula.
  2. Continuous batching refills a slot as soon as it is free, so almost no work is wasted.
  3. More users per step means more tokens for each dollar and fewer tokens per second for each user.

The simulation is shared with docs/interactive/batching-simulator.html; tests/test_foundations.py compares the two, step by step.
"""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path

HERE = Path(__file__).parent


class Random:
    """A tiny random generator that gives the same numbers in Python and in the browser."""

    def __init__(self, seed=11):
        self.s = seed

    def __call__(self):
        self.s = (self.s * 1664525 + 1013904223) % 4294967296
        return self.s / 4294967296


def draw_length(kind: str, mean: int, rnd: Random) -> int:
    """Answer length in tokens. same: every answer equal. varied: most short, some long (memoryless, like a coin toss at each token)."""
    if kind == "same":
        return mean
    return max(1, math.ceil(math.log(1 - rnd()) / math.log(1 - 1 / mean)))


def simulate(policy: str, slots: int, lengths: list[int], arrivals: list[float], fixed: float, per_user: float) -> dict:
    """Run a queue of requests through one chip. A step writes one token for each running request and takes fixed + per_user * slots in use.

    static:     fill the batch, run it until the longest answer is done, then take the next batch. Finished requests keep their slot.
    continuous: after every step, finished requests leave and waiting ones take their place.
    """
    n, nxt, now, running = len(lengths), 0, 0.0, []     # running: [request, tokens left]
    held, busy, steps, first, done = 0, 0, 0, [0.0] * n, [0.0] * n
    slot_steps = 0
    while nxt < n or running:
        if not running and nxt < n and arrivals[nxt] > now:
            now = arrivals[nxt]                         # nothing to do: jump to the next arrival
        if policy == "continuous" or not running:
            while nxt < n and len(running) < slots and arrivals[nxt] <= now:
                running.append([nxt, lengths[nxt]]); nxt += 1
            held = len(running)
        cost = held if policy == "static" else len(running)
        now += fixed + per_user * cost
        steps += 1; slot_steps += cost
        for r in running:
            if r[1] > 0:
                busy += 1; r[1] -= 1
                if r[1] == lengths[r[0]] - 1:
                    first[r[0]] = now
                if r[1] == 0:
                    done[r[0]] = now
        if policy == "continuous":
            running = [r for r in running if r[1] > 0]
        elif all(r[1] == 0 for r in running):
            running = []
    wait = sum(first[i] - arrivals[i] for i in range(n)) / n
    speed = [(lengths[i] - 1) / (done[i] - first[i]) for i in range(n) if lengths[i] > 1]
    return dict(tokens=busy, time=now, steps=steps, useful=busy / slot_steps, throughput=busy / now, first_token=wait,
                finish=sum(done[i] - arrivals[i] for i in range(n)) / n, per_user=sum(speed) / max(1, len(speed)))


def expected_longest(mean: int, batch: int) -> float:
    """Average of the longest of `batch` memoryless lengths: the sum over t of 1 - (1 - q^t)^batch."""
    q, total, t = 1 - 1 / mean, 0.0, 0
    while True:
        x = 1 - (1 - q ** t) ** batch
        total += x
        t += 1
        if x < 1e-12:
            return total


def useful_static(mean: int, batch: int) -> float:
    return mean / expected_longest(mean, batch)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--requests", type=int, default=6400)
    a = ap.parse_args()
    out = {"formula": [], "gain": [], "curve": []}
    print("1. Useful share of the work under static batching (answers average 100 tokens, lengths vary)")
    for b in (2, 4, 8, 16, 32, 64):
        rnd = Random(5)
        L = [draw_length("varied", 100, rnd) for _ in range(a.requests)]
        zero = [0.0] * len(L)
        s, c = simulate("static", b, L, zero, 1, 0), simulate("continuous", b, L, zero, 1, 0)
        f = useful_static(100, b)
        out["formula"].append(dict(batch=b, simulated=s["useful"], formula=f))
        out["gain"].append(dict(batch=b, gain=c["throughput"] / s["throughput"], continuous_useful=c["useful"]))
        print(f"   batch {b:>2}: simulated {s['useful']:.1%}, formula {f:.1%} | continuous batching: {c['throughput'] / s['throughput']:.2f} times the throughput")
    print("2. The trade-off: one step costs 1 unit plus 0.02 for each user in it")
    for b in (1, 4, 16, 64, 256):
        t = 1 + .02 * b
        out["curve"].append(dict(users=b, per_user=1 / t, total=b / t))
        print(f"   {b:>3} users: {1 / t:.2f} tokens per unit of time for each, {b / t:>5.1f} for the chip, cost per token {t / b:.3f}")
    if a.requests == 6400:
        (HERE / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


if __name__ == "__main__":
    main()
