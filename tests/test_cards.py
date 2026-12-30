"""Tests for the labs and browser pages of the technique cards, and for the arithmetic printed on the cards."""
import json
import unittest

from test_foundations import ROOT, browser, load, rows

prefix, split, stacking = load("prefix-cache"), load("prefill-decode-split"), load("technique-stacking")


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


class TestPrintedSums(unittest.TestCase):
    """The worked examples of cards 2.5 and 2.6, from data/ where the inputs are there."""
    kv = {r["model_id"]: float(r["kv_bytes_per_token"]) for r in rows("models.csv")}
    b = {r["benchmark_id"]: r for r in rows("benchmarks.csv")}

    def test_offloading_win_and_loss(self):
        notes = self.kv["llama-3.1-8b"] * 100_000
        self.assertAlmostEqual(notes / 1e9, 13.1, places=1)
        self.assertAlmostEqual(notes / 50e9, .26, places=2)
        self.assertEqual(round(6.85 / (notes / 50e9)), 26)
        self.assertAlmostEqual(self.kv["llama-3.1-8b"] * 14_600 / 1e9, 1.9, places=1)
        self.assertAlmostEqual(147_456 * 7_000 / 1e9, 1.03, places=2)
        self.assertAlmostEqual(147_456 * 7_000 / 2.3e9 + .04, .49, places=2)

    def test_what_a_disk_holds(self):
        for model, millions in (("deepseek-v4.1-flash", 16_180), ("deepseek-v3", 205), ("llama-3.1-70b", 44)):
            self.assertAlmostEqual(14.4e12 / self.kv[model] / 1e6 / millions, 1, delta=.01)
        self.assertEqual(round(self.kv["llama-3.1-70b"] / self.kv["deepseek-v4.1-flash"]), 368)

    def test_offloading_gains_come_from_their_rows(self):
        for n in ("32", "64", "128"):
            on, off = (float(self.b[f"c25-bm-glm54-{k}-{n}"]["throughput"]) for k in ("offload", "chiponly"))
            self.assertAlmostEqual(on / off, float(self.b[f"c25-bm-glm54-offload-{n}"]["gain_x"]), places=2)

    def test_file_sizes_and_reading_time(self):
        shrinks, stays = 68.45, 2.10                             # billion weights of Llama 3.3 70B
        fp8, nvfp4 = shrinks + stays * 2, shrinks / 2 + shrinks / 16 + stays * 2
        self.assertEqual([round(v, 1) for v in ((shrinks + stays) * 2, fp8, nvfp4)], [141.1, 72.7, 42.7])
        saved = (fp8 - nvfp4) / 8000 * 1000
        self.assertAlmostEqual(saved, 3.75, places=1)
        self.assertEqual(round(3.27 / saved, 2), .87)
        self.assertEqual((round(1 - nvfp4 / fp8, 2), round(3.27 / 16.3, 2)), (.41, .2))

    def test_attention_example(self):
        before, after = 95 * 2 * 8 * 128 * 2, 60 * 576 * 2
        self.assertEqual((before, after, after * 6 / 16), (389_120, 69_120, 25_920))
        self.assertEqual((round(1 - after / before, 2), round(1 - after * 6 / 16 / before, 3)), (.82, .933))


