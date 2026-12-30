"""Page 3.18: what must cross the cable when two chips share one answer, and how long a chip needs to read its own memory.

Way A: one reads, one writes. The notes cross once.
Way B: one does attention, one the experts. A vector crosses in both directions in every layer, for every token.
Way C: one guesses, one checks. Only token numbers cross.
Assumptions of ours: vectors in 16 bits, 4 bytes for a token number, 8 guesses a round of which 4 are accepted.
"""
import csv
import math
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"


def table(name, key):
    with (DATA / name).open(encoding="utf-8") as f:
        return {r[key]: r for r in csv.DictReader(f)}


def ways(model="deepseek-v3", known=96_000, new=4_000, answer=1_000, link_gb_s=50, speed=1_000):
    r = table("models.csv", "model_id")[model]; notes, layers, width = float(r["kv_bytes_per_token"]), int(r["layers"]), int(r["hidden_size"]); hand = 2 * layers
    return {"A_gb": notes * new / 1e9, "A_all_gb": notes * (new + known) / 1e9, "A_ms": notes * new / link_gb_s / 1e6, "A_all_ms": notes * (new + known) / link_gb_s / 1e6,
            "B_gb": hand * 2 * width * answer / 1e9, "B_handovers": hand, "B_us": 1e6 / (hand * speed), "C_kb": (8 + 1) * 4 * answer / 4 / 1e3}


def read_ms(chip):
    r = table("hardware_generations.csv", "hardware_id")[chip]; return float(r["memory_gb"]) / float(r["bandwidth_tb_s"])


def chips_to_hold(chip, model="kimi-k3.1-pro"):
    return math.ceil(float(table("models.csv", "model_id")[model]["weights_gb"]) / float(table("hardware_generations.csv", "hardware_id")[chip]["memory_gb"]))


if __name__ == "__main__":
    print(ways())
    for c in ("nvidia-b200-sxm", "nvidia-rubin", "amd-mi455x", "google-tpu7x-ironwood", "aws-trainium3", "nvidia-groq3-lpu", "cerebras-wse3", "apple-m5-max"):
        print(f"{c}: reads itself in {read_ms(c):.4f} ms, so {1000 / read_ms(c):,.0f} times a second; {chips_to_hold(c):,} hold Kimi K3.1 Pro")
