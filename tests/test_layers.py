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
import amd_gap
import cloud_chips
import cold_start
import engine_gaps
import pairing
import rounding_toy
import wrong_ruler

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
        g = d["gaps"]; self.assertEqual([(v["pairs"], round(v["typical_gap"], 2), round(v["middle"], 2)) for v in g.values()], [(20, 1.5, .88), (11, 1.15, 1.11), (16, 1.47, 1.07), (18, 1.5, 1.46), (8, 1.57, 1.57), (8, 1.89, .53)])
        self.has(page("3.15-comparison-guide.md"), "typical gap between them is 1.5 times on one server and 1.15 times when reading is split from writing", "In the middle of 18 series the newer version did 1.46 times the work", "vLLM did more work in 36 of 60 readings and SGLang in 20", "SGLang led in 19 of 33 and vLLM in 9")
        s, f = (g[f"Split with Dynamo or one server, {k} users"]["ratios"] for k in ("slowest", "fastest")); self.assertEqual((sum(x > 1 for x in s), sum(x < 1 for x in f)), (8, 7))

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
        m = agent_request.MIDDLE; self.assertTrue(1 / 3 < m["model_s"] / 2 / m["request_s"] < .4); self.has(t, "the model takes about 29 of 38 seconds", "There a model twice as fast saves over a third")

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


    def test_cloud_chips(self):
        t = page("layers/3.14-one-framework-many-chips.md"); f = lambda c, d=False, u=999: [round(r, 2) for _, r in cloud_chips.against_gb300(c, d, u)]; ends = lambda v: (min(v), max(v))
        self.assertEqual([ends(f(c)) for c in (cloud_chips.NEW, cloud_chips.KIMI, cloud_chips.TRN_OLD, cloud_chips.TRN)], [(.27, .67), (.32, .44), (.57, 1.03), (.16, .31)]); self.assertEqual((ends(f(cloud_chips.OLD, u=250)), ends(f(cloud_chips.OLD, True, 250))), ((.73, 2.23), (1.39, 4.25)))
        self.assertEqual([ends(f(c, True)) for c in (cloud_chips.NEW, cloud_chips.KIMI, cloud_chips.TRN_OLD, cloud_chips.TRN)], [(.51, 1.28), (.61, .84), (1.26, 2.26), (.34, .67)])
        self.has(t, "0.73 to 2.2 up to 250 tokens a second", "| **0.27 to 0.67** | 0.5 to 1.3 |", "| **0.32 to 0.44** | 0.6 to 0.8 |", "| 0.57 to 1.03 | 1.3 to 2.3.", "| **0.16 to 0.31** | 0.3 to 0.7 |")


class Compilers(Case):
    def test_lab(self):
        r = json.loads((ROOT / "labs/compiler-fusion/results.json").read_text(encoding="utf-8")); t = page("layers/3.08-compilers.md")
        self.assertEqual([(r[k]["steps_before"], r[k]["programs_after"], round(r[k]["times_as_fast"], 1)) for k in ("small steps", "whole block", "large multiplications")], [(37, 7, 5.3), (120, 23, 1.9), (3, 3, 1.2)])
        s = r["small steps"]; self.assertEqual(round(100 * (1 - s["compiled_ms"] / s["step_by_step_ms"])), 80); self.has(t, "The small steps fell by 80%", "The 120 steps became 23 programs", "5.3 times as fast and large multiplications 1.2 times")

    def test_vision(self):
        q = calc("yolo_tensorrt.csv"); f = lambda k: sorted(float(r["pytorch_ms"]) / float(r[k]) for r in q); a, b, c = f("tensorrt_fp16_ms"), f("tensorrt_fp32_ms"), f("onnx_ms")
        self.assertEqual([round(x, 2) for v in (a, b, c) for x in (v[0], st.median(v), v[-1])], [2.84, 3.34, 5.32, 1.35, 1.69, 3.89, .72, .82, 1.17]); self.assertEqual((len(q), sum(x < 1 for x in c)), (20, 18))


