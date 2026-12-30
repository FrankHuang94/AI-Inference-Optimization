"""Sums on page 2.17: where a machine's time goes for one typical request, reading or writing.

Speeds: DeepSeek's live service in February 2025, for each machine of eight H800: reading of text that was not in a cache, and writing at 20 to 22 tokens a second for each user (case study 2). Requests: typical (median) lengths in data/workloads.csv. Newer chips are faster at both, so only the shares matter.
"""
import csv, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import deepseek_day as D

W = {r["workload_id"]: float(r["value"]) for r in csv.DictReader((Path(__file__).parents[2] / "data/workloads.csv").read_text(encoding="utf-8").splitlines()) if r["workload_id"] in ("wl-007", "wl-008", "wl-010", "wl-076", "wl-077", "wl-093", "wl-094", "wl-098", "wl-029", "wl-030", "wl-043")}
READ = D.PREFILL_TPS * (1 - D.HIT / D.IN)
WRITE = D.DECODE_TPS
CASES = [("Chat", W["wl-007"], W["wl-008"], W["wl-010"] / 100), ("Reasoning", W["wl-077"], W["wl-076"], 0), ("Long document", W["wl-093"], W["wl-094"], W["wl-098"] / 100),
         ("Coding agent, no cache", W["wl-029"], W["wl-030"], 0), ("Coding agent, 90% cached", W["wl-029"], W["wl-030"], W["wl-043"] / 100)]


def slices(tokens_in, tokens_out, reused):
    """Milliseconds of one machine: reading, writing."""
    return tokens_in * (1 - reused) / READ * 1000, tokens_out / WRITE * 1000


def gain(case, reading=1.0, writing=1.0):
    """How many times less machine time, if reading or writing gets that many times cheaper."""
    r, w = slices(*case[1:])
    return (r + w) / (r / reading + w / writing)


if __name__ == "__main__":
    print(f"one machine reads {READ:,.0f} new tokens a second and writes {WRITE:,}")
    for c in CASES:
        r, w = slices(*c[1:])
        print(f"{c[0]:<26} in {c[1]:>6,.0f}, out {c[2]:>5,.0f}, reused {c[3]:.0%}: reading {r:7.1f} ms, writing {w:6.1f} ms, reading {r / (r + w):.0%} of the time; twice as fast at writing {gain(c, writing=2):.2f} times, at reading {gain(c, reading=2):.2f}")
    a, b = sum(slices(*CASES[3][1:])), sum(slices(*CASES[4][1:]))
    print(f"the cache alone saves the agent {a / b:.1f} times")
