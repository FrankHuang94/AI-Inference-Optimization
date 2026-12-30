"""Story 2.18.12: what the agents' tokens cost for tuning 16 kernels in an hour. Token counts: KDA, arXiv 2612.38337, table 1. Price: GPT-6.2 Sol, data/prices.csv."""
import csv
from pathlib import Path

R = {r["price_id"]: r for r in csv.DictReader((Path(__file__).resolve().parents[2] / "data/prices.csv").open())}["w-pr-oa-02"]
NEW, OLD, OUT = (float(R[k]) for k in ("input_usd_per_mtok", "cached_input_usd_per_mtok", "output_usd_per_mtok"))
RUNS = {"agents started directly": (9.90, 378.0, 389.8), "inside KDA": (2.32, 285.2, 289.0)}      # million tokens: new, cached, all


def dollars(new, old, total):
    return new * 1.25 * NEW + old * OLD + (total - new - old) * OUT      # new text is stored, at 1.25 times the input price


if __name__ == "__main__":
    for n, t in RUNS.items():
        print(n, round(dollars(*t)), "dollars")
