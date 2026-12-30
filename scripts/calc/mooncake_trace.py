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
READING = [(0, 0), (8000, .97), (16000, 2.05), (32000, 4.45), (64000, 10.6), (128000, 27.5)]      # tokens, seconds to read them with nothing stored; FAST paper, figure 14, read from the chart
ROAD = 87e9                               # bytes a second for fetching notes, measured by the authors
K31_GROWS, K31_FIXED = 16_992, 449_372_160      # Kimi K3.1 Pro: bytes for each token, and a table for each stored chat; data/models.csv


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


def reading(n):
    """Seconds to read n tokens, by a straight line between the measured lengths."""
    for (a, x), (b, y) in zip(READING, READING[1:]):
        if n <= b or b == READING[-1][0]:
            return x + (y - x) * (n - a) / (b - a)


def time_saved(rows, tokens=50_000_000):
    """Share of the reading time saved by a store: old text is fetched, and only the rest is read."""
    store, plain, less, cap = OrderedDict(), 0, 0, tokens // 512
    for r in rows:
        k = 0
        for b in r["hash_ids"]:
            if b not in store:
                break
            k += 1
        old = min(k * 512, r["input_length"]); plain += reading(r["input_length"]); less += reading(r["input_length"]) - reading(old) + old * NOTE_BYTES / ROAD
        for b in r["hash_ids"]:
            store[b] = 1; store.move_to_end(b)
        while len(store) > cap:
            store.popitem(last=False)
    return 1 - less / plain


def k31(tokens, chats=1):
    """Bytes of notes that Kimi K3.1 Pro keeps for some chats with so many tokens in all."""
    return tokens * K31_GROWS + chats * K31_FIXED


def recount(folder):
    d = {}
    for name, f in FILES.items():
        r = [json.loads(x) for x in (Path(folder) / f).open()]; n = len(r)
        d[name] = dict(requests=n, input_mean=round(sum(x["input_length"] for x in r) / n), output_mean=round(sum(x["output_length"] for x in r) / n), reuse={str(k): round(reuse(r, k), 3) for k in (ONE_SERVER, 10_000_000, 50_000_000)} | {"no limit": round(reuse(r), 3)})
        d[name]["time_saved"] = round(time_saved(r), 3)
        if name == "chat":
            d[name]["traffic"] = {str(k): round(reuse(r, 16 * ONE_SERVER // k), 3) for k in (1, 2, 4, 8, 16)}      # same pool of 16 servers, k times the requests
    s = [json.loads(x) for x in (Path(folder) / "synthetic_trace.jsonl").open()]; d["public texts"] = dict(requests=len(s), time_saved=round(time_saved(s), 3))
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
    d = json.loads(OUT.read_text()); print("reading time saved:", {k: v["time_saved"] for k, v in d.items()}, "| the paper prints 36%, 53% and 64%")
    for n in (d["chat"]["input_mean"], 128_000):
        print(f"{n:,} tokens: {n * NOTE_BYTES / 1e9:.2f} GB against {k31(n) / 1e9:.2f} GB in Kimi K3.1 Pro, {n * NOTE_BYTES / k31(n):.1f} times smaller; growing part alone {NOTE_BYTES / K31_GROWS:.1f}")
    print("50 million tokens in Kimi K3.1 Pro:", round(50e6 * K31_GROWS / 1e12, 2), "TB, with a table for each average chat", round(k31(50e6, 50e6 / d["chat"]["input_mean"]) / 1e12, 1), "TB")
    new = d["chat"]["requests"] * d["chat"]["input_mean"] * (1 - d["chat"]["reuse"]["no limit"]); print(f"new notes in the hour: {new / 1e6:.0f} million tokens; one store of 3 million is full after {60 * ONE_SERVER / new:.1f} minutes, each of 16 after {16 * 60 * ONE_SERVER / new:.0f}")
    print("50 million tokens of notes:", round(50e6 * NOTE_BYTES / 1e12, 1), "TB; 128,000 tokens:", round(128000 * NOTE_BYTES / 1e9, 1), "GB, at 87 GB/s", round(128000 * NOTE_BYTES / 87e9, 2), "s")
    print("100 billion tokens a day on 2,000 servers:", round(1e11 / 86400 / 2000), "tokens a second for each")
