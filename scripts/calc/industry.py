"""Entry, exit and money by year, by group and by founding period, counted from data/companies.csv, funding.csv and deals.csv.

    python scripts/calc/industry.py       # prints the tables and writes data/calc/industry_*.csv

Rules. Only companies that sell software or services are counted, chip makers apart. "Left" means bought, team hired away, or closed, in the year of
`ended`. Large firms founded before 2010 are left out of entry and exit, because inference is a small part of them. Money: announced or closed rounds
of equity with a published amount; loans are left out. Talks that the press reported are not counted. The file misses older and undisclosed rounds, so every sum is "at least".
"""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GONE = ("acquired", "license_and_hire", "closed")
PERIODS = [("to 2017", 2010, 2017), ("2018 to 2020", 2018, 2020), ("2021 to 2022", 2021, 2022), ("2023 to 2024", 2023, 2024), ("2025 to 2026", 2025, 2026)]


def rows(name):
    with (ROOT / "data" / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


year = lambda d: int(d[:4]) if d else None
soft = lambda c: c["software_or_services"] == "yes" and c["group"] != "chip_maker"
young = lambda c: soft(c) and year(c["founded"]) and year(c["founded"]) >= 2010


def by_year():
    cs = [c for c in rows("companies.csv") if young(c)]
    out = []
    for y in range(2014, 2027):
        got = [c for c in cs if year(c["founded"]) <= y]; off = [c for c in got if c["status"] in GONE and year(c["ended"]) and year(c["ended"]) <= y]
        out.append(dict(year=y, founded=sum(year(c["founded"]) == y for c in cs), left=sum(c["status"] in GONE and year(c["ended"]) == y for c in cs), at_work=len(got) - len(off)))
    return out


def fates():
    cs = [c for c in rows("companies.csv") if young(c)]; out = []
    for name, a, b in PERIODS:
        z = [c for c in cs if a <= year(c["founded"]) <= b]; n = lambda *s: sum(c["status"] in s for c in z)
        out.append(dict(founded=name, companies=len(z), independent=n("independent", "public"), part_or_agreed=n("subsidiary", "acquisition_pending"), bought=n("acquired", "license_and_hire"), closed=n("closed")))
    return out


def money():
    g = {c["company_id"]: c for c in rows("companies.csv")}; t = defaultdict(float); n = defaultdict(int)
    for r in rows("funding.csv"):
        c = g[r["company_id"]]
        if r["status"] != "reported" and r["amount_usd_m"] and "debt" not in r["round"].lower():
            k = (year(r["date"]), "chip makers" if c["group"] == "chip_maker" else "AI labs" if c["group"] == "ai_lab" else "software and services"); t[k] += float(r["amount_usd_m"]); n[k] += 1
    return [dict(year=y, kind=k, amount_usd_m=round(t[y, k], 1), rounds=n[y, k]) for y, k in sorted(t)]


def groups():
    f = defaultdict(list)
    for r in rows("funding.csv"):
        if r["status"] != "reported" and "debt" not in r["round"].lower():
            f[r["company_id"]].append(r)
    out = []
    for g in dict.fromkeys(c["group"] for c in rows("companies.csv")):
        z = [c for c in rows("companies.csv") if c["group"] == g]; n = lambda *s: sum(c["status"] in s for c in z)
        fr = [r for c in z for r in f[c["company_id"]]]
        out.append(dict(group=g, companies=len(z), independent=n("independent", "public"), part_or_agreed=n("subsidiary", "acquisition_pending"), bought=n("acquired", "license_and_hire"), closed=n("closed"), rounds=len(fr), announced_usd_m=round(sum(float(r["amount_usd_m"] or 0) for r in fr), 1),
                        owns=sum(c["compute_ownership"] == "owns" for c in z), rents=sum(c["compute_ownership"] == "rents" for c in z)))
    return out


if __name__ == "__main__":
    for name, t in (("industry_by_year", by_year()), ("industry_fates", fates()), ("industry_money", money()), ("industry_groups", groups())):
        with (ROOT / "data/calc" / f"{name}.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, t[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(t)
        print(f"\n{name}"); [print("  ", " | ".join(str(v) for v in r.values())) for r in t]
