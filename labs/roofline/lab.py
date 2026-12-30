"""Lab: why reading a prompt and writing an answer stress a chip in opposite ways.

    python labs/roofline/lab.py            # about 20 seconds on a laptop CPU

What it shows
  1. A real measurement on this computer. Multiplying a matrix by one vector (like writing one token for one user) runs far
     below the processor's speed. Multiplying it by many vectors (like reading a prompt, or serving many users) runs close to it.
  2. The same rule in one formula, the roofline: time = the larger of (operations / chip speed) and (bytes / memory speed).
  3. What the formula says about a language model on a GPU: speed for one user, users needed to fill the chip, and prompt time.

The formulas are shared with docs/interactive/roofline-explorer.html; tests/test_foundations.py compares the two.
"""
from __future__ import annotations
import argparse
import json
import time
from pathlib import Path

HERE = Path(__file__).parent

# ---------------------------------------------------------------- the model (also used by the page charts)


def step_time(ops: float, bytes_: float, flops: float, bandwidth: float) -> float:
    """Roofline: a step takes as long as its slower half, arithmetic or memory. Units: operations, bytes, per second."""
    return max(ops / flops, bytes_ / bandwidth)


def decode_step(m: dict, users: int, context: int) -> tuple[float, float]:
    """(operations, bytes read) to write one token for each of `users` requests that each hold `context` tokens."""
    ops = users * (2 * m["active_params"] + 4 * m["attn_width"] * context)
    return ops, weight_bytes(m, users) + users * context * m["kv_bytes"]


def prefill_step(m: dict, tokens: int) -> tuple[float, float]:
    """(operations, bytes) to read a prompt of `tokens` in one pass, with nothing cached."""
    return 2 * m["active_params"] * tokens + 2 * m["attn_width"] * tokens ** 2, weight_bytes(m, tokens) + tokens * m["kv_bytes"]


def weight_bytes(m: dict, tokens: int) -> float:
    """Weights read in one pass. A dense model reads all of them. A mixture-of-experts model reads the experts its tokens pick:
    with random picks, a share 1 - (1 - k/E)^tokens of them."""
    dense, experts = m["params"] - m.get("expert_params", 0), m.get("expert_params", 0)
    touched = 1 - (1 - m["experts_used"] / m["experts"]) ** tokens if experts else 0
    return (dense + experts * touched) * m["bytes_per_weight"]


def decode_speed(m: dict, chip: dict, users: int, context: int) -> dict:
    """Speed for each user and for the whole chip, and what limits it. `reach` is the share of peak each unit really attains."""
    ops, by = decode_step(m, users, context)
    F, B = chip["flops"] * chip.get("reach_flops", 1), chip["bandwidth"] * chip.get("reach_bandwidth", 1)
    t = step_time(ops, by, F, B)
    return {"per_user": 1 / t, "total": users / t, "limit": "compute" if ops / F > by / B else "memory",
            "compute_used": ops / F / t, "intensity": ops / by}


def prefill_time(m: dict, chip: dict, tokens: int) -> float:
    ops, by = prefill_step(m, tokens)
    return step_time(ops, by, chip["flops"] * chip.get("reach_flops", 1), chip["bandwidth"] * chip.get("reach_bandwidth", 1))


def max_users(m: dict, chip: dict, context: int) -> int:
    """Requests that fit in memory once the weights are loaded."""
    return max(0, int((chip["memory"] - m["params"] * m["bytes_per_weight"]) // (context * m["kv_bytes"])))


def crossover_users(m: dict, chip: dict) -> float:
    """Users at which arithmetic takes as long as reading the weights (short context, dense model)."""
    F, B = chip["flops"] * chip.get("reach_flops", 1), chip["bandwidth"] * chip.get("reach_bandwidth", 1)
    return m["params"] * m["bytes_per_weight"] / B * F / (2 * m["active_params"])


# Llama 3.1 8B: 8.03 billion weights, 32 layers, 8 key-value heads of 128 numbers, hidden width 4,096 (config.json).
LLAMA_8B = dict(params=8.03e9, active_params=8.03e9, attn_width=32 * 4096, kv_bytes=2 * 32 * 8 * 128 * 2, bytes_per_weight=2)
# NVIDIA H100 SXM data sheet: 80 GB, 3.35 TB/s, 989 trillion 16-bit operations a second (dense).
H100_FP16 = dict(memory=80e9, bandwidth=3.35e12, flops=989e12)


# ---------------------------------------------------------------- the measurement


def measure(n: int, seconds: float):
    """Billions of operations a second for a matrix times 1, 2, 4 ... 256 vectors. Same matrix, same rule, different sharing."""
    import numpy as np
    rng = np.random.default_rng(0)
    W = rng.standard_normal((n, n), dtype=np.float32)
    out = []
    for users in (1, 2, 4, 8, 16, 32, 64, 128, 256):
        X = rng.standard_normal((n, users), dtype=np.float32)
        W @ X
        k, t0 = 0, time.perf_counter()
        while time.perf_counter() - t0 < seconds:
            W @ X
            k += 1
        dt = (time.perf_counter() - t0) / k
        out.append(dict(vectors=users, gops=2 * n * n * users / dt / 1e9, weights_gb_s=4 * n * n / dt / 1e9))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--size", type=int, default=8192, help="matrix side; must be larger than the processor's cache")
    ap.add_argument("--seconds", type=float, default=.8)
    a = ap.parse_args()
    print(f"1. This computer: a {a.size} by {a.size} matrix ({4 * a.size ** 2 / 1e6:.0f} MB) times 1 to 256 vectors")
    ms = measure(a.size, a.seconds)
    for r in ms:
        print(f"   {r['vectors']:>4} vectors at once: {r['gops']:>7.1f} billion operations/s   {'#' * int(40 * r['gops'] / max(q['gops'] for q in ms))}")
    print(f"   Sharing one read of the matrix among many vectors did {max(q['gops'] for q in ms) / ms[0]['gops']:.0f} times more arithmetic per second.")

    print("2. The roofline for Llama 3.1 8B in 16-bit numbers on one H100 (published peak figures)")
    out = {"users": [], "prompt": [], "measured_here": ms}
    for users in (1, 8, 32, 128, 256, 512):
        d = decode_speed(LLAMA_8B, H100_FP16, users, 1000)
        out["users"].append(dict(users=users, **d))
        print(f"   {users:>4} users: {d['per_user']:>5.0f} tokens/s each, {d['total']:>7,.0f} in total, limited by {d['limit']}, arithmetic units busy {d['compute_used']:.1%}")
    print(f"   Arithmetic catches up with memory at about {crossover_users(LLAMA_8B, H100_FP16):.0f} users with short contexts.")
    for n in (100, 1000, 10_000):
        t = prefill_time(LLAMA_8B, H100_FP16, n)
        ops, by = prefill_step(LLAMA_8B, n)
        out["prompt"].append(dict(tokens=n, ms=t * 1e3, intensity=ops / by))
        print(f"   Reading a {n:>6,}-token prompt: {t * 1e3:>6.1f} ms, {ops / by:,.0f} operations for each byte read")
    return out


if __name__ == "__main__":
    r = main()
    r.pop("measured_here")          # depends on the computer, so it is printed but not stored
    (HERE / "results.json").write_text(json.dumps(r, indent=1) + "\n")
