"""Entry, exit and money by year, by kind and by founding period, counted from data/companies.csv, funding.csv and data/calc/company_life.csv.

    python scripts/calc/industry.py       # prints the tables and writes data/calc/industry_*.csv

Rules. Every company has a kind in company_life.csv. Entry and exit count only the kind "inference software or service": firms and two non-profits whose main
work is to run, speed up or route models that others made, or to supply the tools and closed rooms (sandboxes) that go with it. Model makers, chip makers, clouds that
only rent GPUs and large, older or general firms are left out. "Left" means sold, closed, or team hired away, in the year of `ended`. Sold: the buyer or the firm calls
the purchase done, also where we found no closing day. An agreement that waits for its closing does not count. A firm that changed its product and lives on has not left.
Money: announced or closed rounds of equity with a published amount. Left out: loans, sales of old shares, parts of a round that has its own row, amounts that a firm was
still aiming for, and talks that the press reported. We looked for companies that ended, so the counts are no survival rate, and every sum of money is "at least".
"""
import csv
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GONE = ("acquired", "license_and_hire", "closed")
KIND = "inference software or service"
PERIODS = [("to 2017", 2010, 2017), ("2018 to 2020", 2018, 2020), ("2021 to 2022", 2021, 2022), ("2023 to 2024", 2023, 2024), ("2025 to 2026", 2025, 2026), ("not known", 0, 0)]