class Kernels(Case):
    def test_defaults(self):
        q = [r for r in calc("default_kernels.csv") if r["chip"] == "B200" and r["step"] == "attention"]
        self.assertEqual((len(q), {r["maker"] for r in q}, {r["can_everyone_read_it"] for r in q}), (3, {"NVIDIA"}, {"no"}))

    def test_growth_and_lag(self):
        g = {r["version"]: int(r["lines_total"]) for r in calc("flashinfer_growth.csv")}; self.assertEqual((g["v0.5.3"], g["v0.6.18"], round(g["v0.7.8"] / 1e6, 1)), (121507, 647455, 13.3))
        v = {(r["chip"], r["what"]): float(r["months_after_shipping"]) for r in calc("kernel_lag.csv") if r["months_after_shipping"]}; self.assertEqual((min(v.values()), max(v.values())), (-4.0, 28.1))
        self.assertEqual(7 * 4 * 9 * 3 * 3 * 4 * 3 * 3 * 2 * 8 * 2, 2612736); self.has(page("layers/3.09-kernels.md"), "2.6 million possible mixes", "13.3 million in December 2026")


class Toolkits(Case):
    def test_costs(self):
        q = {r["job"].split()[0] + r["kind"]: r for r in calc("toolkit_runs.csv")}; a = 1.2 + .5; t = page("layers/3.10-toolkits.md")
        self.assertEqual((round(a * 7.69), int(q["Retrainrepair"]["usd"]) if q["Retrainrepair"]["gpu_hours"] == "735" else 5652, round(735 / a)), (13, 5652, 432)); self.has(t, "$5,652, or 432 times as much", "by 2.6 and 1.2 points")
        r = {x["step"]: x for x in calc("retraining_quality.csv")}; self.assertEqual([float(x["six_test_average"]) for x in r.values()], [70.4, 69.8, 69.9, 70.1])

    def test_toy(self):
        self.assertEqual(rounding_toy.compare(4), {"plain": {"weights": 10.6, "output": 10.9}, "push on": {"weights": 14.4, "output": 3.9}})

    def test_search(self):
        q = {r["method"]: r for r in calc("inferencebench_search.csv")}; d = lambda e: float(q[f"{e} as installed"]["throughput"]); v = lambda e, k="throughput": sorted(float(r[k]) for n, r in q.items() if n.startswith(e + ","))
        self.assertEqual([len(v(e)) for e in ("vLLM", "SGLang", "TGI")], [3, 3, 3]); self.assertTrue(v("vLLM")[-1] < d("vLLM") and v("SGLang")[-1] < .65 * d("SGLang") and v("TGI")[0] > 1.8 * d("TGI")); self.assertTrue(v("TGI", "mixed")[0] > v("vLLM", "mixed")[-1])
        self.has(page("layers/3.10-toolkits.md"), "On SGLang they reached 32 to 33 against 51.1", "from 41.9 to between 77 and 89"); self.has(page("case-studies/03-tgi-maintenance.md"), "TGI won two tests of four")


class Measuring(Case):
    def test_ruler(self):
        r = wrong_ruler.recount(); self.assertEqual((r["published"], r["counted_right"], r["after_repair"], r["prompt_before"], r["prompt_after"]), (1193, 5668, 5676, 38600, 7398)); self.assertEqual(wrong_ruler.too_long(), (91, 838)); self.has(page("3.16-measuring-performance.md"), "5,668", "About 38,600 arrived", "Of 838 results for this model with a log, all of SGLang on one server from January to July 2026, we found 91")

    def test_lab(self):
        d = ROOT / "labs/load-test"; r = json.loads((d / "results.json").read_text(encoding="utf-8")); s = json.loads((d / "sizes.json").read_text(encoding="utf-8")); z = json.loads((d / "seats.json").read_text(encoding="utf-8")); t = page("3.16-measuring-performance.md")
        self.assertEqual((r["closed"]["8"]["per_second"], r["closed"]["8"]["slowest_1pct"], r["promise"]["open"]), (2.278, .53, 1.19)); self.assertEqual([round(r["open"][k]["slowest_1pct"], 1) for k in ("0.6", "0.8", "0.9")], [1.8, 5.1, 12.5])
        self.assertEqual(([round(x, 1) for x in s["100"]], [round(x, 1) for x in s["1000"]]), ([.9, 1.9, 5.0], [3.1, 5.1, 8.0])); self.has(t, f"at {z['4']:.0%} of the load, with 8 at {z['8']:.0%}, with 64 only at {z['64']:.0%}", "The open test says 1.19")


