"""Three small calculations for page 4.1: one agent's call at every offer of a model, a shelf for saved notes, and a marketplace fee in cents.

    python scripts/calc/market_examples.py       # prints the tables and writes data/calc/market_agent_call.csv, market_shelf.csv, market_fee.csv

1. The call: 94,000 tokens in, 91% of them cached, 1,000 out (OpenRouter's State of AI, December 2026: agents send 94 tokens for each one written). Offers: the public
   lists of the marketplace on 31 December 2026 and Luminal's own price page, data/calc/flash_offers.csv. An offer without a price for cached text pays the full one.
2. The shelf: the time saved is one seller's own test (Tensormesh, 30 November 2026: Kimi K2.6, a text of 32,000 tokens, one request at a time, notes fetched
   from the memory of a neighbor server, 1.32 s of eight B200, a price of $8.50 a chip-hour). Rent of the shelf: Google Cloud Managed Lustre, December 2026.
3. The fee: average price of a million paid tokens in four weeks of 2026 by State of AI, times the standard fee of 5.5%. The fee is charged when credits are bought.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "data" / "calc"
TOKENS, HIT, OUT = 94000, .91, 1000


def offers():
    with (ROOT / "flash_offers.csv").open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def cents(r, hit=HIT):
    new, old, out = float(r["input_usd_per_mtok"]), float(r["cached_usd_per_mtok"] or r["input_usd_per_mtok"]), float(r["output_usd_per_mtok"])
    return 100 * (TOKENS * (1 - hit) * new + TOKENS * hit * old + OUT * out) / 1e6


def agent_call():
    """Rank of each offer of the sellers named on the page among all marketplace offers of the same model."""
    out = []
    for m in dict.fromkeys(r["model"] for r in offers()):
        z = [r for r in offers() if r["model"] == m]; shop = [cents(r) for r in z if "own list" not in r["seller"]]
        for r in z:
            if any(k in r["seller"] for k in ("Wafer", "Luminal", "DeepInfra")):
                c = cents(r); out.append(dict(model=m, seller=r["seller"], offer=r["offer"], cents_per_call=round(c, 3), cheaper_offers=sum(v < c - 1e-12 for v in shop), offers_on_the_marketplace=len(shop)))
    return out


def shelf(seconds=1.32, chips=8, dollars=8.50, gib=2):
    saved = seconds * chips * dollars / 3600
    return [dict(shelf=n, rent_usd_per_gib_month=p, rent_usd_per_month=round(p * gib, 2), saved_usd_per_use=round(saved, 4), uses_per_month_to_break_even=round(p * gib / saved, 1), hours_between_uses=round(730 / (p * gib / saved), 1), mb_per_second_per_tib=v)
            for n, p, v in (("fastest class", .60, 1000), ("slowest class", .06, 25))]


def fee(rate=.055):
    return [dict(week=w, cents_per_million_paid_tokens=p, fee_cents=round(p * rate, 1)) for w, p in (("5 January 2026", 88), ("13 July 2026", 57), ("early September 2026", 28), ("23 November 2026", 14))]


if __name__ == "__main__":
    for name, t in (("market_agent_call", agent_call()), ("market_shelf", shelf()), ("market_fee", fee())):
        with (ROOT / f"{name}.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, t[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(t)
        print(f"\n{name}"); [print("  ", " | ".join(str(v) for v in r.values())) for r in t]
