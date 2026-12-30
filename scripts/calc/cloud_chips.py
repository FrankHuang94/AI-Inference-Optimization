"""Chapter 3.14: Google's TPU v7 and Amazon's Trainium3 against NVIDIA's GB300 at equal speed for each user.

data/calc/cloud_chip_points.csv holds public results of InferenceX: recorded coding sessions, 4-bit weights, the speed that nine of ten users reach, all tokens a second for each chip.
Each point of the cloud chip that no other of its points beats is compared with the best public GB300 curve at the same speed, on straight lines between its points.
Below the slowest GB300 point we take that point, because a server that is faster for each user also satisfies a slower one.
data/calc/trainium_by_day.csv holds what the site's own calculator said on 25 November and on 30 December 2026.
"""
import csv
import statistics
from collections import defaultdict
from pathlib import Path

from amd_gap import at, edge

DATA = Path(__file__).resolve().parents[2] / "data/calc"


def curves(model):
    g = defaultdict(list)
    with (DATA / "cloud_chip_points.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["model"] == model:
                g[r["chip"], r["software"], r["run"]].append((float(r["speed_p90"]), float(r["tokens_s_per_chip"])))
    return {k: edge(v) for k, v in g.items()}


def rival(c, speed):
    best = 0
    for (chip, _, _), p in c.items():
        if chip == "gb300" and speed <= p[-1][0]:
            best = max(best, p[0][1] if speed < p[0][0] else at(p, speed))
    return best


def against_gb300(model, chip):
    """[(speed, ratio)] for each outer point of the cloud chip that a GB300 run also reaches"""
    c = curves(model); mine = next(p for (n, _, _), p in c.items() if n == chip)
    return [(s, w / rival(c, s)) for s, w in mine if rival(c, s)]


def by_day(day, dollar):
    """Trainium3 divided by the better GB300 run, by speed, for each chip or for each dollar of the site's cost estimate"""
    g = defaultdict(dict)
    with (DATA / "trainium_by_day.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["day"].startswith(day):
                v = float(r["tokens_s_per_chip"]) / (float(r["cost_usd_per_chip_hour"]) if dollar else 1); k = g[int(r["speed_per_user"])]; k[r["chip"]] = max(v, k.get(r["chip"], 0))
    return {s: k["Trainium3"] / k["GB300"] for s, k in g.items() if "GB300" in k}


if __name__ == "__main__":
    for m, c in (("GLM-5.2", "tpuv7"), ("Kimi K3.1 Pro", "tpuv7"), ("GLM-5.3", "trn3")):
        q = against_gb300(m, c); print(m, c, [(s, round(r, 2)) for s, r in q], "middle", round(statistics.median(r for _, r in q), 2))
    for d in ("2026-11-25", "latest"):
        print(d, {s: (round(by_day(d, False)[s], 2), round(r, 2)) for s, r in by_day(d, True).items()})