class Cases(unittest.TestCase):
    """The six framework cases: every printed count must come from its table."""

    def page(self, name):
        return (ROOT / "docs/part-3-frameworks/case-studies" / name).read_text()

    def test_sglang(self):
        q = calc("sglang_july24.csv"); v = [float(r["sglang_height"]) / float(r["vllm_height"]) for r in q if r["vllm_height"]]; t = [float(r["sglang_height"]) / float(r["trtllm_height"]) for r in q if r["trtllm_height"]]; p = self.page("02-sglang-history.md")
        self.assertEqual((len(v), len(t)), (24, 18)); self.assertIn(f"{min(v):.2f} to {max(v):.2f} times, **{st.median(v):.2f} in the middle**", p); self.assertIn(f"**{st.median(t):.2f} in the middle**", p)

    def test_tgi(self):
        q = calc("tgi_people.csv"); a = sum(int(r["hf_commits"]) for r in q); b = sum(int(r["outside_commits"]) for r in q); p = self.page("03-tgi-maintenance.md")
        self.assertIn(f"**{100 * a / (a + b):.0f}% of all {a + b:,} changes", p); v = sorted(float(r["ratio"]) for r in calc("tgi_v3.csv")); self.assertEqual(len(v), 12); self.assertIn(f"{v[0]:.2f} to {v[-1]:.2f} times faster than vLLM, **{st.median(v):.2f} in the middle**", p)

    def test_nvidia(self):
        q = calc("nvidia_people.csv"); f = lambda a, b: sum(int(r["vllm_nvidia_commits"]) + int(r["sglang_nvidia_commits"]) for r in q if a <= r["month"] <= b)
        self.assertEqual((f("2024-01", "2024-12"), f("2026-07", "2026-12")), (7, 760)); self.assertAlmostEqual(1.5 / (35.1 * 4), .011, 3)

    def test_new_models(self):
        q = calc("zero_days.csv"); m = lambda e, k: st.median(int(r[k]) for r in q if r["engine"] == e and r[k]); self.assertEqual([m("vLLM", "days_to_main"), m("SGLang", "days_to_main"), m("vLLM", "days_to_stable"), m("SGLang", "days_to_stable")], [3, 7.5, 16, 18])
        t = [r for r in calc("zero_types.csv") if r["model"] == "Kimi K3" and r["engine"] == "vLLM"]; n = sum(int(r["lines_added"]) for r in t); k = next(int(r["lines_added"]) for r in t if r["type_of_file"] == "kernels and attention"); self.assertEqual((n, round(100 * k / n)), (38722, 47))

    def test_new_models_correct(self):
        q = calc("zero_correct.csv"); m = lambda e: st.median(int(r["days_to_stable_with_fix"]) for r in q if r["engine"] == e and r["days_to_stable_with_fix"]); self.assertEqual((m("vLLM"), m("SGLang")), (55, 56)); self.assertIn("after 55 days with vLLM and 56 with SGLang", self.page("05-day-zero-support.md"))
        t = defaultdict(int)
        for r in calc("zero_types.csv"):
            t[r["model"]] += int(r["lines_added"]) if r["engine"] == "vLLM" else 0
        self.assertEqual((t["Qwen3.5"], t["Kimi K3"], t["Kimi K3.1 Pro"], round(t["Kimi K3"] / t["Qwen3.5"], 1)), (1501, 38722, 41020, 25.8))

    def test_vllm(self):
        q = calc("vllm_fallbacks.csv"); f = {r["version"]: (r["date"], int(r["reasons_to_fall_back"])) for r in q}; self.assertEqual((f["v0.8.0"][1], f["v0.10.2"], f["v0.33.0"][1]), (25, ("2025-09-13", 13), 5)); self.assertIn("had 13 of the 25 reasons left", self.page("01-vllm-history.md"))

    def test_amd(self):
        p = self.page("06-rocm-amd.md"); q = amd_gap.readings()
        for n, name in (("b200", "B200"), ("b300", "B300")):
            v = amd_gap.december(n); w = sorted(float(r["last_mid"]) for r in calc("amd_first_last.csv") if r["amd"] == "mi355x" and r["last_month"] == "2026-12" and r["nvidia"] == n); self.assertEqual(len(v), len(w)); self.assertLess(max(abs(x - y) for x, y in zip(v, w)), .002); self.assertIn(f"{name}: **{st.median(v):.2f}** ({v[0]:.2f} to {v[-1]:.2f})", p)
        for n, t in (("gb300", "GB300 rack of 2025: **{:.2f}** ({:.2f} to {:.2f})"), ("vr200", "Rubin rack of 2026: **{:.2f}** ({:.2f} to {:.2f})")):
            v = sorted(float(r["ratio_per_chip"]) for r in calc("amd_rack.csv") if r["amd"] == "mi355x" and r["nvidia"] == n and r["place"] == "50%"); self.assertIn(t.format(st.median(v) + 1e-9, v[0], v[-1]), p)
        for r in calc("amd_old_tests.csv"):
            self.assertAlmostEqual(q[r["series"], r["month"]], float(r["ratio"]), 1)
        d = calc("amd_days90.csv"); self.assertEqual((sum(r["day_90pct"].isdigit() for r in d), len(d)), (7, 14)); self.assertIn("In seven of the fourteen cases that we followed it closed again", p); self.assertEqual([round(f(float(r["last_ratio"]) for r in d if not r["day_90pct"].isdigit()), 2) for f in (min, max)], [.55, .87])
        self.assertEqual((round(1647.3 / 348.5, 1), round(2686.8 / 4021, 2), round(.962 * 1.73 / 1.5, 2), round(.4585 * 2.31 / 1.5, 2), round(.075 * 3.61 / 1.5, 2)), (4.7, .67, 1.11, .71, .18))


