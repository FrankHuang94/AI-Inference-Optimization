"""Case 4.6.2: five older companies built on a free program, and three new ones. All inputs with source: data/calc/open_source_companies.csv and open_source_mix.csv."""
FIRST = {"Elastic": (2010 + 1 / 12, 2012.0), "Confluent": (2011 + 10 / 365, 2014 + 8 / 12), "Databricks": (2010.0, 2013.0), "HashiCorp": (2010 + 2 / 12, 2012.0), "Inferact": (2023 + 169 / 365, 2025 + 10 / 12), "RadixArk": (2024 + 15 / 365, 2025 + 7 / 12)}   # first release, company (years)
SALES = {"Elastic": (88.2, 1739, 9), "Confluent": (65.2, 1166.7, 7), "HashiCorp": (53.9, 583.1, 5)}          # first and last filed revenue in $ million, years between
PAID = {"Confluent": (11000, 1166.7), "HashiCorp": (6400, 583.1), "Red Hat": (34000, 3400)}                  # price by IBM, revenue of the last full own year, $ million
ROUND = {"Inferact against Elastic": (150, 10), "RadixArk against Confluent": (100, 6.9)}

if __name__ == "__main__":
    for k, (a, b) in FIRST.items():
        print(f"{k}: {b - a:.1f} years from the first release to the company")
    for k, (a, b, n) in SALES.items():
        print(f"{k}: revenue {b / a:.0f} times in {n} years")
    for k, (p, r) in PAID.items():
        print(f"{k}: IBM paid {p / r:.1f} dollars for each dollar of yearly revenue")
    for k, (a, b) in ROUND.items():
        print(f"first round, {k}: {a / b:.0f} times")
