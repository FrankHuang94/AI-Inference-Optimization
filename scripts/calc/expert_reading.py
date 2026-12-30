"""Sums on card 2.9: how much time a chip spends fetching experts, and what a wider group saves.

DeepSeek-V4.1-Flash on GB200 chips. Shape from the model's config.json; memory speed from the row nvidia-gb200-nvl72-gpu; measured times from the points c29-cv-vllm in data/curves.csv.
"""
import csv, re
from pathlib import Path

D = Path(__file__).parents[2] / "data"
HIDDEN, WIDTH, LAYERS, EXPERTS, USED = 5120, 2304, 40, 384, 6
BITS = 4 + 8 / 32                 # 4-bit numbers and one 8-bit scale for every 32
MEMORY_TBPS = 8.0

ONE_EXPERT_MB = 3 * HIDDEN * WIDTH * BITS / 8 / 1e6
ONE_SLOT_MS = ONE_EXPERT_MB * LAYERS / MEMORY_TBPS / 1e3      # the same place in all 40 layers


def measured():
    """{chips in the group: (experts on a chip, measured expert time ms, whole step ms, output per chip)}"""
    out = {}
    for r in csv.DictReader((D / "curves.csv").read_text(encoding="utf-8").splitlines()):
        if r["curve_id"] == "c29-cv-vllm-scaling":
            e, step, n = re.match(r"Expert layers ([\d.]+) ms of a ([\d.]+) ms step; (\d+) experts", r["notes"]).groups()
            out[int(r["gpus"])] = (int(n), float(e), float(step), float(r["output_tps_per_gpu"]))
    return dict(sorted(out.items()))


def touched(tokens, experts=EXPERTS, used=USED):
    """Share of experts that a step needs, if all are equally popular."""
    return 1 - (1 - used / experts) ** tokens


def mb_per_token(tokens):
    """Megabytes of experts fetched for each token of a step."""
    return touched(tokens) * EXPERTS * ONE_EXPERT_MB * LAYERS / tokens


if __name__ == "__main__":
    print(f"one expert {ONE_EXPERT_MB:.1f} MB; one place in {LAYERS} layers {ONE_EXPERT_MB * LAYERS:.0f} MB = {ONE_SLOT_MS:.3f} ms")
    m = measured()
    for g, (n, e, step, out) in m.items():
        print(f"{g:>2} chips: {n} experts, fetching {n * ONE_SLOT_MS:.2f} ms, measured {e} ms, left over {e - n * ONE_SLOT_MS:.2f}, output {out:,.0f}")
    print(f"4 to 32 chips: predicted {(m[4][0] - m[32][0]) * ONE_SLOT_MS:.2f} ms saved, measured {m[4][1] - m[32][1]:.2f}; output {m[32][3] / m[4][3]:.2f} times")
    for t in (1, 64, 256, 2048, 16384):
        print(f"{t:>6} tokens in a step: {touched(t):.1%} of experts, {mb_per_token(t):,.0f} MB for each token")