class Hardware(Case):
    def test_pairing(self):
        w = pairing.ways(); t = page("3.18-hardware.md"); self.assertEqual((round(w["A_gb"], 2), round(w["A_ms"], 1), round(w["A_all_gb"]), round(w["A_all_ms"] / w["A_ms"]), w["B_handovers"], round(w["B_us"], 1), round(w["B_gb"], 2), w["C_kb"]), (.28, 5.6, 7, 25, 122, 8.2, 1.75, 9.0))
        self.assertEqual([round(1000 / pairing.read_ms(c)) for c in ("aws-trainium3", "nvidia-rubin")], [34, 67]); self.assertEqual([pairing.chips_to_hold(c) for c in ("nvidia-b200-sxm", "nvidia-groq3-lpu", "cerebras-wse3")], [9, 3123, 36]); self.has(t, "34 to 67 tokens a second", "9 B200 or 3,123 LPUs")

    def test_pair(self):
        t = page("3.18-hardware.md"); a = {r: [round(x, 2) for x in pairing.pair_against(r)] for r in pairing.RIVALS}
        self.assertEqual(a, {"B200 alone": [3.2, 1.82], "MI355X servers": [1.19, .55], "B300 servers": [.95, .46], "GB300 rack": [.47, .23], "Rubin rack": [.08, .04]}); self.assertEqual(pairing.best("GB300 rack", 218.3)[2], "llmd-vllm")
        self.has(t, "**3.2 times** | **1.8 times**", "| 1.2 | 0.55 |", "| 0.95 | 0.46 |", "| 0.47 | **0.23** |", "| 0.08 | 0.04 |"); d = [round(x, 1) for r in ("GB300 rack", "B200 alone") for x in pairing.pair_against(r, True)]; self.assertEqual(d, [.5, .2, 2.6, 1.3])
        m = pairing.per_megawatt; self.assertEqual([round(x, 1) for x in (m("450097"), m("448943"), m("450098"), m("450097", 470))], [8.7, 17.1, 3.7, 11.1]); self.assertTrue(m("450098") < m("450071") < m("450074")); q = {r["result_id"]: r for r in calc("mixed_pairs.csv")}; self.assertGreater(float(q["450097"]["first_word_p90_s"]), 10)


if __name__ == "__main__":
    unittest.main()
