"""Comparison 4.5.4: what 40 published comparisons of a private engine with an open one say. Data: data/calc/engine_comparisons.csv, engine_leads.csv."""
import csv
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[2]


def rows(name="engine_comparisons.csv"):
    return list(csv.DictReader((ROOT / "data" / "calc" / name).open(encoding="utf-8")))


def top(r):
    """The highest gain that the page gives."""
    return max(float(r[k]) for k in ("low", "middle", "high") if r[k])


def side(r):
    """Who ran the test: seller, audited contest, or neutral site."""
    t = r["tester"]
    if t.startswith("SemiAnalysis"):
        return "neutral"
    if "each side its own run" in t:
        return "audited"
    return "public" if "for the other" in t else "seller"


if __name__ == "__main__":
    q = rows(); print(len(q), "comparisons,", q[0]["date"], "to", q[-1]["date"])
    for k in ("seller", "public", "audited", "neutral"):
        print(k, sum(side(r) == k for r in q))
    same = [r for r in q if r["same_chips"] == "yes"]
    for y in (("2023", "2024"), ("2025", "2026")):
        v = [top(r) for r in same if r["date"][:4] in y]; print("same chips,", " and ".join(y), len(v), "comparisons, middle of the highest claims", round(median(v), 2))
    ver = [r for r in q if r["open_version"] and "not" not in r["open_version"]]; age = sorted(int(r["age_days"]) for r in q if r["age_days"]); print("version named:", len(ver), "; age known:", len(age), "from", age[0], "to", age[-1], "days, middle", median(age))
    for r in rows("engine_leads.csv"):
        print(f"{r['days']:>4} days  {r['lead']} -> {r['caught_by']}")
