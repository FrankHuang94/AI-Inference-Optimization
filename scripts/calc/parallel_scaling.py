"""Sums on card 2.10: which part of a token's time divides over more chips, and which does not.

Rule: time for one token = a / chips + b. a and b come from the first and the last measured point; the points between are the test.
Measured: Llama 3.3 70B, InferenceX, rows c210-bm-ix-l70 in data/benchmarks.csv.
"""
import csv
from pathlib import Path

B = {r["benchmark_id"]: r for r in csv.DictReader((Path(__file__).parents[2] / "data/benchmarks.csv").read_text(encoding="utf-8").splitlines())}
CHIPS = (1, 2, 4, 8)


def speeds(chip):
    return {n: float(B[f"c210-bm-ix-l70-{chip}-{n}"]["speed_per_user_tps"]) for n in CHIPS}


def fit(chip):
    s = speeds(chip); t1, t8 = 1000 / s[1], 1000 / s[8]
    a = (t1 - t8) / (1 - 1 / 8)
    return a, t1 - a


def predict(chip, n):
    a, b = fit(chip)
    return a / n + b


def all_reduce_ms(tokens, chips, hidden=8192, link_gbps=900, layers=80):
    """Ideal time of all sums in one pass: two in each layer, 2 bytes a number, each needs 2 x bytes x (n - 1) / n over the link."""
    one = tokens * hidden * 2
    return one / 1e6, 2 * layers * 2 * one * (chips - 1) / chips / (link_gbps * 1e9) * 1000


if __name__ == "__main__":
    for c in ("b200", "h200"):
        a, b = fit(c); s = speeds(c)
        print(f"{c}: divides {a:.2f} ms, does not {b:.2f} ms; no more than {1000 / b:.0f} tokens/s; best possible {(a + b) / b:.1f} times")
        for n in CHIPS:
            t = 1000 / s[n]; print(f"   {n} chips: measured {t:.2f} ms, rule {predict(c, n):.2f} ({predict(c, n) / t - 1:+.1%}), speed-up {s[n] / s[1]:.2f}, fixed share {b / predict(c, n):.0%}")
    print(f"divisible part, H200 over B200: {fit('h200')[0] / fit('b200')[0]:.2f}; memory speed, B200 over H200: {8.0 / 4.8:.2f}")
    for t in (1, 8192):
        mb, ms = all_reduce_ms(t, 8); print(f"{t} tokens: {mb:.3f} MB in one sum, {ms:.3f} ms for all 160")
    g = {k: float(B["c210-bm-sgl-" + k]["throughput"]) for k in ("h100", "rack-jun", "rack-sep", "rack-4bit")}
    print("SGLang steps:", *(f"{y / x:.2f}" for x, y in zip(list(g.values()), list(g.values())[1:])), f"total {g['rack-4bit'] / g['h100']:.2f}; memory alone 8.0 / 3.35 = {8 / 3.35:.2f}, left {g['rack-jun'] / g['h100'] / (8 / 3.35):.2f}")
