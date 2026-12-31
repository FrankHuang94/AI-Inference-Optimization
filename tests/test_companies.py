"""Company pages against their tables: the printed scores, the one rule for all companies, and no table that nobody names."""
import csv
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = {"baseten": "baseten", "fireworks_ai": "fireworks-ai", "together_ai": "together-ai", "modal": "modal", "fal": "fal", "deepinfra": "deepinfra", "inferact": "inferact", "radixark": "radixark", "tensormesh": "tensormesh",
         "openrouter": "openrouter", "siliconflow": "siliconflow", "nvidia": "nvidia", "modular": "modular", "gimlet_labs": "gimlet-labs", "anyscale": "anyscale", "red_hat": "red-hat"}
ROW = re.compile(r"^\| (Speed or cost lead|Workflow lock-in|Influence over open source|Access to chips|Customer relationships|Proprietary workload data|Talent|Neutrality|Access to capital) \| (\d) \|", re.M)


def rows(name):
    with (ROOT / "data" / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


class Companies(unittest.TestCase):
    def test_printed_scores_are_those_of_the_table(self):
        t = rows("calc/advantage_scores.csv")
        for cid, page in PAGES.items():
            q = [r for r in t if r["company_id"] == cid]
            self.assertEqual(len(q), 9, cid)
            printed = dict(ROW.findall((ROOT / f"docs/part-4-companies/deep-dives/{page}.md").read_text(encoding="utf-8")))
            for r in q:
                self.assertEqual(printed[r["factor"].replace(" across chips and models", "")], r["score"], f"{page}: {r['factor']}")
                self.assertTrue(r["evidence_for"] and r["evidence_against"], f"{page}: {r['factor']} needs both sides")

    def test_chart_text_names_the_same_scores(self):
        word = {"0": "score 0", "1": "1", "2": "2", "3": "3", "4": "4", "5": "5"}
        for cid, page in PAGES.items():
            s = (ROOT / f"docs/assets/charts/{page.replace('-ai', '')}-advantage.svg").read_text(encoding="utf-8")
            desc = re.search(r"<desc[^>]*>(.*?)</desc>", s, re.S).group(1)
            for r in rows("calc/advantage_scores.csv"):
                if r["company_id"] == cid:
                    self.assertIn(f"{r['factor']} {word[r['score']]}", desc, page)

    def test_every_company_page_names_its_ties_to_the_maker_of_the_author(self):
        for page in PAGES.values():
            self.assertIn("(Conflict note: Anthropic made the author of this page.", (ROOT / f"docs/part-4-companies/deep-dives/{page}.md").read_text(encoding="utf-8"), page)

    def test_every_table_behind_a_page_is_named_somewhere(self):
        text = "\n".join(p.read_text(encoding="utf-8") for d in ("docs", "scripts", "tests", "labs") for p in (ROOT / d).rglob("*") if p.suffix in (".md", ".py", ".html") and "interactive" not in p.parts[-2:])
        for p in sorted((ROOT / "data/calc").glob("*.csv")):
            self.assertTrue(p.name in text, f"{p.name} is named by no page and no script")

    def test_counts_on_the_pages_are_those_of_the_tables(self):
        page = lambda n: (ROOT / f"docs/part-4-companies/{n}").read_text(encoding="utf-8")
        db = page("4.02-database.md"); n = {k: len(rows(f"{k}.csv")) for k in ("companies", "funding", "revenue", "deals", "prices")}
        self.assertIn(f"**{n['companies']} companies**", db)
        self.assertIn(f"{n['funding']} funding rounds, {n['revenue']} revenue figures, {n['deals']} deals and {n['prices']} token prices", db)
        kinds = {k: sum(r["type"] == k for r in rows("revenue.csv")) for k in ("run_rate", "recognized", "bookings", "forecast", "not_stated")}
        self.assertIn(f"{kinds['run_rate']} of {n['revenue']}, are *run rates*", db)
        self.assertIn(f"{kinds['recognized']} are *recognized*", db)
        h = page("4.00-history.md"); year = {r["year"]: r for r in rows("calc/industry_by_year.csv")}; b = rows("calc/industry_buyers_check.csv")[0]; yc = {r["batch_year"]: r["in_this_field"] for r in rows("calc/yc_by_year.csv")}
        self.assertIn(f"{b['of_firms_counted_as_left']} of these {b['purchases']} deals", h)
        self.assertIn(f"The {b['of_others']} remaining deals", h)
        self.assertIn(f"took {yc['2023']} firms of this field in 2023, {yc['2024']} in 2024, {yc['2025']} in 2025 and {yc['2026']} in 2026", h)
        n_ours = sum(r["kind"] == "inference software or service" for r in rows("calc/company_life.csv"))
        self.assertIn(f"We know {n_ours} companies", h)
        self.assertIn(f"{year['2023']['founded']} of the {n_ours} were founded in 2023, and {int(year['2026']['sold']) + int(year['2026']['closed']) + int(year['2026']['team_hired_away'])} left in 2026", h)
        left = sum(int(r[k]) for r in year.values() for k in ("sold", "closed", "team_hired_away"))
        self.assertIn(f"among the {left} leavers", h)


if __name__ == "__main__":
    unittest.main()
