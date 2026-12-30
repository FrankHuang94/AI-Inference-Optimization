"""Lab: should prompts be read and answers be written on different machines?

    python labs/prefill-decode-split/lab.py      # about 2 seconds on a laptop CPU

A four-part model of one machine (four NVIDIA H200 chips running MiniMax-M2.5) is checked against 18 public measurements.
It then compares a fleet that mixes both jobs with the best split of the same fleet, at equal speed for each user.

The model is shared with docs/interactive/prefill-decode-split-simulator.html; tests/test_cards.py compares the two.
"""
from __future__ import annotations
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[1]

FIXED_MS, SEAT_MS = 5.75, 1.5          # fitted to the measurements: each step costs 5.75 ms plus 1.5 ms times the square root of the seats
KV = 2 * 62 * 8 * 128 * 2              # bytes of notes for each token: 62 layers, 8 key/value heads of 128 numbers, 16-bit (published configuration file)
BANDWIDTH = 4 * 4.8e12                 # bytes a second, four H200 chips (data sheet)
START_S, READ_S = .0825, 1.933e-5      # seconds to start reading, and for each prompt token (from two prompt lengths on the idle machine, page 1.1)


def step_ms(seats: float, context: float, new_per_token: float = 0.0) -> float:
    """Time to give every seated user one more token. new_per_token: prompt tokens that this machine must read for each token it writes."""
    write = FIXED_MS + SEAT_MS * math.sqrt(seats)
    notes = seats * context * KV / BANDWIDTH * 1e3
    return write + notes + seats * new_per_token * READ_S * 1e3


def seats_at(limit_ms: float, context: float, new_per_token: float = 0.0, most: int = 512) -> float:
    """The largest number of seats that still gives each user a token every `limit_ms`."""
    if step_ms(1, context, new_per_token) > limit_ms:
        return 0.0
    lo, hi = 1.0, float(most)
    if step_ms(hi, context, new_per_token) <= limit_ms:
        return hi
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if step_ms(mid, context, new_per_token) <= limit_ms else (lo, mid)
    return lo


def wait_s(load: float, service: float) -> float:
    """Average wait in line at one machine with random arrivals and equal jobs (Pollaczek and Khinchine, 1930s)."""
    return math.inf if load >= 1 else load * service / (2 * (1 - load))


def fleet(machines: int, new: float, cached: float, answer: float, speed: float, first_limit: float = 2.0, link_gbps: float = 400.0) -> dict:
    """Answer tokens a second for a mixed fleet and for every split of it, when each user gets at least `speed` tokens a second.

    new, cached: prompt tokens to read and prompt tokens found in the cache. first_limit: seconds allowed until the first token.
    """
    ms, context = 1000 / speed, new + cached + answer / 2
    read = START_S + new * READ_S
    mixed = machines * seats_at(ms, context, new / answer) / (ms / 1e3)
    each = seats_at(ms, context) / (ms / 1e3)                       # one writing machine
    move = (new + cached) * KV * 8 / (link_gbps * 1e9)              # seconds to send the notes
    best = dict(tokens=0.0, readers=0, writers=0, first=math.inf, move=move)
    splits = []
    for p in range(1, machines):
        d = machines - p
        slack = first_limit - read - move                           # time left for waiting in line
        load = 0.0 if slack <= 0 else 2 * slack / (read + 2 * slack)  # the busiest a reader may be: the waiting formula, solved for load
        requests = min(p * load / read, d * each / answer)
        out = dict(tokens=requests * answer, readers=p, writers=d, move=move,
                   first=read + move + wait_s(requests * read / p, read) if requests else math.inf)
        splits.append(out)
        if out["tokens"] > best["tokens"]:
            best = out
    return dict(mixed=mixed, split=best, gain=best["tokens"] / mixed if mixed else (math.inf if best["tokens"] else 0.0), splits=splits)


