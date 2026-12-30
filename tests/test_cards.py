"""Tests for the labs and browser pages of the technique cards, and for the arithmetic printed on the cards."""
import unittest

from test_foundations import ROOT, browser, load, rows

prefix, split = load("prefix-cache"), load("prefill-decode-split")


class TestPrefixCache(unittest.TestCase):
    def test_unlimited_memory_matches_the_formula(self):
        for steps in (5, 20):
            a = prefix.simulate(6, 20 * 1024, 2 * 1024, steps, 10 ** 9)["reuse"]
            self.assertAlmostEqual(a, prefix.reuse_formula(6, 20 * 1024, 2 * 1024, steps), places=12)

    def test_a_changing_first_line_stops_all_reuse(self):
        self.assertEqual(prefix.simulate(4, 20 * 1024, 2 * 1024, 10, 10 ** 9, breaks=True)["reuse"], 0)

    def test_rotation_is_worse_than_uneven_pauses(self):
        cap = int(prefix.working_set(12, 20 * 1024, 2 * 1024, 30))
        a, b = (prefix.simulate(12, 20 * 1024, 2 * 1024, 30, cap, regular=x)["reuse"] for x in (False, True))
        self.assertGreater(a, b + .2)

    def test_dropping_rule_matches_a_published_test(self):
        """PrefixBench (arXiv 2609.19657), table 3: 88.9%, 46.6%, 12.6% and 5.6% of input reused."""
        for n, reqs, seen in prefix.PREFIXBENCH:
            got = sum(prefix.random_openings(n, reqs, 79_280, seed=k) for k in range(1, 21)) / 20
            self.assertAlmostEqual(got, seen, delta=.03)

    def test_agent_session_on_the_card(self):
        import sys
        sys.path.insert(0, str(ROOT / "scripts/calc"))
        import agent_session as a
        r = a.run()
        self.assertEqual((r["sent"], r["distinct"]), (1_105_000, 65_000))
        self.assertEqual([round(r[k], 2) for k in ("none", "cache", "pause", "clock")], [2.21, .27, .37, 2.76])

    def test_browser_page_matches_the_lab(self):
        cases = [(8, 20480, 2048, 20, 2 ** 20, dict(pause=60)), (12, 0, 4096, 10, 2 ** 18, dict(pause=512, ttl=300)), (6, 8192, 1024, 12, 2 ** 17, dict(regular=True)), (4, 8192, 1024, 6, 2 ** 20, dict(breaks=True))]
        js = "[" + ",".join(f"simulate({a},{b},{c},{d},{e},{{" + ",".join(f"{k}:{str(v).lower()}" for k, v in o.items()) + "}).reuse" for a, b, c, d, e, o in cases) + "]"
        for got, (a, b, c, d, e, o) in zip(browser("prefix-cache-simulator.html", js), cases):
            self.assertAlmostEqual(got, prefix.simulate(a, b, c, d, e, **o)["reuse"], places=12)


class TestCacheFormats(unittest.TestCase):
    def test_sizes_match_published_capacity(self):
        """vLLM's study of May 2026 reports 2.0 times for 8 bits and up to 3.4 times for its 4-bit format."""
        import sys
        sys.path.insert(0, str(ROOT / "scripts/calc"))
        import kv_formats as f
        b = {r["benchmark_id"]: r for r in rows("benchmarks.csv")}
        gain = lambda x: f.token_bytes("16-bit") / f.token_bytes(x)
        self.assertEqual(f.token_bytes("16-bit"), 327_680)
        self.assertAlmostEqual(gain("FP8"), float(b["c24-bm-cap-fp8"]["gain_x"]), places=1)
        self.assertAlmostEqual(gain("TurboQuant 4-bit"), float(b["c24-bm-cap-tq4"]["gain_x"]), delta=.06)
        self.assertEqual([f.users(x) for x in f.FORMATS], [46, 93, 166, 156, 195, 249])


class TestSplit(unittest.TestCase):
    def test_model_reproduces_public_measurements(self):
        m = split.measured()
        self.assertEqual(len(m), 18)
        self.assertTrue(all(abs(q["error"]) < .06 for q in m if q["prompt"] == 8192))
        self.assertEqual([(q["prompt"], q["users"]) for q in m if abs(q["error"]) > .15], [(1024, 16)])      # one odd run, named on the page

    def test_waiting_line_formula(self):
        a, b = split.queue_check(jobs=120_000)
        self.assertAlmostEqual(a / b, 1, delta=.03)

    def test_browser_page_matches_the_lab(self):
        for a in [(16, 8000, 0, 1000, 40, 2, 400), (3, 2000, 98000, 500, 40, 2, 400), (48, 16000, 0, 250, 80, 2, 100), (8, 100000, 0, 500, 25, 2, 400)]:
            got, want = browser("prefill-decode-split-simulator.html", "fleet(%s)" % ",".join(map(str, a))), split.fleet(*a)
            self.assertAlmostEqual(got["mixed"], want["mixed"], places=6)
            self.assertAlmostEqual(got["split"]["tokens"], want["split"]["tokens"], places=6)
            self.assertEqual(got["split"]["readers"], want["split"]["readers"])


if __name__ == "__main__":
    unittest.main()
