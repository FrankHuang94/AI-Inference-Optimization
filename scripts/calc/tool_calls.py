"""Sums on card 2.15. Inputs are published numbers: JSONSchemaBench (arXiv 2501.10868), table 14; .txt, 1 December 2026; arXiv 2608.06370, section 4.3."""
import csv
from pathlib import Path

B = {r["benchmark_id"]: r for r in csv.DictReader((Path(__file__).parents[2] / "data/benchmarks.csv").read_text(encoding="utf-8").splitlines())}
FORCED = {"hard": (101.40, 211.40), "medium": (26.93, 96.31), "easy": (6.75, 27.67), "glaive": (16.76, 41.45)}      # tokens fixed by the form, tokens written


def forced(name):
    """Predicted and measured milliseconds for each token when forced tokens are free."""
    f, n = FORCED[name]
    plain, seen = (float(B[f"c215-bm-forced-{name}-{k}"]["throughput"]) for k in ("plain", "skip"))
    return dict(share=f / n, plain=plain, predicted=plain * (1 - f / n), measured=seen)


def any_failure(rate, steps=20):
    return 1 - (1 - rate) ** steps


if __name__ == "__main__":
    for k in FORCED:
        q = forced(k)
        print(f"{k:>7}: {q['share']:.0%} forced, {q['plain']:.1f} ms -> predicted {q['predicted']:.1f}, measured {q['measured']:.1f} ({q['predicted'] / q['measured'] - 1:+.0%})")
    for r in (.003, .01, .03):
        print(f"{r:.1%} broken calls: {any_failure(r):.0%} of 20-step tasks meet at least one")
