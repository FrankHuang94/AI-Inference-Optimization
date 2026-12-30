"""Case 2.19.10: how many answers does a test of a seller need, and what do the published gaps mean?

Scores for each endpoint are in data/seller_quality.csv: our recount of Epoch AI's raw logs (December 2025), 198 questions asked four times.
"""
import csv
import math
import statistics as st
from pathlib import Path

Z = 1.959964 + .841621                                     # 95% confidence, 80% power
DISAGREE = {"gpt-oss medium": .1556, "gpt-oss high": .1336, "Qwen3 235B": .1442, "Kimi K2 0905": .1626}      # two runs of one model on one question
W = st.mean(DISAGREE.values())
ROWS = list(csv.DictReader((Path(__file__).resolve().parents[2] / "data/seller_quality.csv").open()))


def same_questions(loss):
    """Answers from each seller when both get the same questions: only answers that flip add noise."""
    return Z ** 2 * W / loss ** 2


def other_questions(loss, p=.75):
    q = p - loss
    return Z ** 2 * (p * (1 - p) + q * (1 - q)) / loss ** 2


def smallest_loss(answers):
    return 100 * Z * math.sqrt(W / answers)


def group(g):
    return [r for r in ROWS if r["group"] == g]


CAUSES = [("Answers cut off: limits on length or time", 10), ("Form of tool calls", 8), ("Less thinking than asked for", 2), ("A faster stack, same weights", 1), ("Endless loops", 1), ("No cause given", 2)]      # first cause in the note of Artificial Analysis, 24 of 151 endpoints, read 30 December 2026

if __name__ == "__main__":
    for d in (.01, .02, .05):
        print(f"loss of {100 * d:.0f} points: same questions {same_questions(d):,.0f}, different questions {other_questions(d):,.0f}")
    for n, k in (("30 questions once", 30), ("198 once", 198), ("Epoch, 198 x 4", 792), ("4,000 calls", 4000)):
        print(f"{n}: smallest loss {smallest_loss(k):.1f} points")
    for v in (93.3, 90.0, 86.7, 83.3, 80.0, 36.7):
        print(f"AIME {v}% = {v * .3:.1f} of 30")
    for g in ("gpt-oss-120b medium", "gpt-oss-120b high", "GLM-4.6"):
        x = [float(r["score"]) for r in group(g)]; print(g, len(x), min(x), max(x), "sd", round(st.stdev(x), 2))
    n = 800; print(f"cost of {n} answers at $0.60 and $2.50, 5,000 tokens each: ${n * (300 * .6 + 5000 * 2.5) / 1e6:.0f}; 11,700 answers ${11700 * (300 * .6 + 5000 * 2.5) / 1e6:.0f}")
