"""What speculation does to the cost of a slow and a fast service tier.

Measured output comes from InferenceX (rows sdp-005 and sdp-006 in data/benchmarks.csv); the GPU price is a public list price
(Baseten B200, data/gpu_prices.csv). This is a model: it assumes the chip is always full at the stated point.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def rows(n):
    with (ROOT / "data" / n).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def run():
    b = {r["benchmark_id"]: r for r in rows("benchmarks.csv")}
    price = next(float(r["usd_per_gpu_hour"]) for r in rows("gpu_prices.csv") if r["provider"] == "Baseten" and r["gpu"].startswith("B200"))
    out = {"gpu_hour_usd": price}
    for name, k in (("slow", "sdp-005"), ("fast", "sdp-006")):
        base = float(b[k]["baseline"].split(":")[-1].split("tok/s")[0].replace(",", ""))
        gain = float(b[k]["gain_x"])
        cost = price / 3600 / base * 1e6
        out[name] = dict(user_tps=float(b[k]["speed_per_user_tps"]), tokens_per_chip_off=base, tokens_per_chip_on=base * gain, gain=gain, usd_per_mtok_off=cost, usd_per_mtok_on=cost / gain)
    out["fast_premium_off"] = out["fast"]["usd_per_mtok_off"] / out["slow"]["usd_per_mtok_off"]
    out["fast_premium_on"] = out["fast"]["usd_per_mtok_on"] / out["slow"]["usd_per_mtok_on"]
    return out


if __name__ == "__main__":
    d = run()
    (ROOT / "data/calc/speculation_cost.json").write_text(json.dumps(d, indent=1) + "\n")
    print(json.dumps(d, indent=1))
