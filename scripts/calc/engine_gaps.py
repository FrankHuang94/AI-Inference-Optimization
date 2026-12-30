"""Page 3.15: how large is the gap between two engines, next to other changes? Reads the files in data/calc, writes data/calc/engine_gaps.json.

A gap is the larger result divided by the smaller one, so 1.5 means "one side did 1.5 times as much", whoever won. One value for each pair:
the reading in the middle of the speeds that both sides reach. All results are tokens for each chip at the same speed for each user, from InferenceX.
"""
import csv
import json
import statistics as st
from collections import defaultdict
from pathlib import Path

CALC = Path(__file__).resolve().parents[2] / "data/calc"


def rows(name):
    with (CALC / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def middle(v):
    return st.median(sorted(v))


def gaps():
    out = {}
    pairs = rows("sglang_vllm_pairs.csv")
    out["SGLang or vLLM, one server"] = [float(r["middle_ratio"]) for r in pairs if r["layout"] == "one server"]
    out["SGLang or vLLM, split"] = [float(r["middle_ratio"]) for r in pairs if r["layout"] == "split"]
    trt = defaultdict(list)
    for r in rows("trt_ratios.csv"):
        trt[r["test"], r["trt_series"], r["rival_series"], r["trt_date"]].append(float(r["ratio"]))
    out["TensorRT-LLM or a rival"] = [middle(v) for v in trt.values()]
    out["The same engine, 7 to 14 months later"] = [float(r["ratio_median3"]) for r in rows("chip_series.csv")]
    split = defaultdict(list)
    for r in rows("dynamo_vs_plain.csv"):
        if r["what_differs"] == "split + Dynamo vs plain":
            split[r["model"], r["chip"], r["format"], r["test"], r["tokens_in"]].append((float(r["speed_per_user_tps"]), float(r["ratio"])))
    v = [[q for _, q in sorted(x)] for x in split.values()]
    out["Split with Dynamo or one server, slowest users"] = [x[0] for x in v]
    out["Split with Dynamo or one server, fastest users"] = [x[-1] for x in v]
    return {k: dict(pairs=len(q), ratios=[round(x, 3) for x in q], typical_gap=round(st.median(max(x, 1 / x) for x in q), 2), middle=round(st.median(q), 2), over_1_5=sum(max(x, 1 / x) > 1.5 for x in q)) for k, q in out.items()}


def flips():
    """Pairs of readings in which one changed condition turns the winner around. Ratio above 1: the first engine did more."""
    s = {(r["model"], r["chip"], r["layout"]): r for r in rows("sglang_vllm_pairs.csv")}
    t = defaultdict(list)
    for r in rows("trt_ratios.csv"):
        t[r["test"], r["trt_series"], r["rival_series"]].append(float(r["ratio"]))
    f = lambda *k: float(s[k]["middle_ratio"])
    one = s["DeepSeek-V4-Pro", "gb200", "split"]
    return [dict(change="The model", also="the guesser and the date, too", who="TensorRT-LLM against SGLang, coding sessions, GB300", a="GLM-5.3", ra=middle(t["GLM-5.3, agent traces", "gb300_dynamo-trt", "gb300_dynamo-sglang"]), b="DeepSeek V4 Pro", rb=middle(t["DeepSeek-V4-Pro, agent traces", "gb300_dynamo-trt", "gb300_dynamo-sglang"])),
            dict(change="The chip", also="", who="TensorRT-LLM against vLLM, gpt-oss-120b, 8,192 in", a="B200", ra=middle(t["gpt-oss-120b, 8k in, 1k out", "b200_trt", "b200_vllm"]), b="H200", rb=middle(t["gpt-oss-120b, 8k in, 1k out", "h200_trt", "h200_vllm"])),
            dict(change="The layout", also="the version and the store, too", who="SGLang against vLLM, DeepSeek V4.1 Flash, GB300", a="split over a rack", ra=f("DeepSeek-V4.1-Flash", "gb300", "split"), b="one server", rb=f("DeepSeek-V4.1-Flash", "gb300", "one server")),
            dict(change="The speed for each user", also="", who="SGLang against vLLM, DeepSeek V4 Pro, GB200, split", a=f"{float(one['high_speed_tps']):.0f} tokens a second", ra=float(one["high_ratio"]), b=f"{float(one['low_speed_tps']):.0f} a second", rb=float(one["low_ratio"]))]


if __name__ == "__main__":
    d = dict(gaps=gaps(), flips=flips())
    (CALC / "engine_gaps.json").write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")
    for k, v in d["gaps"].items():
        print(f"{k}: {v['pairs']} pairs, typical gap {v['typical_gap']}, over 1.5: {v['over_1_5']}")
    for q in d["flips"]:
        print(q)
