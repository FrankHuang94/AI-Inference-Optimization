"""The sums printed in the case studies 2.19.1 and 2.19.3 to 2.19.10 come out of the scripts and data that they name."""
import csv, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/calc"))
import agent_traffic as agents, cache_prices as prices, character_ai as chat, engine_move as move, mooncake_trace as moon, quality_bugs as bugs, rack_ladder as rack, same_model as same, speculative_edits as edits
import json

CASES = ROOT / "docs/part-2-techniques/case-studies"
page = lambda n: next(CASES.glob(n + "-*.md")).read_text(encoding="utf-8")


class TestCaseStudies(unittest.TestCase):
    def has(self, n, *printed):
        t = page(n)
        for p in printed:
            self.assertTrue(p in t, f"case {n}: not on the page: {p}")

    def test_character(self):
        self.assertEqual([tuple(round(x) for x in chat.smaller(t)) for t in (1024, 5600, 32768)], [(16, 24), (50, 75), (83, 125)])
        self.assertAlmostEqual(chat.windows(1024), 1); self.assertLess(chat.windows(10 ** 9), 6)
        self.assertAlmostEqual(20000 / (6.3e6 / 60), .19, places=2); self.assertAlmostEqual(20000 / (5e12 / 31.536e6), .126, places=3); self.has("01", "50 to 75 times", "That gives 19%", "gives 13%")

    def test_mooncake(self):
        d = json.loads(moon.OUT.read_text()); self.assertEqual((d["chat"]["requests"], d["tools"]["requests"]), (12031, 23608))
        self.assertEqual((round(100 * d["chat"]["reuse"]["no limit"]), round(100 * d["tools"]["reuse"]["no limit"])), (37, 57)); self.assertAlmostEqual(1e12 / moon.NOTE_BYTES / 1e6, 3.05, places=2)
        gains = [round(100 * (m / v - 1)) for m, v, _ in moon.SIMULATED.values()]; self.assertEqual(gains, [525, 200, 50, 17]); self.has("03", "525%", "200%, 50% and 17%", "12,031", "23,608")

    def test_reuse_counts_only_the_opening(self):
        r = [dict(hash_ids=[1, 2, 3], input_length=1536), dict(hash_ids=[1, 2, 4], input_length=1536), dict(hash_ids=[9, 2, 3], input_length=1536)]
        self.assertAlmostEqual(moon.reuse(r), 1024 / 4608); self.assertEqual(moon.reuse(r, 512), 0)

    def test_edits(self):
        self.assertEqual((round(edits.ON / edits.OFF, 1), round(edits.ON / edits.CHARS)), (12.9, 987)); self.assertEqual(round(edits.FILE * edits.CHARS / edits.OFF), 52)
        self.assertGreater(1 - edits.OFF / edits.ON, .92); self.assertAlmostEqual(edits.rewrite(1), 1, places=1); self.assertGreater(edits.rewrite(0), edits.rewrite(.02)); self.has("04", "**52 seconds**", "at least 92%")

    def test_prices(self):
        e = lambda n, h: round(prices.effective(*prices.MENU[n], h), 2)
        self.assertEqual((e("GLM-5.4 at Z.ai", .95), e("GPT-6.2 Sol, Claude Sonnet 5.6", .95), e("GPT-6.2 Sol, Claude Sonnet 5.6", 0)), (.32, .22, 2.5))
        self.assertEqual([round(100 * prices.share(i)) for _, i, _ in prices.OPENAI], [50, 25, 10, 10, 5]); self.assertEqual([round(prices.reads(w, r), 2) for _, w, r in prices.PLANS], [.26, 1.05, 1.11, 1.58])
        self.assertEqual(round(3_418_811 * 4.5 / 1e6, 2), 15.38); self.has("05", "$15.38", "costs $0.32, GPT-6.2 Sol $0.22")

    def test_break_even_is_where_both_bills_meet(self):
        for _, w, r in prices.PLANS:
            n = prices.reads(w, r); self.assertAlmostEqual(w + n * r, 1 + n)

    def test_agents(self):
        a = agents; self.assertEqual((round(a.I / a.O), round(100 * a.P / a.I, 1)), (291, 95.6)); self.assertEqual(round(a.NONE / a.policy("observed"), 1), 8.5)
        self.assertEqual(round(100 * (1 - a.policy("1 hour") / a.policy("5 minutes"))), 22); self.assertEqual(round(100 * (a.LONG["I"] - a.LONG["P"]) / (a.I - a.P)), 56)
        self.assertEqual([round(x / sum(a.bill(a.J["policy"]["observed"])), 2) for x in a.bill(a.J["policy"]["observed"])], [.46, .40, .14]); self.has("06", "291 tokens", "**8.5 times less**", "another 22%", "56% of the new reading", "**$1,436**")

    def test_rack(self):
        self.assertEqual(round(rack.rack_step(45), 1), 7.8); self.assertLess(rack.rack_step(90), 1); self.assertEqual([round(b / a, 2) for _, a, b in rack.CREDIT], [7.84, 3.95, 1.77, 1.13])
        w = [p[1] for p in rack.PATH]; self.assertEqual([round(b / a, 2) for a, b in zip(w, w[1:])], [5.20, 2.18, 1.25, 1.20, 1.47]); self.has("07", "7.8 times", "gives 5.2 × 2.18 = 11 times", "it is 1.1", "25 times")

    def test_migration(self):
        self.assertEqual((move.AFTER / move.BEFORE, round(move.FP8 * move.FEEDING, 2)), (1.6, 1.56)); self.assertEqual(round(move.REQUESTS_WEEK / move.WEEK / 1000), 165); self.has("08", "about 6%", "0.3%", "100 billion requests a week")

    def test_bugs(self):
        self.assertAlmostEqual(bugs.touched(.16, 1), .16); self.assertEqual(round(bugs.change(*bugs.MAY)[0], 1), -14.2); self.assertEqual(round(bugs.change(*bugs.SPRING)[0], 1), .2)
        self.assertGreater(bugs.answers_needed(.008, 50), 70_000); self.assertLess(bugs.answers_needed(.16, 50), 200); self.has("09", "16% of requests", "About 30% of the users")

    def test_sellers(self):
        self.assertAlmostEqual(same.same_questions(.01), 11_695, delta=1); self.assertAlmostEqual(same.same_questions(.05), 468, delta=1); self.assertLess(same.same_questions(.02), same.other_questions(.02))
        x = [float(r["score"]) for r in same.group("gpt-oss-120b medium")]; self.assertEqual(len(x), 18); self.assertLess(max(x) - min(x), 4); self.has("10", "**12,000 answers from each seller**")


class TestPageSet(unittest.TestCase):
    def test_all_pages_of_the_two_shelves_exist(self):
        self.assertEqual(len(list(CASES.glob("*.md"))), 10); self.assertEqual(len(list((CASES.parent / "breakthroughs").glob("*.md"))), 12)

    def test_anthropic_is_disclosed_where_it_takes_part(self):
        for p in list(CASES.glob("*.md")) + list((CASES.parent / "breakthroughs").glob("*.md")):
            t = p.read_text(encoding="utf-8")
            if t.count("Anthropic") + t.count("Claude") > 3:
                self.assertIn("author of this page", t.replace("\n", " "), p.name)


if __name__ == "__main__":
    unittest.main()
