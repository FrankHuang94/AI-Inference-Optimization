"""Part 3: the toy simulations must follow the rules they claim, and the printed numbers must match the data files."""
import csv
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/calc"))
import dynamo_router
import llmd_router
import lmcache_store
import sglang_scheduler
import trt_scheduler

PAGES = ROOT / "docs/part-3-frameworks"


def rows(name):
    with (ROOT / "data/calc" / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def text(name):
    return re.sub(r"\s+", " ", (PAGES / name).read_text(encoding="utf-8"))


class Simulations(unittest.TestCase):
    def test_lmcache_deletes_in_the_order_of_the_real_class(self):
        """The first eight steps equal a run of LMCache 0.6.0's own LRUEvictionPolicy on 30 December 2026. The last two follow its lookup of all pieces."""
        f = lmcache_store.simulate()
        self.assertEqual([q["dropped"] for q in f if q["act"] == "cleans"], [["B3"], ["B2", "B1"], ["A4", "A3"], ["C3", "C2"]])
        self.assertEqual((f[-1]["memory"], f[-1]["disk"]), (["A1", "A2", "A3", "A4", "A5", "B1", "B2", "C1"], 11))

    def test_memory_is_never_overfilled(self):
        for q in sglang_scheduler.simulate(16):
            self.assertLessEqual(len(q["cells"]), sglang_scheduler.POOL)
        for q in trt_scheduler.simulate():
            self.assertLessEqual(len(q["cells"]), trt_scheduler.ROOM); self.assertLessEqual(q["used"], trt_scheduler.BUDGET)
        for q in lmcache_store.simulate():
            self.assertLessEqual(len(q["memory"]), lmcache_store.ROOM)

    def test_sglang_reads_first_and_bets(self):
        f = sglang_scheduler.simulate(16)
        self.assertEqual([q["act"] for q in f[:5]], ["reads"] * 4 + ["writes"])            # readers push the writers aside
        self.assertEqual((f[0]["bet"], f[6]["bet"], f[6]["waiting"]), (.1, .77, ["A"]))    # the bet is lost at step 7; all answers are equally long, and A has the longest prompt
        self.assertIn("finds 7 in the tree", f[11]["note"])

    def test_every_request_gets_its_answer(self):
        self.assertTrue(all(s == "done" for s in trt_scheduler.simulate()[-1]["states"].values()))

    def test_dynamo_prices(self):
        f = dynamo_router.simulate()
        self.assertEqual([[t["price"] for t in q["table"]] for q in f if q["table"]], [[12, 12, 12], [10, 12, 12], [42, 32, 32], [12, 48, 16], [16, 44, 12], [6.5, 12, 8]])
        self.assertTrue(all(q["pick"] == min(q["table"], key=lambda t: t["price"])["server"] for q in f if q["table"]))

    def test_llmd_rule(self):
        r = llmd_router.simulate(); by = {q["who"]: q for q in r}
        self.assertEqual((by["helper 12"]["pick"], by["helper 13"]["pick"], by["helper 13"]["why"]), ("A", "B", "too busy"))
        self.assertAlmostEqual(by["helper 12"]["first"], 18.1, 1); self.assertAlmostEqual(by["helper 13"]["first"], 7.5, 1)
        self.assertAlmostEqual(max(q["first"] for q in llmd_router.simulate(later=True)), 12.1, 1)


class Printed(unittest.TestCase):
    def test_sglang_counts(self):
        r = rows("sglang_vllm_pairs.csv"); t = text("deep-dives/3.02-sglang.md"); n = {}
        for lay in ("one server", "split"):
            v = [float(q[k]) for q in r if q["layout"] == lay for k in ("low_ratio", "middle_ratio", "high_ratio")]
            n[lay] = (len(v), sum(x > 1.05 for x in v), sum(.95 <= x <= 1.05 for x in v), sum(x < .95 for x in v))
        self.assertEqual(n, {"one server": (60, 20, 4, 36), "split": (33, 19, 5, 9)})
        self.assertTrue("Ahead by more than 5% in 20 of 60 readings, level in 4, behind in 36" in t and "Ahead in 19, level in 5, behind in 9" in t, "page 3.2 prints other counts")

    def test_cache_stores(self):
        r = {q["store"]: int(q["results"]) for q in rows("cache_backends.csv")}; t = text("deep-dives/3.06-cache-layer.md")
        self.assertEqual(sum(v for k, v in r.items() if k != "none"), 658)
        self.assertIn(f"built into SGLang {r['hicache']}, built into vLLM {r['vllm-simple'] + r['vllm-native']}, Mooncake {r['mooncake']}", t)

    def test_borrowing(self):
        r = {(q["borrower"], q["source"]): q["files"] for q in rows("engine_borrowing.csv")}
        for page in ("3.00-history.md", "deep-dives/3.02-sglang.md"):
            self.assertIn(r["SGLang", "vLLM"] + " files", text(page)); self.assertIn(r["vLLM", "SGLang"] + " files", text(page))

    def test_ideas(self):
        r = rows("engine_ideas_standard.csv")
        self.assertEqual((len(r), sum(bool(q["standard_date"]) for q in r), sum(q["first_of_three"] == "TensorRT-LLM" for q in r), sum(q["last_to_offer"] == "TensorRT-LLM" for q in r)), (12, 5, 7, 1))

    def test_tiny_engine(self):
        r = json.loads((ROOT / "labs/tiny-engine/results.json").read_text()); t = text("3.17-tiny-engine.md"); a, b = r["remember"]["read everything again"]["tokens_run"], r["remember"]["keep notes"]["tokens_run"]
        g, c = r["batching"]["group"]["steps"], r["batching"]["continuous"]["steps"]
        for s in (f"from {a:,} to {b}", f"{g} steps took", f"and {c} steps took", f"{round(100 * (1 - c / g))}% fewer steps", f"{r['reuse']['reuse']['tokens_run']} tokens are read or written in place of {r['reuse']['read again']['tokens_run']:,}",
                  f"{r['guess']['copy a text']['guess']['kept']} of {r['guess']['copy a text']['guess']['guessed']} guessed tokens", "8 of 8 readable, 5 of 8 exact", "1 of 8 readable, none exact", "8 of 8 exact, in 23 steps"):
            self.assertTrue(s in t, s)
        for k, w in (("group", "78 steps took {:.1f} seconds"), ("continuous", "46 steps took {:.1f}")):
            self.assertTrue(w.format(r["batching"][k]["seconds"]) in t, w)
        self.assertTrue("falls from {:.1f} to {:.1f} seconds".format(r["reuse"]["read again"]["seconds"], r["reuse"]["reuse"]["seconds"]) in t)
        p = r["pages"]; self.assertEqual([(p[k]["steps"], p[k]["most_at_once"], p[k]["evicted"], p[k]["tokens_read_twice"]) for k in ("one stretch each", "stretches with room for 48", "stretches with room for 36", "pages", "pages, long answers in little memory")], [(61, 3, 0, 0), (42, 5, 0, 0), (36, 6, 0, 0), (36, 8, 0, 0), (150, 5, 1, 80)])
        self.assertEqual(r["reuse"]["reuse, but all six at once"]["tokens_run"], r["reuse"]["read again"]["tokens_run"])
        q = r["template"]; self.assertEqual([(q[a][b]["readable"], q[a][b]["exact"], q[a][b]["steps"]) for a in ("short question", "all rules stated") for b in ("free", "with a template")], [(8, 5, 30), (8, 8, 25), (1, 0, 61), (8, 8, 23)])
        for q in (r["remember"]["same answer"], r["guess"]["copy a text"]["same answer"], r["helper"]["same answer"], r["batching"]["same answers"] == 12, r["reuse"]["same answers"] == 6):
            self.assertTrue(q)

    def test_chip_series(self):
        """Page 3.0: 18 InferenceX series, first day against last, and with three days at each end."""
        rows = list(csv.DictReader(open(ROOT / "data/calc/chip_series.csv", encoding="utf-8"))); t = " ".join((ROOT / "docs/part-3-frameworks/3.00-history.md").read_text(encoding="utf-8").split())
        a = sorted(float(r["ratio"]) for r in rows); b = sorted(float(r["ratio_median3"]) for r in rows)
        self.assertEqual((len(a), sum(x > 1 for x in a), sum(x > 1 for x in b)), (18, 16, 15))
        self.assertEqual([round(x, 2) for x in (a[0], a[1])] + [round(x, 1) for x in (a[2], (a[9] + a[10]) / 2, a[-1], b[-1])], [.35, .71, 1.1, 1.5, 3.3, 2.1])     # the middle of the sixteen that rose
        for s in ("ran 18 combinations", "Sixteen rose, by 1.1 to 3.3 times, 1.5 in the middle", "to 0.71, and vLLM on AMD's MI325X to 0.35", "best gain is 2.1 times, and three of the 18 fell"):
            self.assertTrue(s in t, s)


if __name__ == "__main__":
    unittest.main()
