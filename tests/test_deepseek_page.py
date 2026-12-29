"""The DeepSeek page and its calculation must not drift apart."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/calc"))
import deepseek_day as D  # noqa: E402

page = (ROOT / "docs/part-2-techniques/case-studies/02-deepseek-inference-system.md").read_text()
d = D.run()


def up(x):
    """Round half up, as a reader would."""
    return int(x + .5)


class TestDeepSeek(unittest.TestCase):
    def test_reconciles_with_published_totals(self):
        self.assertEqual(d["cost"], D.STATED["cost"])
        self.assertLess(abs(d["revenue_gap"]), 100)
        self.assertAlmostEqual(d["profit_over_cost"], D.STATED["ratio"], delta=.01)
        self.assertLess(abs(d["node_gap"]), .001)
        self.assertAlmostEqual(d["chart_average_nodes"], D.AVG_NODES, places=6)

    def test_page_shows_the_calculated_numbers(self):
        for s in [f"${d['cost_without_handback']:,.0f}", f"margin {d['margin_without_handback']:.0%}", f"about {d['prefill_share']:.0%} of the machines", f"by {1 - d['cost'] / d['cost_without_handback']:.0%}.",
                  f"${d['cost']:,.0f}", f"${d['revenue_r1']:,.0f}", f"${d['revenue_gap']:.0f} above", f"{d['prefill_nodes']:.1f} prefill", f"{d['decode_nodes']:.1f} decode",
                  f"{d['implied_nodes']:.1f}", f"{d['margin_r1']:.1%}", f"{d['margin_v3']:.0%}", f"${d['usd_per_m_output']:.2f}", f"${d['usd_per_m_uncached']:.2f}",
                  f"${d['breakeven_gpu_hour_r1']:.2f}", f"${d['breakeven_gpu_hour_v3']:.2f}", f"{up(min(d['requests_per_decode_gpu']))} to {up(max(d['requests_per_decode_gpu']))} users",
                  f"{min(d['kv_gb_per_decode_gpu']):.0f} to {max(d['kv_gb_per_decode_gpu']):.0f} GB", f"about {sum(d['weights_gb_per_decode_gpu'].values()):.0f} GB"]:
            self.assertIn(s, page)


if __name__ == "__main__":
    unittest.main()
