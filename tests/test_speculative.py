"""Tests for the speculative-decoding lab and the browser simulator. Run: python -m unittest discover tests"""
import importlib.util
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("lab", ROOT / "labs/speculative-decoding/lab.py")
lab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lab)


class TestSpeculative(unittest.TestCase):
    def test_paper_table_1(self):
        """Leviathan et al. 2023, Table 1 (c = 0): published speeds for given acceptance and draft length."""
        for a, k, speed in [(.6, 2, 1.96), (.7, 3, 2.53), (.8, 2, 2.44), (.8, 5, 3.69), (.9, 2, 2.71), (.9, 10, 6.86)]:
            self.assertAlmostEqual(lab.speedup(a, k, 0), speed, delta=.006)

    def test_output_distribution_is_exact(self):
        """The first token after a fixed context must follow the target's probabilities, whatever the draft."""
        rng = np.random.default_rng(1)
        P, Q = lab.make_models(8, .2, rng)
        toks, _ = lab.speculative_generate(P, Q, 120_000, 4, rng)
        freq = np.bincount(toks, minlength=8) / len(toks)
        self.assertLess(np.abs(freq - lab.stationary(P)).max(), .01)
        self.assertLess(lab.transition_gap(toks, P), .015)

    def test_never_helps_when_fully_compute_bound(self):
        for a in (.3, .6, .9):
            self.assertEqual(lab.best_k(a, .02, 1.0)[0], 0)

    @unittest.skipUnless(shutil.which("node"), "node not installed")
    def test_browser_simulator_matches_lab(self):
        html = (ROOT / "docs/interactive/speculative-decoding-simulator.html").read_text()
        js = re.search(r"<script>(.*)</script>", html, re.S).group(1)
        cases = [(a, k, c, l) for a in (.3, .7, .95) for k in (0, 1, 5, 16) for c in (0, .02, .3) for l in (0, .25, 1)]
        run = js + f"\nconsole.log(JSON.stringify({json.dumps(cases)}.map(([a,k,c,l])=>[speedup(a,k,c,l),bestK(a,c,l)])))"
        got = json.loads(subprocess.run(["node", "-e", run], capture_output=True, text=True, check=True).stdout)
        for (a, k, c, l), (s, b) in zip(cases, got):
            self.assertAlmostEqual(lab.speedup(a, k, c, l), s, places=9)
            self.assertEqual(lab.best_k(a, c, l)[0], b)

    def test_card_shows_the_calculated_costs(self):
        import sys
        sys.path.insert(0, str(ROOT / "scripts/calc"))
        import speculation_cost
        d = speculation_cost.run()
        page = (ROOT / "docs/part-2-techniques/cards/2.07-speculative-decoding.md").read_text()
        for t in ("slow", "fast"):
            self.assertIn(f"${d[t]['usd_per_mtok_off']:.2f} → ${d[t]['usd_per_mtok_on']:.2f}", page)
            self.assertIn(f"{d[t]['tokens_per_chip_off']:,.0f} → {d[t]['tokens_per_chip_on']:,.0f}", page)
        self.assertIn(f"costs {d['fast_premium_off']:.1f} times a slow one; with it, {d['fast_premium_on']:.1f} times", page)
        e = lab.expected_tokens(.75, 7)
        for v in (e, e / 1.105):
            self.assertIn(f"**{v:.1f}", page)
        self.assertIn(f"**{e / (1.105 + 7 * .5):.2f} times**", page)


if __name__ == "__main__":
    unittest.main()
