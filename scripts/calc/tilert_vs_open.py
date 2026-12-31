"""Comparison 4.5.4: TileRT (closed, on the writing chips; vLLM on the reading ones) against the open engines on one GB300 rack, DeepSeek V4.1 Flash, December 2026.

    python scripts/calc/tilert_vs_open.py            # prints the table data/calc/tilert_vs_open.csv
    python scripts/calc/tilert_vs_open.py --fetch    # reads InferenceX again and writes it (needs the network)

At equal speed the value of each side is that of InferenceX's own calculator, as on pages 3.14, 3.18 and 4.5.3. It draws a curve through the results of a run; between two results the value is an estimate.
Real results of TileRT: 229, 325, 465, 552 and 602 tokens a second for nine of ten users. SGLang with the split: 125, 135, 159, 216, 353 and 442.
Above 442 only vLLM's real results without the split are compared (rows "vLLM without the split"), with TileRT's value on a straight line between two of its results.
"""
import csv
import json
import sys
import urllib.request
from pathlib import Path

FILE = Path(__file__).resolve().parents[2] / "data/calc/tilert_vs_open.csv"
SPEEDS = (230, 250, 300, 350, 400, 442)
URL = "https://inferencex.semianalysis.com/api/v1/views/calculator?model=DeepSeek-V4.1-Flash&scenario=agentic&precisions=fp4&gpus=gb300&percentile=p90&target={}"
KEYS = {"tilert": "gb300_dynamo-tilert", "sglang": "gb300_dynamo-sglang", "vllm": "gb300_dynamo-vllm"}


def rows():
    with FILE.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def fetch():
    old = [r for r in rows() if r["like_runs"] != "yes"]; out = []
    for s in SPEEDS:
        with urllib.request.urlopen(urllib.request.Request(URL.format(s), headers={"User-Agent": "research-script"}), timeout=60) as f:
            v = {h["hwKey"]: h for h in json.load(f)["hardware"]}
        if any(v[k].get("clamped") for k in KEYS.values()):
            raise SystemExit(f"{s}: outside the results of one side")
        t, g, l = (round(v[KEYS[k]]["value"]) for k in ("tilert", "sglang", "vllm"))
        out.append(dict(tokens_s_user_p90=s, tilert_total_tokens_s_chip=t, sglang_total_tokens_s_chip=g, vllm_total_tokens_s_chip=l, tilert_to_sglang=f"{t / g:.2f}", tilert_to_vllm=f"{t / l:.2f}", like_runs="yes", source_url=URL.format(s), read="2026-12-31"))
    with FILE.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(out[0]), lineterminator="\n"); w.writeheader(); w.writerows(out + old)


if __name__ == "__main__":
    if "--fetch" in sys.argv:
        fetch()
    for r in rows():
        print(r["tokens_s_user_p90"], "TileRT", r["tilert_total_tokens_s_chip"], "| to SGLang", r["tilert_to_sglang"] or "-", "| to vLLM", r["tilert_to_vllm"], "|", r["like_runs"])
