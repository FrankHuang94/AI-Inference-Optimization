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


def best(setup, speed):
    """(tokens a second for each chip, dollars an hour for each chip, engine): the best public run at this speed by InferenceX's own calculator.

    The calculator draws a curve through the results of a run; between two results the value is an estimate. Kernels by GPT-Ada, which nobody else has, are left out."""
    with (DATA / "calc/mixed_pairs_at_speed.csv").open(encoding="utf-8") as f:
        return max((int(r["tokens_s_per_chip"]), float(r["owning_usd_per_chip_hour"]), r["software"]) for r in csv.DictReader(f) if r["setup"] == setup and float(r["speed_p90"]) == speed and r["public"] == "yes")


PAIR = "B200 reads, SN50 writes"
RIVALS = ["B200 alone", "MI355X servers", "B300 servers", "GB300 rack", "Rubin rack"]


def pair_against(rival, dollar=False):
    """The pair's work divided by the rival's, for each chip or for each dollar of the site's estimate, at the two speeds where the pair was measured."""
    out = []
    for speed, _, _ in points(PAIR):
        (a, x, _), (b, y, _) = best(PAIR, speed), best(rival, speed); out.append(a / b * (y / x if dollar else 1))
    return out


def per_megawatt(result, writer_watts=None):
    """Million tokens a second for each megawatt of measured chip power; with another power for each writing chip if one is given"""
    r = next(p[2] for n in [PAIR] + RIVALS for p in points(n) if p[2]["result_id"] == result); w = float(r["watts_all_chips"])
    if writer_watts:
        w -= int(r["writing_chips"]) * (float(r["watts_per_writing_chip"]) - writer_watts)
    return int(r["tokens_s_per_chip"]) * int(r["chips"]) / w


if __name__ == "__main__":
    for r in RIVALS:
        print(f"pair against {r} ({best(r, 218.3)[2]}, {best(r, 256.4)[2]}): for each chip " + ", ".join(f"{x:.2f}" for x in pair_against(r)) + "; for each dollar " + ", ".join(f"{x:.2f}" for x in pair_against(r, True)))
    print("million tokens a second for each megawatt:", {i: round(per_megawatt(i), 1) for i in ("450097", "448943", "450098", "448945", "450074", "450071")}, "pair with 470 W for each writer:", round(per_megawatt("450097", 470), 1))
    print(ways())
    for c in ("nvidia-b200-sxm", "nvidia-rubin", "amd-mi455x", "google-tpu7x-ironwood", "aws-trainium3", "nvidia-groq3-lpu", "cerebras-wse3", "apple-m5-max"):
        print(f"{c}: reads itself in {read_ms(c):.4f} ms, so {1000 / read_ms(c):,.0f} times a second; {chips_to_hold(c):,} hold Kimi K3.1 Pro")
