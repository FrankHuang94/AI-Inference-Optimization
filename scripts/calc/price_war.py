"""What one full hour of a chip brings at the list price of each offer of DeepSeek V4.1 Flash 1214, on a newer and on an older chip.

    python scripts/calc/price_war.py       # prints the summary and writes data/calc/price_war_offers.csv and price_war_summary.csv

Work: two points of the public benchmark InferenceX with recorded coding sessions, December 2026, free engine vLLM, at nearly the same speed for each user:
nine of ten users get at least 148.4 and 151.3 tokens a second (field "headline" of the results 449742 and 449422 at InferenceX). In curves.csv they are f-cv-v41-b200-09
(B200, 8 chips, vLLM build of 17 December) and f-cv-v41-h200-14 (H200, 8 chips, vLLM 0.35.0, 12 December). Their totals count cached text.
The maker has two prices. The list has the one of its cheap hours; in its dear hours every price is twice as high.
Income = 3,600 s x (new text x its price + cached text x its price + written text x its price). An offer without a price for cached text pays the full one.
Rent: list prices of one seller for both chips, DeepInfra, 30 December 2026: $4.89 and $3.49 an hour (gpu_prices.csv).
Both chips are priced with the same text, the mix of the B200 test (96.2% of what is read is cached, 0.72% of all tokens are written). In the H200 test it was 97.7% and 0.57%.
With the same text the income follows the work: 12.3 times as much.
What this leaves out: idle hours, staff, network, failed requests, discounts, the fee of a marketplace. The test keeps the chip full and has 96% to 98% cached text; the
market has about 91%. The benchmark ran the version of the model before 1214, which has the same size.
"""
import csv
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "data"
POINTS = {"B200": ("f-cv-v41-b200-09", "di8-gpu-b200"), "H200": ("f-cv-v41-h200-14", "di8-gpu-h200")}
P90 = {"B200": 148.4, "H200": 151.3}       # tokens a second that nine of ten users get at least


def rows(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def income(point, mix, new, cached, out):
    """Dollars for one full hour of a chip: its tokens a second (point), with the shares of new, cached and written text of another test (mix)."""
    total = float(point["total_tps_per_gpu"]); written = total * float(mix["output_tps_per_gpu"]) / float(mix["total_tps_per_gpu"]); hit = float(mix["cache_hit_rate"]); read = total - written
    return 3600 * (read * (1 - hit) * new + read * hit * cached + written * out) / 1e6


def table():
    curve = {r["point_id"]: r for r in rows("curves.csv")}; out = []
    for r in rows("calc/flash_offers.csv"):
        if r["model"] != "DeepSeek V4.1 Flash 1214" or "own list" in r["seller"]:
            continue
        p = [float(r[k] or r["input_usd_per_mtok"]) for k in ("input_usd_per_mtok", "cached_usd_per_mtok", "output_usd_per_mtok")]
        out.append(dict(seller=r["seller"], offer=r["offer"], number_format=r["number_format"], **{f"{c.lower()}_income_usd_per_hour": round(income(curve[k], curve[POINTS["B200"][0]], *p), 2) for c, (k, _) in POINTS.items()}))
    return sorted(out, key=lambda r: r["b200_income_usd_per_hour"])


def summary():
    rent = {r["gpu_price_id"]: float(r["usd_per_gpu_hour"]) for r in rows("gpu_prices.csv")}; curve = {r["point_id"]: r for r in rows("curves.csv")}; t = table(); out = []
    maker = next(r for r in t if r["offer"] == "deepseek"); own = next(r for r in rows("calc/flash_offers.csv") if r["offer"] == "deepseek" and r["model"] == "DeepSeek V4.1 Flash 1214" and "own list" not in r["seller"]); price = [float(own[k]) for k in ("input_usd_per_mtok", "cached_usd_per_mtok", "output_usd_per_mtok")]
    exact = {c: income(curve[k], curve[POINTS["B200"][0]], *price) for c, (k, _) in POINTS.items()}
    for c, (k, g) in POINTS.items():
        v = [r[f"{c.lower()}_income_usd_per_hour"] for r in t]; m = maker[f"{c.lower()}_income_usd_per_hour"]
        out.append(dict(chip=c, speed_nine_of_ten_users_tps=P90[c], speed_middle_user_tps=curve[k]["speed_per_user_tps"], total_tps_per_chip=curve[k]["total_tps_per_gpu"], test_date=curve[k]["as_of"], rent_usd_per_hour=rent[g], offers=len(v), offers_above_the_rent=sum(x > rent[g] for x in v),
                        cheapest_income=min(v), middle_income=round(statistics.median(v), 2), income_at_the_makers_price=m, income_in_its_dear_hours=round(2 * exact[c], 2), busy_share_needed_at_the_makers_price_pct=round(100 * rent[g] / m)))
    return out


if __name__ == "__main__":
    for name, t in (("price_war_offers", table()), ("price_war_summary", summary())):
        with (ROOT / "calc" / f"{name}.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, t[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(t)
        print(f"\n{name}: {len(t)} rows"); [print("  ", r) for r in (t if len(t) < 5 else t[:3])]
