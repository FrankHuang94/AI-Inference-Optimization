"""Pictures for page 1.3. Sizes come from data/models.csv (published configuration files) and labs/kv-cache."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "labs/kv-cache"))
import palette as C
from svgkit import SVG
import chartkit as K
import lab


def notes():
    s = SVG(960, 408, "With a KV cache the model reads each token once", "Without a cache, writing the fourth word means reading all earlier words again. With a cache, only the newest word is read and the rest come from stored keys and values.")
    s.heading("Without notes, the model rereads everything before each new word", "Each row is one step. Blue is arithmetic; aqua is looked up from memory.")
    base = ["Why", "is", "the", "sky", "blue?"]; new = ["Because", "sunlight", "scatters"]
    for x0, t, cached in [(28, "Without a cache", False), (500, "With a KV cache", True)]:
        s.text(x0, 96, t, 16, bold=True)
        for r in range(4):
            words = base + new[:r]; y = 116 + r * 50; w = 50
            for i, _ in enumerate(words):
                fresh = (not cached) or r == 0 or i == len(words) - 1
                s.rect(x0 + i * (w + 3), y, w, 30, C.COMPUTE if fresh else C.TINT[C.MEMORY], "none" if fresh else C.MEMORY, 1.4, 5)
                s.text(x0 + i * (w + 3) + w / 2, y + 19, (base + ["Because", "sunlight", "scatters"])[i], 9.8, "#ffffff" if fresh else C.INK, True, "middle")
        n = sum(5 + r for r in range(4)) if not cached else 5 + 3
        s.box(x0, 322, 421, 44, f"{n} tokens computed for 4 new words", "", C.COMPUTE if not cached else C.MEMORY, size=14, fill="#ffffff")
    s.source("Schematic, December 2026. Words stand in for tokens. The fourth new word comes out of the last row.")
    s.save("svg/kv-notes.svg")


def saved_work():
    d = json.loads((Path(lab.__file__).parent / "results.json").read_text())["toy"]
    fig, ax = K.figure("The longer the answer, the more the cache saves", "Tokens pushed through the model to write an answer after a 20-token prompt", h=4.2, left=.17, bottom=.14, right=.95)
    for i, q in enumerate(d[::-1]):
        ax.barh(i + .19, q["passes_without"], height=.34, color=C.TINT[C.COMPUTE], edgecolor=C.COMPUTE, lw=1); ax.barh(i - .19, q["passes_with"], height=.34, color=C.COMPUTE)
        ax.text(q["passes_without"] + 250, i + .19, f"{q['passes_without']:,} without", va="center", fontsize=10.5); ax.text(q["passes_with"] + 250, i - .19, f"{q['passes_with']:,} with a cache", va="center", fontsize=10.5, fontweight="bold")
    ax.set_yticks(range(3), [f"{q['new_tokens']}-token\nanswer" for q in d[::-1]]); ax.set_xlim(0, 28500); ax.xaxis.set_major_formatter(lambda v, _: f"{v / 1000:.0f}K" if v else "0"); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/kv-saved-work.svg", "Source: labs/kv-cache/lab.py, a two-layer toy model whose output is identical in both runs, December 2026.",
           "Token passes with and without a KV cache", "; ".join(f"{q['new_tokens']} new tokens: {q['passes_without']:,} without, {q['passes_with']:,} with" for q in d))


def sizes():
    m = [r for r in K.rows("models.csv") if r["model_id"] not in ("llama-3.3-70b", "llama-3.1-8b")]
    m.sort(key=lambda r: -float(r["kv_bytes_per_token"]))
    fig, ax = K.figure(f"From Llama 3.1 70B to DeepSeek V4.1 Flash the cache shrank {next(float(r['kv_bytes_per_token']) for r in m if r['name'] == 'Llama 3.1 70B') / float(m[-1]['kv_bytes_per_token']):.0f} times", "KV cache for 100,000 tokens. On this scale each mark is ten times the last", h=5.6, left=.27, bottom=.17, right=.95)
    for i, r in enumerate(m[::-1]):
        v = float(r["kv_bytes_per_token"]) / 1e4
        ax.plot([.03, v], [i, i], color=C.GRID, lw=2, zorder=1); ax.scatter([v], [i], s=110, color=C.MEMORY, zorder=3, edgecolors="white"); ax.text(v * 1.2, i, f"{v:.1f} GB" if v >= 1 else f"{v * 1000:.0f} MB", va="center", fontweight="bold", fontsize=10.5)
    ax.set_yticks(range(len(m)), [f"{r['name']}, {r['released'][:4]}" for r in m[::-1]]); ax.set_xscale("log"); ax.set_xlim(.03, 260); ax.minorticks_off(); ax.set_xticks([.1, 1, 10, 100], ["100 MB", "1 GB", "10 GB", "100 GB"]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/kv-sizes.svg", "Source: data/models.csv, computed from published configuration files, in each maker's own cache format. Growth per token only: Qwen3.5 and Kimi K3.1 also hold a fixed 189 MB and 449 MB for each conversation. Engines may reserve more.",
           "KV cache for a 100,000-token conversation", "; ".join(f"{r['name']}: {float(r['kv_bytes_per_token']) / 1e4:.2f} GB" for r in m))


def worked():
    s = SVG(960, 456, "KV cache of DeepSeek V4.1 Flash, step by step", "One stored entry takes 356 bytes. The model stores 2.5 entries for each token, because only 4 of its 40 layers keep a cache and three of them store one entry for two tokens. That gives 890 bytes per token.")
    s.heading("One full calculation: why DeepSeek V4.1 Flash needs 890 bytes a token", "Settings from the published configuration file and paper, September 2026")
    s.text(28, 94, "Step 1. The size of one entry", 14.5, bold=True)
    for i, (a, b, d) in enumerate([("256 bytes", "512 numbers at 4 bits", 0), ("32 bytes", "a scale for every 16 numbers", 1), ("64 bytes", "a 128-number search key at 4 bits", 2), ("4 bytes", "a scale for every 32 numbers", 3)]):
        x = 28 + i * 176
        s.box(x, 108, 160, 66, a, b, C.MEMORY, size=15, body_size=11.5); s.text(x + 168, 147, "+" if i < 3 else "=", 18, C.INK2, True, "middle")
    s.box(740, 108, 192, 66, "356 bytes", "one entry", C.INK, size=17)
    s.text(28, 208, "Step 2. Entries stored for each token", 14.5, bold=True)
    for i in range(40):
        c = {2: C.MEMORY, 8: C.MEMORY, 14: C.MEMORY, 20: C.MEMORY}.get(i)       # kv_source_layer_ids, counted from zero
        s.rect(28 + i * 17.4, 222, 14, 34, c or C.PANEL, C.MEMORY if c else C.GRID, 1.2, 3)
    s.text(28, 276, "Of 40 layers, only the four colored ones store a lasting cache. Three keep one entry for every two tokens, and the fourth keeps one for every token.", 12, C.INK2, maxw=700)
    s.box(740, 216, 192, 66, "2.5 entries", "3 × ½ + 1", C.INK, size=17)
    s.text(28, 326, "Step 3. Multiply", 14.5, bold=True)
    for x, w, a, b, c in [(28, 200, "2.5 × 356", "entries × bytes", C.INK), (262, 200, "890 bytes", "for each token", C.MEMORY), (496, 200, "89 MB", "for 100,000 tokens", C.MEMORY), (732, 200, "3.3 GB", "the same talk on Llama 70B: 32.8", C.INK)]:
        s.box(x, 340, w, 62, a if a != "3.3 GB" else "368 times less", b if a != "3.3 GB" else "than Llama 3.1 70B (32.8 GB)", c, size=16, body_size=12)
    for x, o in [(245, "="), (479, "→"), (714, "→")]:
        s.text(x, 377, o, 17, C.INK2, True, "middle")
    s.source("Source: DeepSeek-V4.1-Flash configuration file and arXiv 2609.19969 (September 2026); arithmetic checked in tests/test_foundations.py. Leaves out a fixed window of 128 recent tokens in every layer.")
    s.save("svg/kv-worked.svg")


def overflow():
    r = {q["concurrency"]: q for q in K.rows("curves.csv") if q["curve_id"] == "f-cv-v41-h200" and q["gpus"] == "4"}
    ks = ["32", "64", "128"]
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.3)); fig.subplots_adjust(top=.7, bottom=.2, left=.08, right=.97, wspace=.25)
    fig.text(.03, 1 - .32 / 4.3, "Past the edge of memory, one more doubling cut output to a sixth", fontsize=14.5, fontweight="bold", va="center")
    fig.text(.03, 1 - .62 / 4.3, "Coding agents on four H200 chips, DeepSeek V4.1 Flash, vLLM 0.35.0, no overflow storage", fontsize=10.5, color=C.INK2, va="center")
    tot, wait = [float(r[k]["total_tps_per_gpu"]) for k in ks], [float(r[k]["ttft_median_s"]) for k in ks]
    for ax, vals, t, c, f in [(axs[0], tot, "Tokens a second per chip, cached input included", C.COMPUTE, lambda v: f"{v:,.0f}"), (axs[1], wait, "Typical wait for the first token, seconds", C.WAIT, lambda v: f"{v:.1f}" if v < 1 else f"{v:.0f}")]:
        ax.set_title(t, loc="left", fontsize=11, fontweight="bold")
        for i, v in enumerate(vals):
            ax.bar(i, v, width=.55, color=c if i < 2 or c == C.WAIT else C.BAD); ax.text(i, v + max(vals) * .02, f(v), ha="center", fontweight="bold")
        ax.set_xticks(range(3), [f"{k} agents" for k in ks]); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.set_ylim(0, max(vals) * 1.15)
    hit = [r[k]["cache_hit_rate"] for k in ks]
    K.save(fig, "charts/kv-overflow.svg", "Source: InferenceX agent traces, 12 December 2026, in data/curves.csv. Share of input found in the cache: 98%, 96%, then 27%, although 95% was possible with enough memory.",
           "What happens when the cache no longer fits", f"Tokens per second per chip: {tot[0]:,.0f} with 32 agents, {tot[1]:,.0f} with 64 and {tot[2]:,.0f} with 128. Median wait for the first token: {wait[0]}, {wait[1]} and {wait[2]:.0f} seconds.")
    return hit


def responses():
    s = SVG(960, 410, "Seven ways the industry answered the KV cache", "The KV cache at the center, with seven answers: page it, share it, shrink it in the model, compress it, move it, split the work, and price it.")
    s.heading("One data structure, seven answers", "What people built because the cache is large, and where this repo covers it")
    s.box(370, 176, 220, 78, "The KV cache", "large, private to each user, needed at every step", C.MEMORY, size=17)
    items = [(14, 84, "Page it", "small blocks, no waste", "vLLM, 2023. Page 3.1"), (250, 84, "Share it", "one copy of a common opening", "SGLang, 2023. Card 2.3"), (486, 84, "Shrink it in the model", "fewer or smaller numbers", "DeepSeek MLA, 2024. Card 2.2"), (722, 84, "Compress it", "8-bit, then 4-bit", "Card 2.4"),
             (14, 292, "Move it", "to ordinary memory or disk", "Mooncake, LMCache. Card 2.5"), (368, 292, "Split the work", "read on one machine, write on the next", "Splitwise, 2023. Card 2.8"), (722, 292, "Price it", "cached input at 2% to 25% of the price", "Every large API. Case 2.19.5")]
    for x, y, t, b, e in items:
        w = 224
        s.rect(x, y, w, 74, "#ffffff", C.INK2 if t != "Price it" else C.MONEY, 1.5); s.text(x + w / 2, y + 22, t, 14, bold=True, anchor="middle"); s.text(x + w / 2, y + 41, b, 11.5, C.INK2, anchor="middle"); s.text(x + w / 2, y + 59, e, 11.5, C.INK2, anchor="middle")
        cx = x + w / 2; tx = max(384, min(576, cx))
        s.line(tx, 174 if y < 176 else 256, cx, y + 76 if y < 176 else y - 2, C.INK3, 1.5, arrow=True)
    s.source("Schematic. Years are first papers, in data/milestones.csv. Prices from public price lists, 29 December 2026, in data/prices.csv.")
    s.save("svg/kv-responses.svg")


if __name__ == "__main__":
    notes(); saved_work(); sizes(); worked(); overflow(); responses()
