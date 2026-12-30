"""Sums on page 2.17: where a machine's time goes for an average request, reading or writing.

Speeds: DeepSeek's live service in February 2025, for each machine of eight H800: reading of text that was not in a cache, and writing at 20 to 22 tokens a second for each user (case study 2).
Requests: AVERAGE lengths, because the cost of a fleet follows averages. They stand in the notes of data/workloads.csv (public Alibaba trace) and in row c29-bm-ix-gb200-dep16-32 (agent benchmark of InferenceX).
Text found in a cache is counted as free. No figure for reuse was found for reasoning; none is assumed.
"""
import csv, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import deepseek_day as D

rows = lambda f: csv.DictReader((Path(__file__).parents[2] / "data" / f).read_text(encoding="utf-8").splitlines())
W = {r["workload_id"]: r for r in rows("workloads.csv")}
mean = lambda i: float(re.search(r"mean ([\d,]+)", W[i]["notes"]).group(1).replace(",", ""))
_agent = next(r for r in rows("benchmarks.csv") if r["benchmark_id"] == "c29-bm-ix-gb200-dep16-32")
AGENT_IN, AGENT_OUT = (float(re.search(r"mean about ([\d,]+)", _agent[k]).group(1).replace(",", "")) for k in ("input_tokens", "output_tokens"))
READ = D.PREFILL_TPS * (1 - D.HIT / D.IN)
WRITE = D.DECODE_TPS
CASES = [("Chat", mean("wl-007"), mean("wl-008"), float(W["wl-010"]["value"]) / 100), ("Reasoning", mean("wl-077"), mean("wl-076"), 0), ("Long document", mean("wl-093"), mean("wl-094"), float(W["wl-098"]["value"]) / 100),
         ("Coding agent, no cache", AGENT_IN, AGENT_OUT, 0), ("Coding agent, 90% cached", AGENT_IN, AGENT_OUT, .90), ("Coding agent, 97% cached", AGENT_IN, AGENT_OUT, .97)]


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
        print(f"{c[0]:<26} in {c[1]:>7,.0f}, out {c[2]:>5,.0f}, reused {c[3]:.0%}: reading {r:7.1f} ms, writing {w:6.1f} ms, together {r + w:7.1f}, reading {r / (r + w):.0%}; writing twice as cheap {1 - 1 / gain(c, writing=2):.0%} less")
