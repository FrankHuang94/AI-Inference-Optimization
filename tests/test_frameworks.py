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
        """The dropped pieces and the final state come from a run of LMCache 0.6.0's own LRUEvictionPolicy on 30 December 2026."""
        f = lmcache_store.simulate()
        self.assertEqual([q["dropped"] for q in f if q["act"] == "cleans"], [["B3"], ["B2", "B1"], ["A4", "A3"], ["A5", "C3"]])
        self.assertEqual((f[-1]["memory"], f[-1]["disk"]), (["A1", "A2", "A3", "A4", "B1", "B2", "C1", "C2"], 11))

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
        self.assertEqual((f[0]["bet"], f[6]["bet"], f[6]["waiting"]), (.1, .77, ["A"]))    # the bet is lost at step 7, and A has the shortest answer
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
        self.assertEqual(n, {"one server": (60, 20, 4, 36), "split": (33, 18, 6, 9)})
        self.assertIn("Ahead in 20 of 60 readings, level in 4, behind in 36", t); self.assertIn("Ahead in 18, level in 6, behind in 9", t)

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
                  f"{r['guess']['copy a text']['guess']['kept']} of {r['guess']['copy a text']['guess']['guessed']} guessed tokens", "8 of 8 readable, 5 of 8 exact", "1 of 8 readable, none exact", "8 of 8 exact, in 23 steps and not 61"):
            self.assertIn(s, t)
        q = r["template"]; self.assertEqual([(q[a][b]["readable"], q[a][b]["exact"], q[a][b]["steps"]) for a in ("short question", "all rules stated") for b in ("free", "with a template")], [(8, 5, 30), (8, 8, 25), (1, 0, 61), (8, 8, 23)])
        for q in (r["remember"]["same answer"], r["guess"]["copy a text"]["same answer"], r["helper"]["same answer"], r["batching"]["same answers"] == 12, r["reuse"]["same answers"] == 6):
            self.assertTrue(q)


if __name__ == "__main__":
    unittest.main()
