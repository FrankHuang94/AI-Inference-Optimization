"""What one agent session costs, with and without a prefix cache. Used on card 2.3. Prices come from data/prices.csv."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STEPS, START, GROWTH = 26, 20_000, 1_800        # ProjectDiscovery's average task and opening; TraceLab's growth for each step (data/workloads.csv, c23-wl-01, 04 and 05)


def price(price_id):
    r = [q for q in csv.DictReader((ROOT / "data/prices.csv").open(newline="", encoding="utf-8")) if q["price_id"] == price_id][0]
    return float(r["input_usd_per_mtok"]), float(r["cached_input_usd_per_mtok"])


def session(new, cached, write, steps=STEPS, start=START, growth=GROWTH, reuse=True, pause_before=None, clock=False):
    """Input cost in dollars. write: price of input that is stored. pause_before: the step before which the notes expire. clock: the first line changes every time."""
    cost = 0.0
    for k in range(1, steps + 1):
        total = start + (k - 1) * growth
        if not reuse:
            cost += total * new
        elif clock or k == 1 or k == pause_before:
            cost += total * write                              # everything is read and stored again
        else:
            cost += (total - growth) * cached + growth * write
    return cost / 1e6


def break_even(write, read):
    """Reuses needed before storing pays, in multiples of the normal input price: write + n * read < 1 + n."""
    n = 0
    while write + n * read >= 1 + n and write > 1:
        n += 1
    return n


def run():
    new, cached = price("w-pr-oa-02"); write = 1.25 * new
    sent = sum(START + k * GROWTH for k in range(STEPS)); distinct = START + (STEPS - 1) * GROWTH
    return dict(sent=sent, distinct=distinct, repeat=1 - distinct / sent, none=session(new, cached, write, reuse=False), cache=session(new, cached, write), pause=session(new, cached, write, pause_before=14), clock=session(new, cached, write, clock=True))


if __name__ == "__main__":
    for k, v in run().items():
        print(f"{k:>9}: {v:,.4f}" if isinstance(v, float) else f"{k:>9}: {v:,}")
    print("reuses needed:", {n: break_even(w, r) for n, w, r in (("1.25 write, 5% read", 1.25, .05), ("2.0 write", 2, .05), ("2.5 write", 2.5, .05), ("no write charge", 1, .1))})
