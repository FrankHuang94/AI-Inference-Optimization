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


if __name__ == "__main__":
    unittest.main()
