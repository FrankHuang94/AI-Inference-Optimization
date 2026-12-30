"""Case 2.19.7: what did each step of the rack-scale results contribute?

Two ladders. The first uses numbers printed by the SGLang project (written tokens for each writing chip). The second reads InferenceX curves
(all chips, all tokens) at one speed for each user, by a straight line between neighboring points; data/curves.csv, rows e07-cv-r1.
"""
import csv
from pathlib import Path

C = [r for r in csv.DictReader((Path(__file__).resolve().parents[2] / "data/curves.csv").open()) if r["curve_id"].startswith("e07-")]
PATH = [("H100, every layer cut over 16 chips", 536, 64, "2025-05-05"), ("H100, split, experts over 72 chips", 2785, 256, "2025-05-05"), ("GB200 rack, same users", 6067, 256, "2025-06-16"), ("GB200 rack, twice the users", 7583, 512, "2025-06-16"), ("Three months of new code", 9087, None, "2025-09-25"), ("4-bit experts, 8-bit cache", 13386, 1408, "2025-09-25")]
# InferenceX's own readings, smoothed between its points, February 2026: H200 server in 8 bits, best B200 server setup in 8 bits, rack in 8 bits, rack in 4 bits, GB300 rack in 4 bits
READ = {45: (271, 491, 3850, 6712, 6951), 50: (259, 467, 3373, 5658, 6670), 60: (235, 407, 1659, 4210, 4616), 75: (176, 272, 333, 920, 1043), 90: (94, 190, 117, 440, 445)}
SPEEDS = tuple(READ)
CREDIT = [("SGLang, servers in 8 bits", 491, 3850), ("SGLang, servers in 4 bits", 1701, 6712), ("TensorRT-LLM, both in 4 bits", 5902, 10450), ("TensorRT-LLM, both also guess ahead", 10854, 12224)]      # at 45 tokens/s; the third row by a straight line between points, rows c210-cv-r1-b200-none and -gb200-none in data/curves.csv


def at(curve, speed):
    p = sorted((float(r["speed_per_user_tps"]), float(r["total_tps_per_gpu"])) for r in C if r["curve_id"] == "e07-cv-" + curve)
    best = [q for q in p if not any(o[0] >= q[0] and o[1] > q[1] for o in p)]
    for (a, x), (b, y) in zip(best, best[1:]):
        if a <= speed <= b:
            return x + (y - x) * (speed - a) / (b - a)
    return None


def rack_step(speed, straight=False):
    """Rack against the best B200 server setup, both in 8 bits, without guessing."""
    if straight:
        return at("r1-gb200-fp8-feb", speed) / max(at("r1-b200-fp8", speed), at("r1-b200-split-fp8", speed))
    return READ[speed][2] / READ[speed][1]


if __name__ == "__main__":
    for (a, x, u, _), (b, y, v, _) in zip(PATH, PATH[1:]):
        print(f"{b}: {y / x:.2f}")
    print("whole path", round(PATH[-1][1] / PATH[0][1], 1), "times the output,", PATH[-1][2] / PATH[0][2], "times the users; from the second row", round(PATH[-1][1] / PATH[1][1], 2))
    for s, v in READ.items():
        print(s, "chip, rack, 4 bits, newer rack:", [round(b / a, 2) for a, b in zip(v, v[1:])], "total", round(v[-1] / v[0], 1), "| rack step by a straight line", round(rack_step(s, True), 2))
    for n, a, b in CREDIT:
        print(n, round(b / a, 2))
    print("vLLM 0.25.1 against 0.20.0 at 30 tokens/s:", [round(at(c, 30) or 0) for c in ("v4-gb200-v020", "v4-gb200-v025")])
    print("three reading kernels, one on top of the other:", round(457.7 / 381.6, 3), round(381.6 / 371.2, 3), round(371.2 / 321.1, 3), "=", round(457.7 / 321.1, 3))
