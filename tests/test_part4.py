"""Comparisons and business cases of Part 4 against the tables they are written from."""
import csv
import re
import statistics
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts/calc"))
P4 = ROOT / "docs/part-4-companies"


def rows(name):
    with (ROOT / "data/calc" / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def text(name):
    return (P4 / name).read_text(encoding="utf-8")


class Comparisons(unittest.TestCase):
    def test_hosts(self):
        import host_bill
        self.assertEqual([{k: str(v) for k, v in r.items()} for r in host_bill.table()], rows("host_bill.csv"))
        s = text("comparisons/01-baseten-fireworks-together.md"); agent = [r for r in rows("host_bill.csv") if r["call"] == "agent"]
        self.assertEqual(sum(float(r["dearest_to_cheapest"]) < 1.0001 for r in agent), 4); self.assertEqual(len(agent), 8)
        self.assertIn("Of eight models that all three sell, four cost exactly the same everywhere", s)
        n = {r["group"][6:]: int(r["companies"]) for r in rows("host_customers.csv")}
        self.assertIn(f"{n['two of the three'] + n['all three']} of {n['one of the three'] + n['two of the three'] + n['all three']} companies", s)
        gap = {r["model"]: float(r["dearest_to_cheapest"]) for r in agent}
        self.assertEqual((round(100 * gap["GLM-5.3"] - 100), round(100 * gap["DeepSeek V4.1 Flash 1214"] - 100)), (36, 67)); self.assertIn("asks 36% and 67% more", s)

    def test_training_lists(self):
        q = {(r["host"], r["model"]): r for r in rows("training_prices.csv")}
        for m in ("DeepSeek V4.1 Flash 1017", "Qwen3.6 35B-A3B"):
            for k in ("prefill_usd_per_mtok", "sample_usd_per_mtok", "train_usd_per_mtok"):
                self.assertAlmostEqual(float(q["Baseten", m][k]), .8 * float(q["Fireworks AI", m][k]), delta=.006)

    def test_engines(self):
        s = text("comparisons/03-inferact-radixark.md"); v = [float(r["middle_ratio"]) for r in rows("sglang_vllm_pairs.csv")]
        self.assertIn(f"On {len(v)} pairs of public runs vLLM was ahead {sum(x < .95 for x in v)} times and SGLang {sum(x > 1.05 for x in v)} times", s)
        z = rows("zero_days.csv"); get = lambda e, k: [int(r[k]) for r in z if r["engine"] == e]
        for k, a, b in (("days_to_main", "3", "7.5"), ("days_to_stable", "16", "18")):
            self.assertEqual((f"{statistics.median(get('vLLM', k)):g}", f"{statistics.median(get('SGLang', k)):g}"), (a, b))
            self.assertRegex(s, rf"\| {re.escape(a)} \| {re.escape(b)} \| A \|")


class Cases(unittest.TestCase):
    def test_tables_are_what_the_scripts_write(self):
        import price_war
        import valuations
        same = lambda t, name: self.assertEqual([{k: str(v) for k, v in r.items()} for r in t], rows(name))
        same(price_war.table(), "price_war_offers.csv"); same(price_war.summary(), "price_war_summary.csv")
        same(valuations.multiples(), "valuation_multiples.csv"); same(valuations.growth(), "valuation_growth.csv"); same(valuations.needs(), "valuation_needs.csv")

    def test_growth_is_the_product_of_its_two_parts(self):
        for r in rows("valuation_growth.csv"):
            self.assertAlmostEqual(float(r["value_times"]) / (float(r["sales_times"]) * float(r["multiple_times"])), 1, delta=.05)


class Index(unittest.TestCase):
    """The index of the 35 short profiles, and the table of all sixteen scores, against the tables behind them."""

    def test_counts_of_the_35(self):
        s = text("profiles/README.md"); q = rows("short_profiles.csv"); self.assertEqual(len(q), 35); word = {6: "Six", 3: "Three", 13: "Thirteen", 19: "nineteen"}
        n = {k: sum(r["engine"] == k for r in q) for k in ("own_closed", "open", "none", "not_stated")}
        self.assertIn(f"Of 35 firms {n['own_closed']} sell from a closed engine of their own. {word[n['open']]} build mainly", s); self.assertIn(f"{word[n['none']]} need none", s); self.assertIn(f"{word[n['not_stated']]} do not say", s)
        self.assertIn(f"For {word[sum(r['security_case_2026'] == 'yes' for r in q)]} we found a hole", s)
        for r in q:
            line = next(x for x in s.split("\n") if x.startswith(f"| [{r['name']}]("))
            self.assertIn(r["one_line"], line); self.assertIn(r["sells"], line)
            if r["security_case_2026"] != "no": self.assertTrue(r["security_case"] and r["security_source"].startswith("https://"), r["name"])

    def test_same_tests_for_all(self):
        s = text("profiles/README.md")
        for r in rows("short_tests.csv"):
            line = next(x for x in s.split("\n") if x.startswith(f"| {r['name']} |"))
            if r["math_right_of_30"]: self.assertIn(f"| {r['math_right_of_30']} of 30", line)
            if r["epoch_dec_2025_points_behind"]: self.assertIn(f"| {r['epoch_dec_2025_points_behind']} ({r['epoch_results']} results) |", line)
            if r["places_by_time_dec_2026"]: self.assertIn(r["places_by_time_dec_2026"], line)

    def test_verdicts_of_all_sixteen(self):
        from ast import literal_eval
        src = (ROOT / "scripts/viz/market.py").read_text(encoding="utf-8"); v = literal_eval(next(x for x in src.split("\n") if x.startswith("VERDICT = "))[10:]); path = {"fireworks_ai": "fireworks-ai", "together_ai": "together-ai", "gimlet_labs": "gimlet-labs", "red_hat": "red-hat"}
        self.assertEqual((len(v["Temporary"].split()), len(v["Unproven"].split())), (11, 5))
        for word, names in v.items():
            for c in names.split():
                s = text(f"deep-dives/{path.get(c, c)}.md"); self.assertRegex(s, rf"\*\*Verdict: {word.lower()}", c); self.assertRegex(s, rf"\| Verdict \| \*\*{word}", c)
        self.assertIn("Eleven have a temporary advantage, five an unproven one, none a durable one", text("4.01-market-map.md"))

    def test_deals_are_counted_in_three_forms(self):
        import deal_results as D
        from collections import Counter
        s = text("4.08-deals.md"); n = len(D.rows()); k, l, h = D.known(), D.known("license"), D.known("hire"); c = Counter(r["result_kind"] for r in k)
        self.assertIn(f"**{n} deals since 2023**", s); self.assertIn(f"For {len(k)} completed purchases we know the result: {c['kept']} products are still on offer, {c['folded_in']} went into the buyer's own, {c['closed']} ended, {c['opened']} was given away", s)
        self.assertIn(f"Source: our look at {len(k)} products", s); self.assertIn(f"Prices are missing for {sum(not r['price'] for r in D.rows())} of the {n}", s)
        self.assertEqual((len(h), {r["result_kind"] for r in h}, len(l), sum(r["result_kind"] == "kept" for r in l)), (6, {"closed"}, 6, 4))
        for g, name in (("chip makers", "Chip makers"), ("clouds and hosts", "Clouds and hosts"), ("other buyers", "Other buyers"), ("AI labs", "AI labs")):
            z = Counter(r["result_kind"] for r in k if r["group"] == g); self.assertRegex(s, rf"{name} {sum(z.values())}: {z['kept']}\D")

    def test_labs_are_sorted_alike(self):
        a, b = text("4.01-market-map.md"), text("4.07-in-house-teams.md")
        for group in ("DeepSeek, Z.ai, Mistral, Meta", "Moonshot, MiniMax, Thinking Machines"):
            self.assertIn(group, a); self.assertIn(group, b)


if __name__ == "__main__":
    unittest.main()
