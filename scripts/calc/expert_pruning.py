"""Sums on card 2.13: why deleting experts speeds up a busy server and not a single user.

GLM-4.7-Flash on one H100, 128 prompts at once: 64 experts in a layer, 4 used for each token. Sizes and speeds are rows c213-bm-glm47f in data/benchmarks.csv.
"""
import csv
from pathlib import Path

B = {r["benchmark_id"]: r for r in csv.DictReader((Path(__file__).parents[2] / "data/benchmarks.csv").read_text(encoding="utf-8").splitlines())}
v = lambda i: float(B[i]["throughput"])
EXPERTS, USED = 64, 4


def fetched(tokens, experts=EXPERTS, used=USED):
    """How many different experts a group of tokens needs, if all are equally popular."""
    return experts * (1 - (1 - used / experts) ** tokens)


def cut(share):
    """share: 25 or 50 percent of the experts deleted. Returns the gain if time followed the size of the weights, and the measured gain."""
    size = v("c213-bm-glm47f-size-base") / v(f"c213-bm-glm47f-size-{share}")
    return size, v(f"c213-bm-glm47f-reap{share}") / v("c213-bm-glm47f-base")


if __name__ == "__main__":
    for s in (25, 50):
        a, b = cut(s)
        print(f"{s}% of experts deleted: {a:.2f} times fewer bytes, {b:.2f} times the speed; {(b - 1) / (a - 1):.0%} of the possible gain")
    for n in (1, 8, 32, 128):
        print(f"{n:>3} users: {fetched(n):.0f} of 64 experts fetched, {fetched(n, 48):.0f} of 48")
