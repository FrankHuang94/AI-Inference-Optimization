"""Page 4.8 (deals): what became of the products after a sale, days of notice, and how listed buyers book the price.
Data: data/calc/deal_results.csv, deal_accounts.csv; buyer, date and form from data/deals.csv.

Rule for a result. kept: outsiders can still buy or use it, also under a new name. folded_in: no longer sold on its own. closed: the service for outsiders ended, or its end is announced. opened: given away as a whole.
Purchases and licenses with hiring are counted apart, because in a license the buyer never owned the product. Rows marked unknown or too_early and deals that are only reported have no result.
"""
import csv
import datetime as dt
from collections import Counter
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[2]
CHIPS = ("NVIDIA", "AMD", "Qualcomm", "STMicro", "Rebellions", "d-Matrix", "Groq", "Astera", "Intel", "Micron")
CLOUDS = ("CoreWeave", "Nebius", "DigitalOcean", "Cloudflare", "Akamai", "OVH", "Together", "Baseten", "Fireworks", "Modal", "fal", "Crusoe", "Voltage", "IREN", "Nscale", "Amazon", "Microsoft", "Google", "Prime", "DeepInfra")
LABS = ("Anthropic", "OpenAI", "Meta", "Mistral", "SpaceX", "Light Years", "Hugging")
KINDS = ("kept", "folded_in", "closed", "opened")


def read(name, folder="data/calc"):
    return list(csv.DictReader((ROOT / folder / name).open(encoding="utf-8")))


def group(buyer):
    for name, who in (("chip makers", CHIPS), ("clouds and hosts", CLOUDS), ("AI labs", LABS)):
        if buyer.startswith(who):
            return name
    return "other buyers"


def day(d):
    return (d + "-15-15")[:10] if len(d) < 10 else d


def rows():
    """All results with buyer, target, date, form and status of the deal."""
    deal = {r["deal_id"]: r for r in read("deals.csv", "data")}
    out = []
    for r in read("deal_results.csv"):
        d = deal[r["deal_id"]]; out.append(r | dict(buyer=d["buyer"], target=d["target"], day=day(d["date"]), structure=d["structure"], status=d["status"], price=d["price_usd_m"], group=group(d["buyer"])))
    return out


def known(form="purchase"):
    """Deals with a known result: form "purchase" (whole firms, mergers, parts of a firm) or "license" (license and hire)."""
    return [r for r in rows() if (r["structure"] == "license_and_hire") == (form == "license") and r["status"] in ("completed", "announced") and r["result_kind"] in KINDS]


def notice():
    """Days from the notice to the end of the service. Deals that are only reported are left out."""
    return sorted((int(r["notice_days"]), r["target"]) for r in rows() if r["notice_days"] and r["status"] != "reported")


def priced():
    """Completed purchases with a known price in $ million, largest first. World Labs is no firm of this list: it makes models."""
    return sorted((r for r in rows() if r["structure"] != "license_and_hire" and r["status"] == "completed" and r["price"]), key=lambda r: -float(r["price"]))


def books():
    """Deals with a split of the price: sums in $ million of price, goodwill, technology, other named assets."""
    q = [r for r in read("deal_accounts.csv") if r["goodwill_usd_m"] and r["price_usd_m"]]; f = lambda r, k: float(r[k] or 0)
    return q, {k: sum(f(r, k) for r in q) for k in ("price_usd_m", "goodwill_usd_m", "technology_usd_m", "other_intangibles_usd_m")}


if __name__ == "__main__":
    q = rows(); k = known(); l = known("license"); print(len(q), "deals;", len(k), "purchases with a known result:", dict(Counter(r["result_kind"] for r in k)), ";", len(l), "licenses with hiring:", dict(Counter(r["result_kind"] for r in l)))
    p = priced(); print(len(p), "completed purchases with a price, from", p[-1]["price"], "to", p[0]["price"], "; prices missing for", sum(not r["price"] for r in q), "of", len(q))
    for g in ("chip makers", "clouds and hosts", "other buyers", "AI labs"):
        print("  ", g, dict(Counter(r["result_kind"] for r in k if r["group"] == g)))
    n = notice(); print("notice:", n, "middle", median(a for a, _ in n))
    x = sorted((dt.date.fromisoformat(r["result_date"]) - dt.date.fromisoformat(r["day"])).days for r in q if r["result_kind"] == "closed" and len(r["result_date"]) == 10 and r["result_date"] != "2026-12-31" and r["status"] != "reported"); print("days from the deal to the end:", len(x), x, "middle", median(x))
    b, s = books(); print(len(b), "deals with a split:", {a: round(v) for a, v in s.items()}, f"goodwill {100 * s['goodwill_usd_m'] / s['price_usd_m']:.0f}%, technology {100 * s['technology_usd_m'] / s['price_usd_m']:.0f}%")