def measured() -> list[dict]:
    """The 18 public runs: prompts of about 1,000 and 8,000 tokens, answers of about 1,000, at 1 to 256 users."""
    rows = [r for r in csv.DictReader((ROOT / "data/curves.csv").open(newline="", encoding="utf-8")) if r["curve_id"] in ("f-cv-m25-h200", "f-cv-m25-h200-short")]
    out = []
    for r in rows:
        prompt, answer, n = .9 * float(r["input_tokens"]), .9 * float(r["output_tokens"]), int(r["concurrency"])      # the benchmark draws 80% to 100% of the nominal length
        ms = 1000 / float(r["speed_per_user_tps"])
        model = step_ms(n, prompt + answer / 2, prompt / answer)
        out.append(dict(prompt=int(r["input_tokens"]), users=n, measured_ms=ms, model_ms=model, error=model / ms - 1))
    return sorted(out, key=lambda q: (q["prompt"], q["users"]))


def queue_check(load: float = .7, service: float = .225, jobs: int = 200_000) -> tuple[float, float]:
    """Simulate a line at one reader and compare the average wait with the formula."""
    import random
    rnd = random.Random(1)
    t = free = total = 0.0
    for _ in range(jobs):
        t += rnd.expovariate(load / service)
        begin = max(t, free)
        total += begin - t
        free = begin + service
    return total / jobs, wait_s(load, service)


CASES = [("Chat, long prompt", 8000, 0, 1000, 40), ("Summary, short answer", 16000, 0, 250, 40), ("Agent, history in the cache", 2000, 98000, 500, 40), ("Summary at double speed", 16000, 0, 250, 80)]


def main():
    out = {"calibration": measured(), "cases": [], "speeds": [], "by_size": [], "fleet_size": []}
    print("1. One machine: model against measurement (milliseconds for each token)")
    for q in out["calibration"]:
        print(f"   {q['prompt']:>5} tokens in, {q['users']:>3} users: measured {q['measured_ms']:5.1f}, model {q['model_ms']:5.1f} ({q['error']:+.0%})")
    e = sorted(abs(q["error"]) for q in out["calibration"])
    print(f"   typical (median) error {(e[len(e) // 2 - 1] + e[len(e) // 2]) / 2:.0%}, largest {e[-2]:.0%}, apart from one odd run (1,024 tokens, 16 users), which was slower than the run with 32 users")
    w, f = queue_check()
    out["queue"] = dict(simulated=w, formula=f)
    print(f"2. Waiting line at a reader that is 70% busy: simulated {w:.3f} s, formula {f:.3f} s")
    print("3. Sixteen machines, mixed against the best split")
    for name, new, cached, answer, speed in CASES:
        r = fleet(16, new, cached, answer, speed)
        out["cases"].append(dict(name=name, new=new, cached=cached, answer=answer, speed=speed, mixed=r["mixed"], split=r["split"]["tokens"], gain=r["gain"], readers=r["split"]["readers"], writers=r["split"]["writers"], move=r["split"]["move"]))
        print(f"   {name}: {r['gain']:.2f} times, with {r['split']['readers']} readers and {r['split']['writers']} writers; notes move in {r['split']['move']:.2f} s")
    print("4. Long summaries on 48 machines, at different promised speeds")
    for sp in (10, 20, 40, 60, 80, 100):
        r = fleet(48, 16000, 0, 250, sp)
        out["speeds"].append(dict(speed=sp, gain=r["gain"], mixed=r["mixed"] / 48, split=r["split"]["tokens"] / 48, readers=r["split"]["readers"]))
        print(f"   {sp:>3} tokens a second: {r['gain']:.2f} times, {r['split']['readers']} readers to {r['split']['writers']} writers")
    print("5. Chat with long prompts, at different promised speeds, on small and large fleets")
    for m in (3, 12, 48):
        row = [dict(speed=sp, gain=fleet(m, 7373, 0, 922, sp)["gain"]) for sp in range(25, 121, 5)]
        out["by_size"].append(dict(machines=m, points=row))
        print(f"   {m:>2} machines: " + ", ".join(f"{q['speed']}: {q['gain']:.2f}" for q in row if q["speed"] in (25, 50, 75, 100, 120)))
    print("6. The same chat work on fleets of different size")
    for m in (2, 3, 4, 6, 8, 16, 32):
        r = fleet(m, 8000, 0, 1000, 40)
        out["fleet_size"].append(dict(machines=m, gain=r["gain"], readers=r["split"]["readers"], writers=r["split"]["writers"]))
        print(f"   {m:>2} machines: {r['gain']:.2f} times, {r['split']['readers']} readers to {r['split']['writers']} writers")
    (HERE / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


if __name__ == "__main__":
    main()