class TestSplit(unittest.TestCase):
    def test_model_reproduces_public_measurements(self):
        m = split.measured()
        self.assertEqual(len(m), 18)
        self.assertTrue(all(abs(q["error"]) < .06 for q in m if q["prompt"] == 8192))
        self.assertEqual([(q["prompt"], q["users"]) for q in m if abs(q["error"]) > .15], [(1024, 16)])      # one odd run, named on the page

    def test_start_is_a_delay_and_not_work(self):
        s = split.start_check()
        self.assertLess(s["error_as_delay"], .6 * s["error_as_work"])
        # A prompt with 8 times fewer tokens takes about 7 times less reader time. With 82.5 ms of fixed work it would be under 3 times.
        self.assertGreater(s["long_ms"] / s["short_ms"], 6)

    def test_shape_agrees_with_public_split_runs(self):
        """Not fitted: the same model on other chips. Gain at middle speeds, loss at high ones, for a small fleet."""
        public = {q["speed"]: q["gain"] for q in split.public_split()}
        ours = {s: split.fleet(3, 7373, 0, 922, s)["gain"] for s in public}
        self.assertTrue(public[31] > 1.2 and public[49] > 1.2 and ours[31] > 1.1 and ours[49] > 1.1)
        self.assertTrue(public[85] < .85 and public[97] < .85 and ours[85] < 1 and ours[97] < 1)

    def test_numbers_printed_on_the_card(self):
        big = [split.fleet(48, 7373, 0, 922, s)["gain"] for s in range(25, 121, 5)]
        small = {s: split.fleet(3, 7373, 0, 922, s)["gain"] for s in range(25, 121, 5)}
        self.assertEqual((round(min(big), 2), round(max(big), 2)), (1.16, 1.25))
        self.assertEqual((max(small, key=small.get), round(max(small.values()), 2), round(small[120], 2)), (35, 1.19, .83))
        for reader, writer, printed in ((88, 276, 66.7), (724, 179, 143.5)):
            self.assertAlmostEqual(reader * writer / (reader + writer), printed, places=1)

    def test_waiting_line_formula(self):
        a, b = split.queue_check(jobs=120_000)
        self.assertAlmostEqual(a / b, 1, delta=.03)

    def test_browser_page_matches_the_lab(self):
        for a in [(16, 8000, 0, 1000, 40, 2, 400), (3, 2000, 98000, 500, 40, 2, 400), (48, 16000, 0, 250, 80, 2, 100), (8, 100000, 0, 500, 25, 2, 400)]:
            got, want = browser("prefill-decode-split-simulator.html", "fleet(%s)" % ",".join(map(str, a))), split.fleet(*a)
            self.assertAlmostEqual(got["mixed"], want["mixed"], places=6)
            self.assertAlmostEqual(got["split"]["tokens"], want["split"]["tokens"], places=6)
            self.assertEqual(got["split"]["readers"], want["split"]["readers"])


class TestStacking(unittest.TestCase):
    def test_multiplying_usually_overstates(self):
        miss = [q["miss"] for _, tag, sizes in stacking.GRIDS for z in sizes for q in stacking.grid(tag, z)]
        self.assertEqual((len(miss), sum(x > 0 for x in miss)), (45, 38))
        self.assertEqual((round(sorted(miss)[22], 2), round(min(miss), 2), round(max(miss), 2)), (.14, -.24, .51))
        low = [q["miss"] < 0 for z in ("8k", "1k") for q in stacking.grid("m3", z, "plain-split")]
        self.assertEqual((sum(low), len(low)), (9, 10))

    def test_constants_come_from_the_fit(self):
        m, rms = stacking.fit()
        for k, v in stacking.MACHINE.items():
            self.assertAlmostEqual(m[k] / v, 1, delta=.02)
        self.assertLess(rms, .03)

    def test_the_formula_is_no_better_than_multiplying_at_equal_speed(self):
        q = stacking.predict_pair("m3", (4, 4), stacking.MACHINE)
        self.assertEqual((round(q["median"], 2), round(q["largest"], 2), round(q["model"], 2), round(q["product"], 2)), (.02, .15, .21, .18))
        for tag, want in (("glm5b300", (.07, .11, .10, .11)), ("glm5", (.14, .55, .25, .17))):
            q = stacking.predict_pair(tag, (8, 4), stacking.fit(tag, (8, 4))[0])
            self.assertEqual(tuple(round(q[k], 2) for k in ("median", "largest", "model", "product")), want)

    def test_browser_page_matches_the_lab(self):
        for speed, prompt, answer, o in ((60, 7373, 922, dict(q=1, s=1)), (40, 16000, 500, dict(q=1, s=1, h=.8)), (60, 16000, 250, dict(q=1, s=1, n=16)), (120, 7400, 920, dict(s=1, n=2))):
            got = browser("technique-stacking-calculator.html", f"stack({speed},{prompt},{answer},{json.dumps(o)})")
            want = stacking.stack(speed, prompt, answer, o.get("h", 0), bool(o.get("q")), bool(o.get("s")), o.get("n", 0))
            for k in ("product", "together", "base"):
                self.assertAlmostEqual(got[k], want[k], places=6)


if __name__ == "__main__":
    unittest.main()
