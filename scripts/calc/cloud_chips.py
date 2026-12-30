"""Chapter 3.14: Google's TPU v7 and Amazon's Trainium3 against NVIDIA's GB300 at equal speed for each user.

data/calc/cloud_chips_at_speed.csv holds what InferenceX's own calculator says at fixed speeds from 100 to 450 tokens a second: recorded coding sessions, 4-bit weights, the speed that
nine of ten users reach, all tokens a second for each chip, and the site's estimate of what a chip costs its owner in an hour. Read on 30 December 2026.
For the GB300 we took the best public run at each speed, whatever the engine. Kernels written by GPT-Ada, which nobody else has, are left out.
The site draws a curve through its results. Between two results the value is an estimate.
"""
import csv
import statistics
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data/calc"
OLD, NEW, KIMI, TRN, TRN_OLD = ("TPU v7, GLM-5.2, against runs of October and November", "TPU v7, GLM-5.2, against runs of December with GLM-5.3", "TPU v7, Kimi K3.1 Pro", "Trainium3, GLM-5.3",
                                "Trainium3, first runs, against runs of October and November with GLM-5.2")


def against_gb300(comparison, dollar=False, up_to=999):
    """[(speed, ratio)]: work of one cloud chip divided by the work of one GB300, for each chip or for each dollar of the site's estimate"""
    q = []
    with (DATA / "cloud_chips_at_speed.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["comparison"] == comparison and int(r["speed_per_user"]) <= up_to:
                a, b = (float(r[k + "_tokens_s"]) / (float(r[k + "_usd_per_hour"]) if dollar else 1) for k in ("chip", "gb300")); q.append((int(r["speed_per_user"]), a / b))
    return q


if __name__ == "__main__":
    for c in (OLD, NEW, KIMI, TRN_OLD, TRN):
        for d in (False, True):
            v = [r for _, r in against_gb300(c, d)]; print(f"{c}, {'dollar' if d else 'chip'}: {min(v):.2f} to {max(v):.2f}, middle {statistics.median(v):.2f}")
    print("up to 250:", [round(r, 2) for _, r in against_gb300(OLD, up_to=250)], [round(r, 2) for _, r in against_gb300(OLD, True, 250)])
