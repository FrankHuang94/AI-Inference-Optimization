"""The sums printed on technique cards 2.9 to 2.16 and on page 2.17 come out of the scripts and data that they name."""
import csv, re, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/calc"))
import expert_pruning as cut, expert_reading as moe, media_steps as media, parallel_scaling as par, routing as route, time_slices as slices

CARDS = ROOT / "docs/part-2-techniques/cards"
rows = lambda f: list(csv.DictReader((ROOT / "data" / f).read_text(encoding="utf-8").splitlines()))
B = {r["benchmark_id"]: r for r in rows("benchmarks.csv")}
v = lambda i, f="throughput": float(B[i][f])
page = lambda n: next(CARDS.glob(n + "-*.md")).read_text(encoding="utf-8")


class TestPrintedSums(unittest.TestCase):
    def has(self, text, *printed):
        for p in printed:
            self.assertTrue(p in text, f"not on the page: {p}")

    def test_expert_serving(self):
        m = moe.measured(); t = page("2.09")
        self.assertEqual((round(moe.ONE_EXPERT_MB, 1), round(moe.ONE_SLOT_MS, 3)), (18.8, .094))
        self.assertEqual((round(m[4][0] * moe.ONE_SLOT_MS, 2), round(m[32][0] * moe.ONE_SLOT_MS, 2)), (9.12, 1.22))
        self.assertAlmostEqual((m[4][0] - m[32][0]) * moe.ONE_SLOT_MS, 7.90, places=1); self.assertAlmostEqual(m[4][1] - m[32][1], 7.48, places=2)
        steps = [m[b][3] / m[a][3] - 1 for a, b in ((4, 8), (8, 16), (16, 32))]
        self.assertEqual([round(x * 100) for x in steps], [22, 13, 3]); self.has(t, "18.8 MB", "**7.90 ms**", "**7.48 ms**", "+22%, then +13%, then +3%")

    def test_parallelism(self):
        a, b = par.fit("b200"); self.assertEqual((round(a, 1), round(b, 1), round(1000 / b)), (11.7, 5.0, 201))
        for chip in ("b200", "h200"):
            for n, s in par.speeds(chip).items():
                self.assertAlmostEqual(par.predict(chip, n) / (1000 / s), 1, delta=.04)
        self.assertAlmostEqual(par.fit("h200")[0] / a, 1.66, places=2); mb, ms = par.all_reduce_ms(8192, 8); self.assertEqual((round(mb), round(ms)), (134, 42))
        self.has(page("2.10"), "201 tokens a second", "1.66 times larger", "134 MB", "about 42 ms")

    def test_routing(self):
        self.assertAlmostEqual(route.SHARE, .941, places=3); self.assertAlmostEqual(route.SHARE / 8, .118, places=3)
        self.assertAlmostEqual(route.hits(sticky=True), .925, delta=.01); self.assertAlmostEqual(route.hits(), v("c211-bm-gol-hit-blind") / 100, delta=.01)
        self.assertEqual((round(route.step_seconds(True), 2), round(route.step_seconds(False), 2)), (.32, 3.59)); self.has(page("2.11"), "**11.8%**", "**92.5%**", "3.59 seconds")

    def test_pruning(self):
        for s, want in ((25, (1.30, 1.22)), (50, (1.86, 1.47))):
            self.assertEqual(tuple(round(x, 2) for x in cut.cut(s)), want)
        both = v("c213-bm-nem3nano-both") / v("c213-bm-nem3nano-base"); self.assertEqual(round(both, 2), 2.64)
        self.assertAlmostEqual(v("c213-bm-nem3nano-prune", "gain_x") * v("c213-bm-nem3nano-fp8", "gain_x"), 4.40, places=2)

    def test_media(self):
        self.assertAlmostEqual(media.wait(50), v("c214-bm-h3-h200-base"), places=2); self.assertAlmostEqual(media.wait(24, media.CACHE_STEP) / v("c214-bm-h3-h200-cache"), 1, delta=.02)
        self.assertAlmostEqual(media.v("h3-h200-base") / media.v("h3-h200-fast-vsa"), 7.4, places=1); self.has(page("2.14"), "1.435 seconds", "**35.8**", "7.4 times")

    def test_ai_written(self):
        parts = [v("c216-bm-bt-" + k) for k in ("scales", "fuse", "norm", "bias", "cache", "kernels")]
        a, b = v("c216-bm-bt-before"), v("c216-bm-bt-after"); self.assertAlmostEqual(sum(parts), 42.3, places=6); self.assertAlmostEqual((a - b) / a * 100, 42.3, places=1); self.assertAlmostEqual(sum(parts[:5]), 34.7, places=6)
        self.assertAlmostEqual(.05 * (1 - 1 / 1.84) * 100, 2.3, places=1); self.assertAlmostEqual(2 * 4096 ** 3 / 990e12 * 1000, .14, places=2)

    def test_stacking_page(self):
        t = (CARDS.parent / "2.17-how-techniques-combine.md").read_text(encoding="utf-8"); c = {q[0]: q for q in slices.CASES}
        r0, w = slices.slices(*c["Coding agent, no cache"][1:]); r9, r97 = (slices.slices(*c[f"Coding agent, {n}% cached"][1:])[0] for n in (90, 97))
        self.assertEqual([round(x) for x in (r0, w, r0 + w, r9, r9 + w, r97, r97 + w, r97 + w / 2)], [4528, 70, 4598, 453, 523, 136, 206, 171]); self.has(t, "4,528 milliseconds", "8.8 times less", "22 times less", "That is 17% less")
        self.assertEqual([round((r0 + w) / x, 1) for x in (r9 + w, r97 + w)], [8.8, 22.4]); self.assertEqual([round(100 * q[0] / sum(q)) for q in (slices.slices(*x[1:]) for x in slices.CASES)], [50, 37, 75, 98, 87, 66])


