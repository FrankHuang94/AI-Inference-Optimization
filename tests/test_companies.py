"""Company pages against their tables: the printed scores, the one rule for all companies, and no table that nobody names."""
import csv
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = {"baseten": "baseten", "fireworks_ai": "fireworks-ai", "together_ai": "together-ai", "modal": "modal", "fal": "fal", "deepinfra": "deepinfra", "inferact": "inferact", "radixark": "radixark", "tensormesh": "tensormesh"}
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
            self.assertIn(p.name, text, f"{p.name} is named by no page and no script")


if __name__ == "__main__":
    unittest.main()
