"""Page 3.18: what must cross the cable when two chips share one answer, how long a chip needs to read its own memory, and how a tested pair compares at equal speed.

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


def points(setup):
    """Public results of one setup on InferenceX, sorted by the speed that nine of ten users reach."""
    with (DATA / "calc/mixed_pairs.csv").open(encoding="utf-8") as f:
        return sorted(((float(r["speed_p90"]), int(r["tokens_s_per_chip"]), r) for r in csv.DictReader(f) if r["setup"] == setup), key=lambda p: p[:2])


def at_speed(setup, speed):
    """Tokens a second for each chip at this speed, on a straight line between the two nearest public points."""
    p = points(setup)
    for (x0, y0, _), (x1, y1, _) in zip(p, p[1:]):
        if x0 <= speed <= x1:
            return y0 + (y1 - y0) * (speed - x0) / (x1 - x0)
    raise ValueError(f"{setup}: no points on both sides of {speed}")


PAIR = "B200 reads, SN50 writes"
RIVALS = ["B200 alone", "MI355X servers", "B300 servers", "GB300 rack", "Rubin rack"]


def pair_against(rival):
    """The pair's work for each chip divided by the rival's, at the two speeds where the pair was measured."""
    return [work / at_speed(rival, speed) for speed, work, _ in points(PAIR)]


if __name__ == "__main__":
    for r in RIVALS:
        print(f"pair against {r}: " + ", ".join(f"{speed:.0f} tokens/s {x:.2f}" for (speed, _, _), x in zip(points(PAIR), pair_against(r))))
    print(ways())
    for c in ("nvidia-b200-sxm", "nvidia-rubin", "amd-mi455x", "google-tpu7x-ironwood", "aws-trainium3", "nvidia-groq3-lpu", "cerebras-wse3", "apple-m5-max"):
        print(f"{c}: reads itself in {read_ms(c):.4f} ms, so {1000 / read_ms(c):,.0f} times a second; {chips_to_hold(c):,} hold Kimi K3.1 Pro")
