"""Sums on card 2.14: the wait for one video clip is steps x time for a step, plus the ends.

MiniMax H3, a 5-second clip, four H200, SGLang. Published parts: 71.73 s for 50 steps, 1.32 s to decode, 74.38 s in all (row c214-bm-h3-h200-base).
"""
import csv
from pathlib import Path

B = {r["benchmark_id"]: r for r in csv.DictReader((Path(__file__).parents[2] / "data/benchmarks.csv").read_text(encoding="utf-8").splitlines())}
v = lambda i: float(B["c214-bm-" + i]["throughput"])
STEPS, DENOISE = 50, 71.73
STEP = DENOISE / STEPS
ENDS = v("h3-h200-base") - DENOISE          # reading the prompt, decoding, writing the file


def wait(steps, step=STEP):
    return steps * step + ENDS


CACHE_STEP = (71.17 - ENDS) / STEPS          # the cache was tested on a day when the full run took 71.17 s

if __name__ == "__main__":
    print(f"one step {STEP:.3f} s, ends {ENDS:.2f} s, together {wait(50):.2f} s")
    print(f"cache, 24 of 50 steps: predicted {wait(24, CACHE_STEP):.1f} s, measured {v('h3-h200-cache')} s, {71.17 / v('h3-h200-cache'):.2f} times")
    print(f"8 steps: predicted {wait(8):.1f} s, measured {v('h3-h200-fast-dense')} s; with sparse attention {v('h3-h200-fast-vsa')} s, {v('h3-h200-base') / v('h3-h200-fast-vsa'):.1f} times")
    a, b = v("h3-gb300-base"), v("h3-gb300-fast")
    print(f"four GB300: {a} to {b} s, {a / b:.1f} times; outside the steps {ENDS / wait(50):.1%} of the wait before, {(b - 8 * .48) / b:.0%} after")
