"""Case 4.6.2: five older companies built on a free program, and three new ones. All inputs with source: data/calc/open_source_companies.csv and open_source_mix.csv."""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "calc" / "open_source_companies.csv"
SALES = {"Elastic": (88.2, 1739, 9), "Confluent": (65.2, 1166.7, 7), "HashiCorp": (53.9, 583.1, 5)}          # first and last filed revenue in $ million, years between
PAID = {"Confluent": (11000, 1166.7), "HashiCorp": (6400, 583.1), "Red Hat": (34000, 3400)}                  # price by IBM, revenue of the last full own year, $ million
ROUND = {"Inferact against Elastic": (150, 10), "RadixArk against Confluent": (100, 6.9)}



def years():
    """Years from the first release to the company: whole months, or whole years where one of the two months is not known."""
    out = {}
    with DATA.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            a, b = r["first_release"].split(" ")[0], r["company_founded"].split(" ")[0]
            if not a or not r["years_to_company"]:
                continue
            y = int(b[:4]) - int(a[:4]); out[r["company"]] = (y + (int(b[5:7]) - int(a[5:7])) / 12 if len(a) > 4 and len(b) > 4 else float(y), float(r["years_to_company"]))
    return out


if __name__ == "__main__":
    for k, (years_, printed) in years().items():
        if round(years_, 1) != printed:
            raise SystemExit(f"{k}: {years_:.2f} years by the dates, {printed} in the file")
        print(f"{k}: {years_:.1f} years from the first release to the company")
    for k, (a, b, n) in SALES.items():
        print(f"{k}: revenue {b / a:.0f} times in {n} years")
    for k, (p, r) in PAID.items():
        print(f"{k}: IBM paid {p / r:.1f} dollars for each dollar of yearly revenue")
    for k, (a, b) in ROUND.items():
        print(f"first round, {k}: {a / b:.0f} times")
