"""Value of a host divided by its yearly run rate at nearly the same date, and what part of the growth in value came from sales.

    python scripts/calc/valuations.py       # prints the tables and writes data/calc/valuation_multiples.csv, valuation_growth.csv and valuation_needs.csv

1. A pair is a funding round with a published value and a run rate from the same three months, both from data/funding.csv and data/revenue.csv. Rounds that are only
   talks, outside estimates of revenue (Sacra), bookings, and pairs further apart are left out. The grade of a pair is the worse one of its two halves.
2. Growth in value = growth in run rate x growth in the multiple. First against last pair of each company.
3. What the price needs: an investor who wants 25% a year for five years needs 3.05 times the value. If the firm is then worth 20 times its yearly operating
   profit, the profit must be value x 3.05 / 20, and sales that profit divided by the margin. A model with round numbers, no forecast.
"""
import csv
import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "data"
PAIRS = [("Fireworks AI", "fund_fireworks_ai_2025-10-28_02", "rev_fireworks_ai_2025-10-28_01"), ("Fireworks AI", "fund_fireworks_ai_2026-07-16_03", "rev_fireworks_ai_2026-07-16_02"),
         ("Modal", "fund_modal_2025-09-29_11", "md8-rev-modal-2025-09"), ("Modal", "fund_modal_2026-05-21_12", "rev_modal_2026-05-21_03"), ("Modal", "fund_modal_2026-10-14_13", "rev_modal_2026-10-14_04"),
         ("fal", "fund_fal_2025-02-12_15", "fal8-rev-fal-2025-01"), ("fal", "fund_fal_2025-07-31_16", "fal8-rev-fal-2025-07"), ("fal", "fund_fal_2025-12-09_17", "fal8-rev-fal-2025-10b"), ("fal", "fund_fal_2026-04_18", "fal8-rev-fal-2026-03"), ("fal", "fund_fal_2026-11-03_19", "rev_fal_2026-11-03_06"),
         ("Together AI", "fund_together_ai_2024-03-13_07", "tg8-rev-bbg24"), ("Together AI", "fund_together_ai_2025-02-20_08", "tg8-rev-bbg25"), ("Together AI", "fund_together_ai_2026-07-01_09", "tg8-rev-nyt26"),
         ("Baseten", "bt-fund-07", "bt-rev-06"), ("Baseten", "bt-fund-09", "bt-rev-07")]
YEARS, RATE, TIMES = 5, .25, 20


def rows(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def multiples():
    f = {r["funding_id"]: r for r in rows("funding.csv")}; v = {r["revenue_id"]: r for r in rows("revenue.csv")}; out = []
    for c, a, b in PAIRS:
        x, y = f[a], v[b]
        if x["status"] == "reported" or y["type"] != "run_rate" or "estimate" in y["said_by"]:
            raise SystemExit(f"{a} and {b}: this pair breaks the rule")
        val, rate = float(x["valuation_usd_m"]), float(y["figure_usd_m"])
        out.append(dict(company=c, date=x["date"][:7], value_usd_m=val, run_rate_usd_m=rate, run_rate_of=y["period"], multiple=round(val / rate, 1), value_basis=x["valuation_basis"], evidence=max(x["evidence"], y["evidence"]), funding_id=a, revenue_id=b))
    return out


def growth():
    m = multiples(); out = []
    for c in dict.fromkeys(r["company"] for r in m):
        q = [r for r in m if r["company"] == c]; a, b = q[0], q[-1]
        out.append(dict(company=c, first=a["date"], last=b["date"], value_times=round(b["value_usd_m"] / a["value_usd_m"], 1), sales_times=round(b["run_rate_usd_m"] / a["run_rate_usd_m"], 1), multiple_times=round((b["value_usd_m"] / b["run_rate_usd_m"]) / (a["value_usd_m"] / a["run_rate_usd_m"]), 2)))
    return out


def needs():
    last = {r["company"]: r for r in multiples()}; up = (1 + RATE) ** YEARS; out = []
    for c, r in last.items():
        profit = r["value_usd_m"] * up / TIMES
        out.append(dict(company=c, value_usd_m=r["value_usd_m"], run_rate_usd_m=r["run_rate_usd_m"], value_in_five_years_usd_m=round(r["value_usd_m"] * up), profit_needed_usd_m=round(profit), **{f"sales_at_{k}_pct_usd_m": round(profit / (k / 100)) for k in (10, 20, 30)}, times_todays_sales_at_20_pct=round(profit / .2 / r["run_rate_usd_m"], 1)))
    return out


if __name__ == "__main__":
    for name, t in (("valuation_multiples", multiples()), ("valuation_growth", growth()), ("valuation_needs", needs())):
        with (ROOT / "calc" / f"{name}.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, t[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(t)
        print(f"\n{name}"); [print("  ", " | ".join(str(v) for v in r.values())) for r in t]
