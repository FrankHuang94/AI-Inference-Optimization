"""Tests for the roofline, KV cache and batching labs, and for the browser pages that share their formulas."""
import csv
import importlib.util
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_") + "_lab", ROOT / f"labs/{name}/lab.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def rows(name):
    with (ROOT / "data" / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def browser(page, expression):
    """Run a page's own formulas in Node, without its drawing code, and return the result."""
    js = re.search(r"<script>(.*)</script>", (ROOT / f"docs/interactive/{page}").read_text(encoding="utf-8"), re.S).group(1).split("if(typeof module")[0]
    return json.loads(subprocess.run(["node", "-e", js + f"\nconsole.log(JSON.stringify({expression}))"], capture_output=True, text=True, check=True).stdout)


roof, kv, batch = load("roofline"), load("kv-cache"), load("batching")


class TestLabs(unittest.TestCase):
    def test_kv_sizes_match_published_table(self):
        """arXiv 2505.09343, table 1: 70.272, 327.680 and 516.096 KB per token."""
        self.assertEqual(kv.kv_bytes_latent(61, 512, 64), 70_272)
        self.assertEqual(kv.kv_bytes_grouped(80, 8, 128), 327_680)
        self.assertEqual(kv.kv_bytes_grouped(126, 8, 128), 516_096)

    def test_model_table_follows_the_formulas(self):
        m = {r["model_id"]: r for r in rows("models.csv")}
        for r in m.values():
            if r["simple_formula"] == "yes":
                self.assertEqual(kv.kv_bytes_grouped(int(r["layers"]), int(r["kv_heads"]), int(r["head_dim"])), float(r["kv_bytes_per_token"]), r["name"])
            if r["kv_bytes_published"]:
                self.assertEqual(float(r["kv_bytes_published"]), float(r["kv_bytes_per_token"]), r["name"])
        self.assertEqual(2.5 * (512 / 2 + 32 + 128 / 2 + 4), float(m["deepseek-v4.1-flash"]["kv_bytes_per_token"]))

    def test_cache_does_not_change_the_output(self):
        t = kv.Tiny()
        a, without, _ = t.generate(list(range(12)), 30, False)
        b, with_cache, _ = t.generate(list(range(12)), 30, True)
        self.assertEqual(a, b)
        self.assertEqual(without, sum(12 + i for i in range(30)))
        self.assertEqual(with_cache, 12 + 29)

    def test_static_batching_matches_formula(self):
        for b in (2, 8, 32):
            rnd = batch.Random(5)
            L = [batch.draw_length("varied", 100, rnd) for _ in range(6400)]
            got = batch.simulate("static", b, L, [0.] * len(L), 1, 0)["useful"]
            self.assertAlmostEqual(got / batch.useful_static(100, b), 1, delta=.03)

    def test_batching_loses_and_invents_no_tokens(self):
        for policy in ("static", "continuous"):
            L = [4, 9, 2, 6, 3, 5, 7, 2]
            r = batch.simulate(policy, 4, L, [0.] * 8, 1, .1)
            self.assertEqual(r["tokens"], sum(L))
            self.assertLessEqual(r["useful"], 1)

    def test_roofline_against_a_measured_ceiling(self):
        """arXiv 2605.30571: Qwen 2.5 7B in 16-bit (15.23 GB) on an L4 (300 GB/s) ran at 16.0 tokens/s, below the 19.7 ceiling."""
        m = dict(params=15.23e9 / 2, active_params=15.23e9 / 2, attn_width=1, kv_bytes=1, bytes_per_weight=2)
        ceiling = roof.decode_speed(m, dict(flops=1e15, bandwidth=300e9), 1, 1)["per_user"]
        self.assertAlmostEqual(ceiling, 19.7, delta=.05)
        self.assertLess(16.0, ceiling)

    def test_h100_balance(self):
        self.assertAlmostEqual(roof.H100_FP16["flops"] / roof.H100_FP16["bandwidth"], 295, delta=1)
        self.assertAlmostEqual(roof.crossover_users(roof.LLAMA_8B, roof.H100_FP16), 295, delta=1)


@unittest.skipUnless(shutil.which("node"), "node not installed")
class TestBrowserPages(unittest.TestCase):
    def test_roofline_page(self):
        m, c = roof.LLAMA_8B, roof.H100_FP16
        cases = [(u, n) for u in (1, 7, 100, 600) for n in (128, 5000, 100_000)]
        jm, jc = dict(params=8.03, active=8.03, width=m["attn_width"], kv=m["kv_bytes"]), dict(fp16=989, bw=3.35, memory=80)
        got = browser("roofline-explorer.html", f"{json.dumps(cases)}.map(([u,n])=>[decode({json.dumps(jm)},{json.dumps(jc)},2,u,n),prefill({json.dumps(jm)},{json.dumps(jc)},2,n).ms,fits({json.dumps(jm)},{json.dumps(jc)},2,n)])")
        for (u, n), (d, ms, f) in zip(cases, got):
            want = roof.decode_speed(m, c, u, n)
            self.assertAlmostEqual(d["each"] / want["per_user"], 1, places=9)
            self.assertAlmostEqual(d["total"] / want["total"], 1, places=9)
            self.assertAlmostEqual(ms / 1e3 / roof.prefill_time(m, c, n), 1, places=9)
            self.assertEqual(f, roof.max_users(m, c, n))

    def test_kv_page(self):
        cases = [(1440, 689, 70272, 8192, .1, 0), (80, 16.1, 131072, 100_000, .1, 0), (80, 100, 1, 1, .1, 0), (4608, 1561.3, 16992, 2048, .1, 449372160)]
        got = browser("kv-cache-calculator.html", f"{json.dumps(cases)}.map(a=>[usersThatFit(...a),cacheGB(a[2],a[3],3,a[5])])")
        for a, (f, g) in zip(cases, got):
            self.assertEqual(f, kv.users_that_fit(*a))
            self.assertAlmostEqual(g, kv.cache_gb(a[2], a[3], 3, a[5]), places=9)

    def test_lifecycle_page_matches_the_measured_machine(self):
        """At the benchmark's own lengths, the page must give back the measured waits and the site's own cost."""
        r = sorted((q for q in rows("curves.csv") if q["curve_id"] == "f-cv-m25-h200"), key=lambda q: int(q["concurrency"]))
        got = browser("request-lifecycle-explorer.html", "CURVE.map(q=>life({input:7373,hit:0,think:0,answer:922,rtt:0},q))")
        for q, g in zip(r, got):
            self.assertAlmostEqual(g["first"] / float(q["ttft_median_s"]), 1, delta=.03)
            self.assertAlmostEqual(g["cents"] / (float(q["cost_usd_per_mtok_total"]) * (7373 + 922) / 1e4), 1, delta=.06, msg=q["concurrency"])

    def test_new_text_is_not_free_in_a_crowd(self):
        """100,000 new tokens keep the machine's arithmetic busy for about 1.9 seconds, however many others are served."""
        a, b = browser("request-lifecycle-explorer.html", "[0.96,0].map(hit=>life({input:100000,hit,think:0,answer:250,rtt:70},CURVE.find(q=>q.n===16)).cents)")
        self.assertGreater(b, 100_000 * 19e-6 * 4 * 1.22 / 3600 * 100 * .9)
        self.assertGreater(b / a, 5)

    def test_batching_page(self):
        rnd = batch.Random(5)
        L = [batch.draw_length("varied", 40, rnd) for _ in range(300)]
        A = [i * 1.7 for i in range(300)]
        self.assertEqual(browser("batching-simulator.html", "(()=>{const r=random(5);return[...Array(300)].map(()=>drawLength('varied',40,r))})()"), L)
        for policy in ("static", "continuous"):
            js = browser("batching-simulator.html", f"simulate('{policy}',8,{L},{A},1,.05)")
            py = batch.simulate(policy, 8, L, A, 1, .05)
            for a, b in (("tokens", "tokens"), ("time", "time"), ("steps", "steps"), ("useful", "useful"), ("first", "first_token"), ("finish", "finish")):
                self.assertAlmostEqual(js[a], py[b], places=6, msg=f"{policy} {a}")


if __name__ == "__main__":
    unittest.main()
