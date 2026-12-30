"""Case 2.19.3: recount of Moonshot's published traces, and the arithmetic of its famous gains.

The trace files are public (kvcache-ai/Mooncake, folder FAST25-release/traces, commit e1ea5d31). Give their folder to redo the recount:
    python scripts/calc/mooncake_trace.py PATH
Without a path the script prints the stored results, data/calc/mooncake_trace.json. Reuse counts blocks of 512 tokens in one shared store that
drops the least recently used block; a prompt stops at its first missing block.
"""
import json
import sys
from collections import OrderedDict
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "data/calc/mooncake_trace.json"
FILES = {"chat": "conversation_trace.jsonl", "tools": "toolagent_trace.jsonl"}
ONE_SERVER = 3_000_000                    # tokens of notes in one server with 1 TB, 70B shape, 327,680 bytes a token
NOTE_BYTES = 327_680


def reuse(rows, tokens=None):
    store, hit, total, cap = OrderedDict(), 0, 0, tokens // 512 if tokens else None
    for r in rows:
        k = 0
        for b in r["hash_ids"]:
            if b not in store:
                break
            k += 1
        hit += min(k * 512, r["input_length"]); total += r["input_length"]
        for b in r["hash_ids"]:
            store[b] = 1; store.move_to_end(b)
        while cap and len(store) > cap:
            store.popitem(last=False)
    return hit / total


def recount(folder):
    d = {}
    for name, f in FILES.items():
        r = [json.loads(x) for x in (Path(folder) / f).open()]; n = len(r)
        d[name] = dict(requests=n, input_mean=round(sum(x["input_length"] for x in r) / n), output_mean=round(sum(x["output_length"] for x in r) / n), reuse={str(k): round(reuse(r, k), 3) for k in (ONE_SERVER, 10_000_000, 50_000_000)} | {"no limit": round(reuse(r), 3)})
        if name == "chat":
            d[name]["traffic"] = {str(k): round(reuse(r, 16 * ONE_SERVER // k), 3) for k in (1, 2, 4, 8, 16)}      # same pool of 16 servers, k times the requests
    return d


SIMULATED = {16: (1.25, .2, .5), 32: (.6, .2, .5), 64: (.3, .2, .3), 128: (.14, .12, .14)}      # thousand tokens: Mooncake passed, vLLM passed, first step at which vLLM failed; paper, figure 10
IN_TIME = {100: (96.6, 16.1), 200: (99.9, 38.8), 300: (99.9, 62.8), 500: (100, 86.4)}           # percent of chat requests inside a limit in ms; FAST paper, figure 1
READ_AGAIN = {8: (.97, .14), 128: (27.5, 2.33)}                                                   # seconds to read a prompt, without and with 95% in the store

if __name__ == "__main__":
    if len(sys.argv) > 1:
        OUT.write_text(json.dumps(recount(sys.argv[1]), indent=1) + "\n")
    print(OUT.read_text())
    for n, (m, v, f) in SIMULATED.items():
        print(f"{n}K tokens: +{100 * (m / v - 1):.0f}%; if the old engine held until just below the next step, +{100 * (m / f - 1):.0f}%")
    for n, (m, v) in IN_TIME.items():
        print(f"limit {n} ms: +{100 * (m / v - 1):.0f}%")
    print("50 million tokens of notes:", round(50e6 * NOTE_BYTES / 1e12, 1), "TB; 128,000 tokens:", round(128000 * NOTE_BYTES / 1e9, 1), "GB, at 87 GB/s", round(128000 * NOTE_BYTES / 87e9, 2), "s")
    print("100 billion tokens a day on 2,000 servers:", round(1e11 / 86400 / 2000), "tokens a second for each")
