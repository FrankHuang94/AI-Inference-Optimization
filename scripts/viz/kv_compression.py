"""Pictures for technique card 2.4. Data: models.csv, benchmarks.csv, milestones.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K
import card_charts as CC
from timeline import column_timeline

sys.path.insert(0, str(K.ROOT / "scripts/calc"))
import kv_formats as F


def before_after():
    s = SVG(960, 372, "Two ways to shrink the notes of a finished model",
            "The cache is drawn as a grid of tokens by numbers. One way keeps every token and stores each number in fewer bits. The other keeps the numbers as they are and throws whole tokens away.")
    s.heading("Keep every token in fewer bits, or keep fewer tokens", "The cache as a grid. Each column is one token, each cell some of its numbers.")
    def grid(x, y, cell, gap, cols, rows, fill, skip=()):
        for c in range(cols):
            for r in range(rows):
                dead = c in skip
                s.rect(x + c * (cell + gap), y + r * (cell + gap), cell, cell, "#ffffff" if dead else fill, C.WAIT if dead else "none", 1, 2, "2 2" if dead else "")
    s.text(28, 100, "Before", 14.5, bold=True); grid(28, 114, 20, 4, 11, 6, C.MEMORY); s.text(28, 280, "16 bits for each number", 13, C.INK2)
    s.text(356, 100, "Fewer bits", 14.5, bold=True); grid(356 + 7, 114 + 7, 9, 15, 11, 6, C.MEMORY); s.text(356, 280, "4 bits for each number, plus a scale", 13, C.INK2); s.text(356, 300, "Every token is still there, a little blurred.", 13, C.INK2)
    s.text(684, 100, "Fewer tokens", 14.5, bold=True); grid(684, 114, 20, 4, 10, 6, C.MEMORY, (2, 3, 5, 6, 7)); s.text(684, 280, "16 bits, half of the tokens", 13, C.INK2); s.text(684, 300, "What was dropped cannot be found again.", 13, C.INK2)
    s.source("Source: schematic, December 2026.")
    s.save("svg/kvc-before-after.svg")


def animation():
    s = SVG(960, 366, "The same memory holds more users as the notes shrink",
            "One block of memory holds four users with 16-bit notes, eight with 8-bit notes and fourteen with 4-bit notes. The 4-bit case falls short of sixteen because each group of numbers also stores a scale.")
    s.heading("Half the bits, twice the users, until the scales start to count", "One chip's memory after the model is loaded. Each box is one user with a long conversation.")
    x0, y0, W, H = 28, 92, 904, 150
    steps = [(16, 4, "16 bits: four users fit."), (8, 8, "8 bits: eight users fit."), (4, 14, "4 bits: fourteen, not sixteen. Each group of numbers also needs its scale.")]
    frames = [(b, k, m, tot) for b, tot, m in steps for k in ([max(1, tot // 2), tot, tot])]

    def draw(i):
        bits, k, msg, tot = frames[i]
        s.rect(x0, y0, W, H, C.PANEL, C.GRID)
        slot = W / {16: 4, 8: 8, 4: 14.2}[bits]
        for j in range(k):
            s.rect(x0 + j * slot + 3, y0 + 6, slot - 6, H - 12, C.MEMORY, r=6)
            if slot > 80:
                s.text(x0 + (j + .5) * slot, y0 + H / 2 + 5, f"user {j + 1}", 13, "#ffffff", True, "middle")
            else:
                s.text(x0 + (j + .5) * slot, y0 + H / 2 + 5, str(j + 1), 13, "#ffffff", True, "middle")
        s.text(28, 276, f"{bits} bits for each number", 18, bold=True); s.text(932, 276, f"{k} users", 18, bold=True, anchor="end")
        s.rect(28, 292, 904, 34, C.PANEL); s.text(42, 314, msg if k == tot else "Filling the memory.", 14)
    s.frames(draw, len(frames), 1.1)
    s.source("Source: schematic, December 2026. The 4-bit case assumes 4.5 bits for each number, with its scale included.")
    s.save("anim/kv-compression-seats.svg")


def timeline():
    P, E, X, O = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/kvc-timeline.svg", "Many ideas, and one that every engine kept: fewer bits", "Blue: paper. Green: engine or production. Red: removed, or a problem admitted.",
                    "Timeline of KV cache compression from FlexGen in March 2023 to December 2026.",
                    [("c24-ms-flexgen4bit23", "FlexGen stores the cache in 4 bits", P), ("c24-ms-h2o23", "H2O drops tokens that got little attention", P), ("c24-ms-streamingllm23", "StreamingLLM keeps the first words and a window", P), ("c24-ms-trt-first23", "TensorRT-LLM ships 8-bit formats", E), ("c24-ms-llamacpp23", "llama.cpp adds smaller cache types", E),
                     ("c24-ms-vllm-fp8-24", "vLLM adds an 8-bit switch", E), ("h-kivi24", "KIVI shows how to reach 2 bits", P), ("c24-ms-snapkv24", "SnapKV drops what the question ignores", P), ("c24-ms-turboquant25", "TurboQuant: rotate, then round", P), ("c24-ms-fp8default25", "vLLM: 8 bits by default for one model", E),
                     ("c24-ms-nvfp4kv25", "NVIDIA proposes its 4-bit format for the cache", P), ("c24-ms-tqstudy26", "vLLM's test: 4 bits fit more, and run slower", X), ("c24-ms-cloudflare26", "Cloudflare reports 8 bits in production", E), ("c22-ms-dsv41-26", "DeepSeek V4.1, trained for a 4-bit cache", E), ("c24-ms-cachegen-out26", "LMCache drops CacheGen from its main package", X)],
                    "Source: data/milestones.csv; papers, tagged code and company posts, 2023 to 2026.")


def branches():
    s = SVG(960, 372, "Five ways to shrink a finished cache, and what became of them", "Five branches: fewer bits, dropping tokens, merging, compressing only while stored, and summarizing the history. Fewer bits is standard. Dropping tokens stayed mostly in papers.")
    s.heading("Five ways to shrink a finished cache, and what became of them", "Search of the engines' code at the pinned versions, December 2026")
    cols = [("Fewer bits", "FlexGen, KIVI, FP8, NVFP4", "In all four main engines", C.GOOD), ("Fewer tokens", "H2O, SnapKV, KVzip", "Two opt-in methods in one engine", C.BAD), ("Merge, low rank", "GEAR", "In none", C.BAD), ("Only while stored", "CacheGen, LMCache", "Optional, for disks and links", C.WAIT), ("Summarize the text", "Done by the application", "Common; breaks reuse", C.WAIT)]
    for i, (t, ex, st, c) in enumerate(cols):
        x = 28 + i * 184; s.rect(x, 82, 168, 40, C.INK, r=8); s.text(x + 84, 107, t, 13, "#ffffff", True, "middle"); s.line(x + 84, 124, x + 84, 140, arrow=True)
        s.box(x, 142, 168, 66, "Examples", ex, C.INK3, size=12.5, body_size=12); s.line(x + 84, 210, x + 84, 226, arrow=True)
        s.rect(x, 228, 168, 78, C.TINT[c], c, 1.8); s.text(x + 84, 256, {C.GOOD: "✓ standard", C.BAD: "✕ mostly papers", C.WAIT: "in use, off by default" if i == 3 else "in use"}[c], 13, bold=True, anchor="middle"); s.text(x + 84, 278, st, 12, C.INK2, anchor="middle", maxw=152)
    s.source("Source: text search of vLLM 0.36.0, SGLang 1.0.1, TensorRT-LLM 1.3, llama.cpp and LMCache; rows c24 in data/framework_features.csv.")
    s.save("svg/kvc-branches.svg")


def insight():
    it = [("16 bits", "16", C.WAIT), ("4 bits, one scale for each token", "4", C.MEMORY), ("2 bits, one scale for each token", "2token", C.BAD), ("2 bits, keys by position, values by token", "2kivi", C.GOOD), ("2 bits, values by position", "2wrong", C.BAD)]
    CC.hbars("charts/kvc-insight.svg", "At 2 bits, how the numbers are grouped decides everything", "Score on a reading test (CoQA). Llama 2 with 13 billion weights", [(n, K.bench("c24-bm-kivi-" + k), c) for n, k, c in it], "Source: KIVI (arXiv 2402.02750, February 2024), table 1, grade B.", fmt="{:.1f}", left=.37)


def users():
    v = [(f, F.users(f)) for f in F.FORMATS if not f.startswith("TurboQuant")]; ideal = {"16-bit": 1, "FP8": 2, "NVFP4": 4, "KIVI 2-bit": 8}
    fig, ax = K.figure("Half the bits is not half the bytes, because scales take room", "Conversations of 10,000 tokens that fit beside Llama 3.3 70B on four H100 chips", h=4.2, left=.09, bottom=.17, right=.96, top=.76)
    for i, (f, n) in enumerate(v):
        w = int((F.CHIPS * F.CHIP_GB * F.SHARE - F.WEIGHTS_GB) * 1e9 * ideal[f] // (F.token_bytes("16-bit") * 10_000)); ax.bar(i, w, width=.6, color="white", edgecolor=C.WAIT, lw=1.4, ls=(0, (4, 3))); ax.bar(i, n, width=.6, color=C.MEMORY); ax.text(i, n / 2, str(n), ha="center", va="center", color="white", fontweight="bold", fontsize=13)
        if w - n > 9:
            ax.text(i, w + 6, f"{w} without scales", ha="center", fontsize=10, color=C.INK2)
    ax.set_xticks(range(4), ["16 bits", "8 bits (FP8)", "4 bits (NVFP4)", "2 bits (KIVI)"]); ax.set_ylim(0, 410); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/kvc-users.svg", "Source: scripts/calc/kv_formats.py, December 2026: 92% of four 80 GB chips less 141.1 GB of weights. An upper bound; working memory is ignored.", "Conversations that fit by number format", "; ".join(f"{f}: {n}" for f, n in v))


def trade():
    cap = [("8 bits\nFP8", K.bench("c24-bm-cap-fp8", "gain_x"), 1.0), ("4 bits\nTurboQuant", K.bench("c24-bm-cap-tq4", "gain_x"), K.bench("c24-bm-vllm-tq4-l70", "gain_x")), ("3 bits\nTurboQuant", K.bench("c24-bm-cap-tq3", "gain_x"), K.bench("c24-bm-vllm-tq3-l70", "gain_x"))]
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.0)); fig.subplots_adjust(top=.68, bottom=.2, left=.06, right=.97, wspace=.14)
    fig.text(.03, 1 - .32 / 4, "Fewer bits hold more users. Below 8 bits this engine also got slower", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 4, "Against a 16-bit cache. Llama 3.3 70B on four H100 chips, vLLM", fontsize=10.5, color=C.INK2, va="center")
    for ax, t, k, top in ((axs[0], "Room for tokens", 1, 5.2), (axs[1], "Speed at a fixed load", 2, 1.3)):
        ax.set_title(t, loc="left", fontsize=11, fontweight="bold")
        for i, q in enumerate(cap):
            c = C.MEMORY if k == 1 else C.BAD if q[k] < 1 else C.COMPUTE; ax.bar(i, q[k], width=.56, color=c); ax.text(i, q[k] + top * .02, f"{q[k]:.1f}×" if k == 1 else f"{q[k]:.2f}×", ha="center", fontweight="bold")
        ax.axhline(1, color=C.INK2, lw=1.3, ls=(0, (6, 4))); ax.set_xticks(range(3), [q[0] for q in cap]); ax.set_ylim(0, top); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/kvc-trade.svg", "Source: vLLM and Red Hat, 11 May 2026: capacity and average throughput of three text lengths, 200 prompts. The study calls FP8 about equal in speed to 16 bits.", "Capacity and speed by cache format", "; ".join(f"{q[0].replace(chr(10), ', ')}: {q[1]:.1f} times the room, {q[2]:.2f} times the speed" for q in cap))


def dropping():
    it = [("Nothing dropped", "full", C.WAIT), ("KVzip, which reads the text again", "kvzip", C.GOOD), ("SnapKV, when it knows the question", "snapaware", C.GOOD), ("SnapKV, when it does not", "snapblind", C.BAD), ("H2O style", "h2o", C.BAD), ("At random", "random", C.BAD)]
    CC.hbars("charts/kvc-dropping.svg", "Dropping notes fails, unless it knows the question or reads the text again", "Share of questions answered correctly on a long-text test. Llama 3.1 8B, half of the tokens dropped", [(n, K.bench("c24-bm-drop-" + k), c) for n, k, c in it],
             "Source: NVIDIA's KVPress leaderboard (RULER, 4,096 tokens), read 30 December 2026, grade B.", fmt="{:g}%", left=.35)


def easy_hard():
    it = [("Easy\nGSM8K", "gsm"), ("Hard\nGPQA Diamond", "gpqa"), ("Hard\nAIME 2025", "aime")]
    fig, ax = K.figure("An easy test hides the damage that a hard one shows", "Share of answers that are correct. GPT-OSS-120B with a 16-bit and a 4-bit cache", h=4.2, left=.08, bottom=.19, right=.96, top=.76)
    for i, (n, k) in enumerate(it):
        a, b = K.bench(f"c24-bm-sgl-{k}-16"), K.bench(f"c24-bm-sgl-{k}-4")
        ax.bar(i - .2, a, width=.37, color=C.WAIT); ax.bar(i + .2, b, width=.37, color=C.MEMORY); ax.text(i - .2, a + 1.5, f"{a:g}%", ha="center", fontsize=10.5); ax.text(i + .2, b + 1.5, f"{b:g}%", ha="center", fontsize=10.5, fontweight="bold")
    ax.set_xticks(range(3), [q[0] for q in it]); ax.set_ylim(0, 106); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.WAIT, "16-bit cache"), (C.MEMORY, "4-bit cache"))], loc="upper left", bbox_to_anchor=(.02, .855), ncols=2, fontsize=10)
    K.save(fig, "charts/kvc-easy-hard.svg", "Source: SGLang's own documentation (tests of 2025 for an early 4-bit format), grade D: chip not stated. One model and one format.", "Scores with 16-bit and 4-bit caches", "; ".join(f"{n.replace(chr(10), ' ')}: {K.bench(f'c24-bm-sgl-{k}-16'):g}% and {K.bench(f'c24-bm-sgl-{k}-4'):g}%" for n, k in it))


def cloudflare():
    n = [1, 8, 16, 32, 64]; a = [K.bench(f"c24-bm-cf-16bit-{k:02d}") for k in n[:4]]; b = [K.bench(f"c24-bm-cf-fp8-{k:02d}") for k in n]
    fig, ax = K.figure("Slightly slower at every load, and able to go twice as far", "Tokens a second. Kimi K2.6 on NVIDIA H200 chips", h=4.5, left=.1, bottom=.18, right=.95)
    ax.plot(n[:4], a, color=C.INK2, marker="o", ms=8, mec="white", mew=1.4, ls=(0, (5, 2))); ax.plot(n, b, color=C.MEMORY, marker="o", ms=8, mec="white", mew=1.4)
    ax.text(31, a[-1] + 95, f"16 bits: {a[-1]:,.0f}, then memory is full", ha="right", fontsize=10.5, fontweight="bold"); ax.text(62.5, b[-1] + 70, f"8 bits: {b[-1]:,.0f}", ha="right", fontsize=10.5, fontweight="bold")
    ax.set_xlim(0, 66); ax.set_ylim(0, 2500); ax.set_xticks(n); ax.set_xlabel("Requests served at once"); ax.set_yticks([0, 1000, 2000], ["0", "1,000", "2,000"])
    K.save(fig, "charts/kvc-cloudflare.svg", "Source: Cloudflare, 3 August 2026, grade D: number of chips, engine version and text lengths not stated. Rows c24-bm-cf in data/benchmarks.csv.", "Throughput with 16-bit and 8-bit caches", "16 bits: " + ", ".join(f"{x:,.0f} at {k}" for k, x in zip(n, a)) + ". 8 bits: " + ", ".join(f"{x:,.0f} at {k}" for k, x in zip(n, b)))


def evidence():
    CC.evidence("charts/kvc-evidence.svg", "8 bits is worth 2.6 times when memory is short. 4 bits can cost speed", "Work done against the stated baseline, on a scale that multiplies. Letter is the evidence grade. Red: slower.",
                [("", [("c24-bm-vllm-fp8-l70-burst", "8 bits, burst of 300 requests"), ("c24-bm-cf-kimi-peak", "8 bits, Cloudflare's peak"), ("c24-bm-vllm-fp8-l8-c8", "8 bits, long prompts, 8 requests"), ("c24-bm-cf-kimi-sameload", "8 bits, Cloudflare at equal load")]),
                 ("", [("c24-bm-amd-tq4-agents", "4 bits against 8, agents on AMD chips"), ("c24-bm-rethink-kivi4", "4 bits, KIVI, four chips"), ("c24-bm-vllm-tq4-l70-burst", "4 bits, TurboQuant, same burst of 300"), ("c24-bm-vllm-tq4-l70", "4 bits, TurboQuant, 200 requests"), ("c24-bm-vllm-tq3-l70", "3 bits, TurboQuant, 200 requests")])],
                "Source: data/benchmarks.csv, 2025 and 2026. Baselines differ; conditions are in the table on the page.", left=.36, log=True)


def adoption():
    CC.adoption("charts/kvc-adoption.svg", "In server engines, 8 bits took seven months and 4 bits almost three years", "Months after FlexGen, the first paper with a 4-bit cache, of 13 March 2023",
                [("c24-ms-flexgen4bit23", "Paper (FlexGen)"), ("c24-ms-trt-first23", "8 bits in\nTensorRT-LLM"), ("c24-ms-vllm-fp8-24", "8 bits in vLLM"), ("c24-ms-sgl-fp4-25", "4 bits in\nSGLang"), ("c24-ms-vllm020-26", "4 bits in vLLM")], "Source: data/milestones.csv: paper and tagged code, 2023 to 2026. llama.cpp, for local use, had smaller formats from month 9.")


if __name__ == "__main__":
    before_after(); animation(); timeline(); branches(); insight(); users(); trade(); dropping(); easy_hard(); cloudflare(); evidence(); adoption()