class TestCorrectionsAfterReview(unittest.TestCase):
    """Numbers that the review of 30 December 2026 changed. They must not drift back."""

    def test_routing_middle_of_ten_loads(self):
        r = sorted([1.29, .91, 1.92, 1.58, 1.29, 2.08, 1.38, 1.13, 1.37, 1.27]); self.assertAlmostEqual((r[4] + r[5]) / 2, v("c211-bm-llmd-code-mid", "gain_x"), places=2)

    def test_strict_mode_is_a_speed_not_a_time(self):
        self.assertAlmostEqual((1 / 1.30 + 1 / 1.42) / 2, v("c215-bm-15x", "gain_x"), places=2)

    def test_teacher_count_matches_the_page(self):
        t = next(CARDS.glob("2.13*.md")).read_text(encoding="utf-8"); q = rows("model_teachers.csv"); yes = [r for r in q if r["teacher"] == "yes"]
        self.assertEqual((len(q), len(yes), sum(r["pruned"] == "yes" for r in q)), (20, 8, 0)); self.assertEqual(sum("merge skills" in r["purpose"] for r in yes), 6); self.assertIn("In at least six of the 8", t)


class TestTechniquePairs(unittest.TestCase):
    P = rows("technique_pairs.csv")

    def test_verdicts_follow_from_the_numbers(self):
        full = [p for p in self.P if p["gain_a"] and p["gain_b"] and p["gain_both"]]
        self.assertEqual(len(full), 9)
        for p in full:
            a, b, both = float(p["gain_a"]), float(p["gain_b"]), float(p["gain_both"])
            want = ("helps", "adds") if both > a * b * 1.02 else ("cancels",) if both <= max(a, b) else ("overlaps",)
            self.assertIn(p["verdict"], want + ("depends",), p["pair_id"])          # "depends": other loads of the same source say something else

    def test_page_prints_each_row_and_the_counts(self):
        t = (CARDS.parent / "2.17-how-techniques-combine.md").read_text(encoding="utf-8")
        self.assertEqual(len({tuple(sorted((p["technique_a"], p["technique_b"]))) for p in self.P}), len(self.P)); self.assertTrue(f"evidence for {len(self.P)}" in t)
        n = {g: sum(p["evidence"] == g for p in self.P) for g in "ABCD"}; self.assertTrue(f"{n['A']} rest on grade A evidence, {n['B']} on B, {n['C']} on C and {n['D']} on D" in t, n)
        for p in self.P:
            if p["gain_a"] and p["gain_b"] and p["gain_both"]:
                self.assertTrue(re.search(re.escape(p["gain_a"]) + r"× \| " + re.escape(p["gain_b"]) + r"× \| [\d.]+× \| \*\*" + re.escape(p["gain_both"]) + "×", t), p["pair_id"])


class TestTimelinePage(unittest.TestCase):
    def test_event_count_on_the_history_page(self):
        n = (ROOT / "docs/interactive/breakthrough-timeline.html").read_text(encoding="utf-8").count('{"id":"'); self.assertTrue(f"{n:,} dated events" in (CARDS.parent / "2.00-history.md").read_text(encoding="utf-8"), n)


if __name__ == "__main__":
    unittest.main()