def rows(name):
    with (ROOT / "data" / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


year = lambda d: int(d[:4]) if d else 0
KINDS = {r["company_id"]: r["kind"] for r in rows("calc/company_life.csv")}
ours = lambda: [c for c in rows("companies.csv") if KINDS[c["company_id"]] == KIND]


def new_money(r):
    """A round that counts: published amount, closed or announced, no loan, no sale of old shares, no mere target, not a part of another row."""
    n, t = r["notes"].lower(), r["round"].lower()
    return r["status"] != "reported" and r["amount_usd_m"] and "debt" not in t and "sale of" not in t and "target" not in t and "do not sum" not in n and "do not add" not in n


def by_year():
    cs = ours(); out = []
    for y in range(2013, 2027):
        z = [c for c in cs if c["status"] in GONE and year(c["ended"]) == y]; got = [c for c in cs if 0 < year(c["founded"]) <= y]; off = [c for c in got if c["status"] in GONE and 0 < year(c["ended"]) <= y]
        out.append(dict(year=y, founded=sum(year(c["founded"]) == y for c in cs), left=len(z), sold=sum(c["status"] == "acquired" for c in z), closed=sum(c["status"] == "closed" for c in z), team_hired_away=sum(c["status"] == "license_and_hire" for c in z), at_work=len(got) - len(off)))
    return out


def fates():
    cs = ours(); out = []
    for name, a, b in PERIODS:
        z = [c for c in cs if a <= year(c["founded"]) <= b]; n = lambda *s: sum(c["status"] in s for c in z)
        out.append(dict(founded=name, companies=len(z), independent=n("independent", "public"), part_or_agreed=n("subsidiary", "acquisition_pending"), bought=n("acquired", "license_and_hire"), closed=n("closed")))
    return out


def money():
    t = defaultdict(float); n = defaultdict(int)
    for r in rows("funding.csv"):
        if new_money(r):
            k = (year(r["date"]), KINDS[r["company_id"]]); t[k] += float(r["amount_usd_m"]); n[k] += 1
    return [dict(year=y, kind=k, amount_usd_m=round(t[y, k], 1), rounds=n[y, k]) for y, k in sorted(t)]


def top_2026():
    t = defaultdict(float); name = {c["company_id"]: c["name"] for c in rows("companies.csv")}
    for r in rows("funding.csv"):
        if r["date"][:4] == "2026" and new_money(r) and KINDS[r["company_id"]] == KIND:
            t[r["company_id"]] += float(r["amount_usd_m"])
    s = sum(t.values()); return [dict(company=name[k], amount_usd_m=round(v, 1), share_pct=round(100 * v / s, 1)) for k, v in sorted(t.items(), key=lambda q: -q[1])[:12]]


CHIP = "NVIDIA AMD Intel Qualcomm Xilinx STMicroelectronics d-Matrix Rebellions Groq".split()
HOST = ["Amazon", "CoreWeave", "Crusoe", "Nebius", "DigitalOcean", "Cloudflare", "Akamai", "OVHcloud", "Baseten", "Fireworks AI", "Together AI", "Modal", "Lightning AI", "Nscale", "Prime Intellect"]
MODEL = ["OpenAI", "Anthropic", "Mistral AI", "Meta", "Google", "Light Years Beyond"]


def side(buyer):
    b = buyer.split(" (")[0]
    return "chip maker" if b in CHIP else "cloud or token host" if b in HOST else "phone maker" if b == "Apple" else "model maker" if b in MODEL else "software, data, security or other firm"


def buyers():
    """Who bought, by what was sold and by period, from data/calc/shakeout.csv: sales, teams hired away, mergers, and one closed firm whose rest was bought."""
    z = [r for r in rows("calc/shakeout.csv") if r["what_happened"] in ("sold", "team hired away", "merged") or (r["what_happened"] == "closed" and r["buyer"])]
    t = defaultdict(int)
    for r in z:
        t[r["wave"], "to 2025" if int(r["year"]) < 2026 else "2026", side(r["buyer"])] += 1
    return [dict(sold=w, period=p, buyer=b, companies=n) for (w, p, b), n in sorted(t.items())]


def buyers_and_leavers():
    """How the buyers' table and the count of leavers fit together: which purchases are of counted firms, and in which state."""
    z = [r for r in rows("calc/shakeout.csv") if r["what_happened"] in ("sold", "team hired away", "merged") or (r["what_happened"] == "closed" and r["buyer"])]
    plain = lambda s: re.sub(r"[^a-z0-9]", "", re.sub(r"\(.*?\)", "", s.lower())); gone = {plain(c["name"]) for c in ours() if c["status"] in ("acquired", "license_and_hire", "closed")}
    known = lambda x: x in gone or (len(x) > 4 and any(g.startswith(x) for g in gone))                      # "Seldon" is "Seldon Technologies"
    left = sum(any(known(plain(x)) for x in [r["name"], *re.findall(r"\(first ([^)]*)\)", r["name"])]) for r in z); n = lambda s: sum(r["status"].startswith(s) for r in z)
    return [dict(purchases=len(z), of_firms_counted_as_left=left, of_others=len(z) - left, agreed_not_closed=n("agreed"), closing_day_not_found=n("announced"))]


def ages():
    """Age of a company in the year in which it left."""
    out = []
    for name, a, b in (("2018 to 2022", 2018, 2022), ("2023 to 2024", 2023, 2024), ("2025 to 2026", 2025, 2026)):
        z = sorted(year(c["ended"]) - year(c["founded"]) for c in ours() if c["status"] in GONE and c["founded"] and a <= year(c["ended"]) <= b)
        out.append(dict(left=name, companies=len(z), middle_age=z[len(z) // 2], youngest=z[0], oldest=z[-1]))
    return out


def groups():
    f = defaultdict(list)
    for r in rows("funding.csv"):
        if new_money(r):
            f[r["company_id"]].append(r)
    out = []
    for g in dict.fromkeys(c["group"] for c in rows("companies.csv")):
        z = [c for c in rows("companies.csv") if c["group"] == g]; n = lambda *s: sum(c["status"] in s for c in z)
        fr = [r for c in z for r in f[c["company_id"]]]
        out.append(dict(group=g, companies=len(z), independent=n("independent", "public"), part_or_agreed=n("subsidiary", "acquisition_pending"), bought=n("acquired", "license_and_hire"), closed=n("closed"), rounds=len(fr), announced_usd_m=round(sum(float(r["amount_usd_m"] or 0) for r in fr), 1),
                        owns=sum(c["compute_ownership"] == "owns" for c in z), rents=sum(c["compute_ownership"] == "rents" for c in z)))
    return out


if __name__ == "__main__":
    for name, t in (("industry_by_year", by_year()), ("industry_fates", fates()), ("industry_money", money()), ("industry_top_2026", top_2026()), ("industry_buyers", buyers()), ("industry_buyers_check", buyers_and_leavers()), ("industry_ages", ages()), ("industry_groups", groups())):
        with (ROOT / "data/calc" / f"{name}.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, t[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(t)
        print(f"\n{name}"); [print("  ", " | ".join(str(v) for v in r.values())) for r in t]
