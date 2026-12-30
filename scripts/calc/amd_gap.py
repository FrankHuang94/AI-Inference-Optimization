"""Case 3.19.6: how the work of an AMD chip compares with an NVIDIA chip at equal speed for each user.

data/calc/amd_curves.csv holds public points of InferenceX: speed for each user and total tokens a second for each chip.
Fixed lengths use the median speed, coding agents the speed that nine of ten users reach.
Rule: keep the points that no other point beats in both speed and work. Join them by straight lines.
Read both chips in the middle of the speeds that both reach, and divide.
"""
import csv
import statistics
from collections import defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data/calc"


def edge(points):
    out, best = [], -1.0
    for speed, work in sorted(points, reverse=True):
        if work > best:
            out.append((speed, work)); best = work
    return sorted(out)


def at(curve, speed):
    for (x0, y0), (x1, y1) in zip(curve, curve[1:]):
        if x0 <= speed <= x1:
            return y0 + (y1 - y0) * (speed - x0) / (x1 - x0)
    raise ValueError(speed)


def ratio(amd, nvidia, place=0.5):
    a, n = edge(amd), edge(nvidia); low, high = max(a[0][0], n[0][0]), min(a[-1][0], n[-1][0]); x = low + place * (high - low)
    return at(a, x) / at(n, x)


def readings():
    """{(series, reading): ratio in the middle}"""
    g = defaultdict(lambda: defaultdict(list))
    with (DATA / "amd_curves.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            g[r["series"], r["reading"]]["amd" if r["chip"].startswith("mi") else "nvidia"].append((float(r["speed_per_user"]), float(r["tokens_s_per_chip"])))
    return {k: ratio(v["amd"], v["nvidia"]) for k, v in g.items()}


def december(rival):
    return sorted(v for (s, _), v in readings().items() if s.endswith("against " + rival))


if __name__ == "__main__":
    q = readings()
    for r in ("b200", "b300"):
        v = december(r); print(f"December 2026, MI355X against {r.upper()}: {len(v)} pairs, {v[0]:.2f} to {v[-1]:.2f}, middle {statistics.median(v):.2f}")
    for s in dict.fromkeys(s for s, _ in q if " against " in s and "," in s and "fp" not in s):
        print(s + ": " + ", ".join(f"{m} {q[s, m]:.2f}" for t, m in q if t == s))
