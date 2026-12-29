"""Rebuild DeepSeek's published 24-hour inference figures from their stated inputs.

    python scripts/calc/deepseek_day.py          # prints the check and writes data/calc/deepseek_day.json

Stated inputs: https://github.com/deepseek-ai/open-infra-index (Day 6 post, 1 March 2025).
Everything marked `derived` is this repo's arithmetic, not a DeepSeek statement.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
# --- stated by DeepSeek ---
AVG_NODES, PEAK_NODES, GPUS, USD_GPU_H = 226.75, 278, 8, 2.0
IN, HIT, OUT = 608e9, 342e9, 168e9
PREFILL_TPS, DECODE_TPS = 73_700, 14_800          # per node, input including cache hits; output
USER_TPS = (20, 22)
KV_LEN = 4_989                                     # average cached context per output token
R1 = dict(hit=.14, miss=.55, out=2.19)             # USD per million tokens, January 2025
V3 = dict(hit=.07, miss=.27, out=1.10)             # USD per million tokens, V3 launch list price, December 2024
STATED = dict(cost=87_072, revenue=562_027, ratio=5.45)
# Node count by time of day, read by eye from DeepSeek's step chart: (hour the step starts, nodes)
STEPS = [(12, 278), (24, 218), (25.25, 188), (26, 158), (26.75, 128), (27, 98), (27.5, 68), (30.5, 98), (31, 128),
         (31.5, 188), (32, 218), (32.5, 278), (36, None)]
# --- DeepSeek-V3 dimensions, from its config.json on Hugging Face ---
H, LAYERS, DENSE, FF, MOE_FF, HEADS, VOCAB = 7168, 61, 3, 18432, 2048, 128, 129_280
Q_RANK, KV_RANK, QK_HEAD, ROPE_HEAD, V_HEAD = 1536, 512, 128, 64, 128
KV_BYTES = 70_272                                  # per token, Table 1 of arXiv 2505.09343


def revenue(p):
    return HIT / 1e6 * p["hit"] + (IN - HIT) / 1e6 * p["miss"] + OUT / 1e6 * p["out"]


def run():
    day = 86_400
    gpu_h = AVG_NODES * GPUS * 24
    cost = gpu_h * USD_GPU_H
    r1, v3 = revenue(R1), revenue(V3)
    chart_nodes = sum(n * (STEPS[i + 1][0] - t) for i, (t, n) in enumerate(STEPS[:-1])) / 24
    pre, dec = IN / day / PREFILL_TPS, OUT / day / DECODE_TPS
    per_gpu = [DECODE_TPS / GPUS / u for u in USER_TPS]
    kv_gb = [s * KV_LEN * KV_BYTES / 1e9 for s in per_gpu]
    expert = 3 * H * MOE_FF
    mla = (H * Q_RANK + Q_RANK * HEADS * (QK_HEAD + ROPE_HEAD) + H * (KV_RANK + ROPE_HEAD)
           + KV_RANK * HEADS * (QK_HEAD + V_HEAD) + HEADS * V_HEAD * H)
    w = dict(experts=(LAYERS - DENSE) * 3 * expert / 1e9, attention=LAYERS * mla / 1e9,
             other=(DENSE * 3 * H * FF + 2 * VOCAB * H) / 1e9)          # FP8: one byte per weight
    return dict(
        gpu_hours=gpu_h, cost=cost, revenue_r1=r1, revenue_v3=v3, revenue_gap=r1 - STATED["revenue"],
        profit_over_cost=(r1 - cost) / cost, margin_r1=(r1 - cost) / r1, margin_v3=(v3 - cost) / v3,
        revenue_parts=dict(hit=HIT / 1e6 * R1["hit"], miss=(IN - HIT) / 1e6 * R1["miss"], out=OUT / 1e6 * R1["out"]),
        hit_rate=HIT / IN, chart_average_nodes=chart_nodes, night_low=min(n for _, n in STEPS if n),
        prefill_nodes=pre, decode_nodes=dec, implied_nodes=pre + dec, node_gap=(pre + dec) / AVG_NODES - 1,
        usd_per_m_output=GPUS * USD_GPU_H / 3600 / DECODE_TPS * 1e6,
        usd_per_m_input=GPUS * USD_GPU_H / 3600 / PREFILL_TPS * 1e6,
        usd_per_m_uncached=GPUS * USD_GPU_H / 3600 / (PREFILL_TPS * (1 - HIT / IN)) * 1e6,
        uncached_tps_per_prefill_node=PREFILL_TPS * (1 - HIT / IN),
        cost_without_handback=PEAK_NODES * GPUS * 24 * USD_GPU_H, margin_without_handback=1 - PEAK_NODES * GPUS * 24 * USD_GPU_H / r1,
        prefill_share=pre / (pre + dec), breakeven_gpu_hour_r1=r1 / gpu_h, breakeven_gpu_hour_v3=v3 / gpu_h,
        requests_per_decode_gpu=per_gpu, kv_gb_per_decode_gpu=kv_gb, weights_gb_per_decode_gpu=w,
        used_gb=[sum(w.values()) + k for k in kv_gb],
        margin_by_gpu_price={str(g): dict(r1=1 - gpu_h * g / r1, v3=1 - gpu_h * g / v3) for g in (1, 2, 3, 4, 6, 8)})


if __name__ == "__main__":
    d = run()
    (ROOT / "data/calc/deepseek_day.json").write_text(json.dumps(d, indent=1) + "\n")
    print(json.dumps(d, indent=1))
