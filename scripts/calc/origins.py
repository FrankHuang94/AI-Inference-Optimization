"""Page 4.9 (people and origins): where the founders of 41 covered software firms come from, how long an idea took to become a firm, and what the firms are worth.

Data: data/calc/company_origins.csv, breakthrough_people.csv; values from data/funding.csv and data/deals.csv.
Rule L (laboratory): a named founder was professor, researcher or doctoral student at a university or public institute when the firm started, or had finished there at most two years before.
Rule T (big company): a founder came within two years from a team for AI frameworks, compilers, chips or platforms at a firm with more than 10,000 employees.
"weak": the letter of the rule fits, but the proof is thin. Every count is given without and with the weak cases.
"""
import csv
from collections import Counter
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[2]
TOOLS = {"engine_company", "cache_memory_software", "compiler_optimization", "model_compression", "local_edge"}
SERVICES = {"inference_cloud", "serverless_platform", "media_inference"}
ALIAS = {"octoai": ("OctoAI", "OctoML"), "hugging_face": ("Hugging Face",), "ggml_ai": ("ggml",), "nexusflow": ("Nexusflow",)}


def read(name, folder="data/calc"):
    return list(csv.DictReader((ROOT / folder / name).open(encoding="utf-8")))


def firms(covered=True):
    return [r for r in read("company_origins.csv") if (r["in_count_of_41"] == "yes") == covered]


def boxes(weak):
    ok = ("yes", "weak") if weak else ("yes",); c = Counter()
    for r in firms():
        a, b = r["founder_from_laboratory"] in ok, r["founder_from_big_tech_ai_team"] in ok; c["both" if a and b else "laboratory only" if a else "big company only" if b else "neither"] += 1
    return c


def gaps():
    """Years from the first public work to the firm, laboratory firms with a date; True = one of the 41."""
    return sorted((float(r["years_from_work_to_company"]), r["name"], r["in_count_of_41"] == "yes", r["founded"][:4]) for r in read("company_origins.csv") if r["years_from_work_to_company"] and r["founder_from_laboratory"] != "no")


def values():
    """Last public value of each covered firm: the latest round with a value (closed or announced) or the price of a sale. Talks are left out, and so is the agreed sale of a part of a firm (Decart's software)."""
    fund, deals, names = read("funding.csv", "data"), read("deals.csv", "data"), {r["company_id"]: r["name"] for r in read("companies.csv", "data")}; out = {}
    for o in firms():
        i = o["company_id"]; who = ALIAS.get(i) or (names[i].split(" (")[0],)
        c = [(r["date"], float(r["valuation_usd_m"])) for r in fund if r["company_id"] == i and r["valuation_usd_m"] and r["status"] in ("closed", "announced")]
        c += [(r["date"], float(r["price_usd_m"])) for r in deals if r["price_usd_m"] and any(n.lower() in r["target"].lower() for n in who) and r["structure"] in ("acquisition", "asset_purchase", "license_and_hire") and r["status"] in ("completed", "announced") and not (r["structure"] == "asset_purchase" and r["status"] == "announced")]
        if c:
            out[i] = (max(c)[1], o)
    return out


if __name__ == "__main__":
    q = firms(); print(len(q), "covered firms; clear cases", dict(boxes(False)), "; with weak cases", dict(boxes(True)))
    lab = lambda r, weak=True: r["founder_from_laboratory"] in (("yes", "weak") if weak else ("yes",))
    for name, g in (("tools", TOOLS), ("services", SERVICES)):
        z = [r for r in q if r["group"] in g]; print(name, len(z), "with a laboratory founder", sum(map(lab, z)), "clear", sum(lab(r, False) for r in z))
    print("born in the laboratory", sum(r["product_began_in_laboratory"] == "yes" for r in q), "partly", sum(r["product_began_in_laboratory"].startswith("part") for r in q), "; professor among the founders", sum(r["professor_among_founders"] == "yes" for r in q))
    c = [(a, int(y)) for a, _, inside, y in gaps() if inside]; print("covered firms, middle by year of founding:", {n: (len(z), median(z)) for n, z in (("until 2020", [a for a, y in c if y <= 2020]), ("2021 to 2023", [a for a, y in c if 2021 <= y <= 2023]), ("2025 and later", [a for a, y in c if y >= 2025]))})
    g = gaps(); print("years from work to firm:", len(g), "middle", median(a for a, *_ in g), "range", g[0][:2], g[-1][:2], "; covered and born in a laboratory:", median(a for a, n, c, _ in g if c and next(r for r in q if r["name"] == n)["product_began_in_laboratory"] == "yes"))
    v = values()
    for name, f in (("laboratory", lab), ("no laboratory", lambda r: not lab(r))):
        s = [a for a, o in v.values() if f(o) and o["group"] != "chip_maker"]; print(name, "values", len(s), "middle", median(s))
        for n2, gr in (("services", SERVICES), ("tools", TOOLS)):
            t = sorted(a for a, o in v.values() if f(o) and o["group"] in gr); print("   ", n2, len(t), median(t) if t else None, t)
    print("fates", Counter(r["fate"] for r in read("breakthrough_people.csv")))
