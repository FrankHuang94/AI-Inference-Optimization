"""Session 7: the software-layer chapters, the comparison guide and the case studies print what the data says."""
import csv
import json
import re
import statistics as st
import sys
import unittest
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/calc"))
import agent_request
import cold_start
import engine_gaps

P3 = ROOT / "docs/part-3-frameworks"


def page(rel):
    return " ".join((P3 / rel).read_text(encoding="utf-8").split())


def calc(name):
    with (ROOT / "data/calc" / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


class Case(unittest.TestCase):
    def has(self, text, *parts):
        for s in parts:
            self.assertTrue(s in text, f"not on the page: {s}")


class Guide(Case):
    def test_gaps(self):
        d = json.loads((ROOT / "data/calc/engine_gaps.json").read_text(encoding="utf-8")); self.assertEqual(d["gaps"], engine_gaps.gaps()); self.assertEqual(d["flips"], engine_gaps.flips())
        g = d["gaps"]; self.assertEqual([round(v["typical_gap"], 1) for v in g.values()], [1.2, 1.5, 1.5, 1.6, 1.9]); self.assertEqual((g["SGLang or vLLM"]["pairs"], g["SGLang or vLLM"]["over_1_5"]), (31, 11))
        self.has(page("3.15-comparison-guide.md"), "typical gap between them is 1.2 times", "In 11 of 31 pairs the gap is above 1.5", "vLLM did more work in 36 of 60 readings and SGLang in 20", "SGLang led in 19 of 33 and vLLM in 9")

    def test_matrix(self):
        q = calc("engine_matrix.csv"); same = sum(r["vllm"] == r["sglang"] == r["tensorrt-llm"] for r in q)
        self.assertEqual((len(q), same), (15, 10)); self.has(page("3.15-comparison-guide.md"), "For ten of fifteen techniques vLLM, SGLang and TensorRT-LLM stand at the same point")


class Media(Case):
    def test_numbers(self):
        t = page("layers/3.13-media-frameworks.md"); v = [float(r["times_as_fast_as_diffusers"]) for r in calc("media_vs_diffusers.csv")]
        self.assertEqual((len(v), round(st.median(v), 1), min(v), max(v)), (14, 1.5, .974, 6.29))
        b = {(r["test"], r["together"]): float(r["throughput_times_one_by_one"]) for r in calc("media_batching.csv")}
        self.assertEqual((round(b["GLM-Image writing part", "32"], 1), b["GLM-Image cleaning part", "32"]), (19.7, .93))
        self.assertEqual([round(x, 1) for x in (20.4 + 12.2, (33.2 + 420.6) / 32, 33.2 / 32 + 12.2)], [32.6, 14.2, 13.2])
        d = defaultdict(list)
        for r in calc("media_support_days.csv"):
            if re.fullmatch(r"-?\d+", r["days_to_stable_tag"]):
                d[r["framework"]].append(max(0, int(r["days_to_stable_tag"])))
        self.assertEqual([st.median(d[k]) for k in ("ComfyUI", "SGLang", "Diffusers", "vLLM-Omni", "TensorRT-LLM")], [.5, 10, 17, 38, 314])
        self.has(t, "The middle of 14 tests is 1.5", "19.7 times", "ComfyUI 0.5 in the middle, SGLang 10, Diffusers 17, vLLM-Omni 38, TensorRT-LLM 314", "32.6 together", "14.2 seconds each", "= 13.2 seconds")

    def test_whisper(self):
        q = {(r["round"], r["submitter"], r["system"]): r for r in calc("mlperf_whisper.csv")}
        t = q["v5.1", "HPE", "HPE_Cray_XD670_H200_SXM_141GBx8_TRT"]; v = [r for r in q.values() if r["tokens_per_s"] and abs(float(r["tokens_per_s"]) - 36396) < 1]
        self.assertEqual(len(v), 1); v = v[0]
        self.assertEqual((round((float(v["tokens_per_s"]) / float(t["tokens_per_s"]) - 1) * 100, 1), round((1 - float(v["clips_per_s"]) / float(t["clips_per_s"])) * 100, 1)), (5.6, 10.6))


class Starting(Case):
    def test_cold_start(self):
        p = cold_start.phases(); t = page("layers/3.11-orchestration-routing.md")
        self.assertEqual((p["n"], p["compile_largest"], p["weights_largest"]), (22, 20, 0)); self.assertEqual([round(x) for x in p["cold"] + p["thaw"] + p["faster"]], [87, 187, 1111, 4, 14, 43, 8, 17, 36])
        self.assertEqual([round(100 * cold_start.spare(s)) for s in (921, 350, p["cold"][1], p["thaw"][1])], [111, 33, 16, 1])
        w = calc("cold_weights.csv")[0]; self.assertEqual((round(481 / float(w["start_after_weights_s"]), 2), round(481 / float(w["start_after_weights_and_kernels_s"]), 1), round(float(w["weights_before_s"]) / float(w["weights_after_s"]))), (1.15, 4.6, 6))
        self.has(t, "20 of 22 setups", "| 111% |", "| 33% |", "| 16% |", "| 1% |", "1.15 times", "4.6 times", "17 in the middle")

    def test_new_copies_stay_idle(self):
        q = {r["rule"]: r for r in calc("scaleout_rules.csv")}; self.assertEqual((q["follow the cache (default)"]["new_copies_share_pct"], q["ignore the cache, least load"]["first_word_median_s"]), ("0", "0.15"))


class Agents(Case):
    def test_request(self):
        r = agent_request.request(); t = page("layers/3.12-structured-output-runtimes.md")
        self.assertEqual([round(r[k]) for k in ("request_s", "model_s", "tools_s", "model_twice_as_fast", "tools_twice_as_fast")], [258, 106, 154, 20, 30]); self.assertEqual((round(r["rent_cents"], 1), round(r["left_on_usd"], 2)), (1.2, 1.36))
        self.assertEqual([round(x) for x in r["new_room_each_call"]], [2, 6]); self.assertEqual((round(r["model_s"] / 2), round(r["tools_s"] / 2)), (53, 77))
        self.has(t, "saves 53 seconds, a fifth", "save 77", "0.2% to 0.5%", "2% to 6%", "$1.36", "1.2 cents")

    def test_rooms_and_forms(self):
        q = [float(r["start_median_s"]) for r in calc("sandboxes.csv")]; b = [float(r["build_job_s"]) for r in calc("sandboxes.csv")]; self.assertEqual((len(q), sum(x < 1 for x in q), min(b), round(max(b))), (11, 10, 48.0, 132))
        m = {r["engine"].split()[0]: r for r in calc("maskbench.csv")}; x, l = m["XGrammar"], m["LLGuidance"]
        self.assertEqual((round(float(l["mask_median_us"]) / float(x["mask_median_us"])), round(float(x["mask_p99_us"]) / float(l["mask_p99_us"]))), (5, 11)); self.assertEqual(st.median(float(r["tool_share_pct"]) for r in calc("tool_share.csv")), 39.5)


class Chips(Case):
    def test_age_and_holes(self):
        q = [r for r in calc("plugin_age.csv") if r["minor_versions_behind"]]; v = [int(r["minor_versions_behind"]) for r in q]; self.assertEqual((len(v), st.median(v), min(v), max(v)), (17, 5, 0, 25))
        n = defaultdict(int)
        for r in calc("chip_features.csv"):
            n[r["state"]] += r["chip"] != "NVIDIA GPU"
        self.assertEqual(dict(n), {"full": 25, "part": 26, "no": 6, "untested": 3}); self.has(page("layers/3.14-one-framework-many-chips.md"), "25 say yes, 26 partly, 6 no and 3 untested", "The middle plug-in is five versions behind")
        c = calc("sglang_neuron_cells.csv"); s = [sum(int(r[k]) for r in c) for k in ("tested", "served", "refused")]; self.assertEqual((sum(s), [round(100 * x / sum(s)) for x in s]), (269, [30, 17, 52]))


if __name__ == "__main__":
    unittest.main()
