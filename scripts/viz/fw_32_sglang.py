"""Pictures for deep dive 3.2, SGLang. Data: milestones, benchmarks, data/calc/sglang_*.csv. Code read at v1.0.1."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "calc"), str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import card_charts as CC
import sglang_scheduler as sim
from engine_kit import Stage, bands, borrowed, calc, panels
from svgkit import SVG
from timeline import column_timeline

V = "SGLang v1.0.1, commit 48602b7 (18 December 2026)"


def timeline():
    P, G, X, M = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/sglang-timeline.svg", "A language that became an engine, and an engine that became a company", "Blue: code. Green: adoption. Red: dropped or broken. Orange: money.", "Timeline of SGLang from October 2023 to December 2026.",
                    [("b07-ms-repo23", "First commit, at Stanford and Berkeley", P), ("h-radixattention23", "Paper: keep all notes in one tree", P), ("b07-ms-blog24", "Public launch, as a language", P), ("c319-2-ms-readme24", "Now calls itself a serving framework", P), ("c21-ms-sgl-overlap24", "The chip no longer waits for the processor", P), ("f32-ms-fcfs25", "The paper's queue order is switched off", X),
                     ("h-lmsysep25", "Rebuilds DeepSeek's layout on 96 chips", G), ("f32-ms-slime25", "A training program built on SGLang alone", G), ("h-radixark26", "RadixArk raises $100 million", M), ("f32-ms-lang26", "The language is marked as no longer maintained", X), ("f32-ms-rusttree26", "The tree runs in Rust by default", P), ("f32-ms-cf26", "Cloudflare discloses a leak between customers", X),
                     ("f32-ms-summit26", "A consortium of nine companies", G), ("f32-ms-v1", "Version 1.0", P)], "Source: data/milestones.csv: git history, package index, project and company posts, 2023 to 2026.")


def language():
    r = calc("sglang_codesize.csv"); fig, ax = K.figure("The language shrank from a quarter of the code to almost nothing", "Share of SGLang's Python code that belongs to the original language", h=3.7, left=.05, bottom=.2, right=.97, top=.79)
    for i, q in enumerate(r):
        v = float(q["language_share_pct"]); ax.bar(i, v, width=.55, color=C.INK2); ax.text(i, v + .8, f"{v:g}%", ha="center", fontweight="bold")
    ax.set_xticks(range(len(r)), [f"{q['version'][1:].replace('.post2', '').replace('rc0', '')}\n{q['date'][:7]}" for q in r], fontsize=9.8); ax.set_ylim(0, 33); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/sglang-language.svg", "Source: our count at seven tagged versions, December 2026; data/calc/sglang_codesize.csv. All Python code grew from 10,313 to 2,393,429 lines.", "Share of the language in the code", "; ".join(f"{q['version']}: {q['language_share_pct']}%" for q in r))


def family():
    borrowed("svg/sglang-family.svg", "It borrowed widely, gave kernels back, and says so in the code", "Left: what came in. Right: who took from it. The code itself names its origins", "Ideas and code flowing into and out of SGLang.",
             [("vLLM", "237 files name it as their origin"), ("Guidance and LMQL", "languages for prompts, 2022 and 2023"), ("NanoFlow", "overlapping processor and chip, 2024"), ("DeepSeek", "transfer and balancing of experts, 2025"), ("FastVideo", "192 files, for pictures and video")],
             "SGLang", "one tree of notes for all users",
             [("vLLM", "65 files name SGLang as origin"), ("TensorRT-LLM", "43 files name it as origin"), ("slime, Miles, vime", "programs that train models by trial"), ("SGL-JAX and SGLang-Neuron", "versions for Google and Amazon chips"), ("Shepherd Model Gateway", "grew out of its old router")],
             f"Source: {V}: README and file headers, counted by us; READMEs and posts of the other projects, 2024 to 2026.")


def architecture():
    bands("svg/sglang-architecture.svg", "Every chip has its own planner, and they all decide the same", "What runs when one SGLang server starts on two chips", "Bands: the main process with web server and text to tokens; one scheduler process for each chip with tree, allocator, model runner and kernels; and a process that turns numbers into text.",
          [("Main process", "Python", C.INK, [("Web server", "OpenAI-style requests"), ("Chat template", "and settings"), ("Text to tokens", "and later: streams the answer")], "tokens, sent to the first scheduler", ""),
           ("Scheduler 0", "one process for each chip", C.COMPUTE, [("Endless loop", "choose a step, start it, book the last one"), ("Tree of notes", "in Rust; finds the longest known opening"), ("Allocator", "hands out memory"), ("Runner and kernels", "in the same process")], "the same requests, passed on", ""),
           ("Scheduler 1", "makes the same decisions in step", C.COMPUTE, [("Endless loop", ""), ("Tree of notes", ""), ("Allocator", ""), ("Runner and kernels", "talks to chip 0 in every layer")], "new tokens, from scheduler 0", ""),
           ("Detokenizer", "own process", C.INK, [("Numbers to text", "word by word; sends the text to the main process")])],
          f"Source: {V}: srt/engine.py, managers/scheduler.py, scheduler_components/request_receiver.py. In vLLM one planner sends its plan to all chips.", left=168, gap=40)


def tree():
    s = SVG(960, 420, "A tree of notes that splits where texts part", "Three requests share the store rules. Two of them also share a customer's history. A new request walks down the tree, follows the rules and the history, and stops where its own question differs. There the branch is split.")
    s.heading("Walk down the tree, take what matches, split the branch where it stops", "Each box holds the notes for a stretch of text")
    M, G, N = C.MEMORY, C.GOOD, C.COMPUTE
    for x, y, w, t, b, c in ((28, 176, 190, "Instructions", "2,000 tokens, shared by all", G), (284, 96, 210, "Chat of customer 1", "first part, 600 tokens", G), (560, 72, 180, "rest of the old chat", "300 tokens", M), (560, 142, 180, "a new question", "80 tokens to read", N), (284, 262, 210, "Chat of customer 2", "900 tokens", M)):
        s.box(x, y, w, 56, t, b, c, size=13, body_size=12)
    for a, b, c, d, k in ((220, 204, 282, 124, G), (220, 204, 282, 290, C.WAIT), (496, 124, 558, 100, C.WAIT), (496, 124, 558, 170, N)):
        s.line(a, b, c, d, k, 2.2, arrow=True)
    s.text(772, 96, "stays for others", 12.5, C.INK2); s.text(772, 166, "only this is read", 12.5, C.INK2, True)
    s.path("M527,60 L527,226", C.BAD, 1.8, "5 4"); s.text(527, 244, "split here", 12.5, C.INK2, anchor="middle")
    s.legend([(G, "found: 2,600 tokens"), (N, "new"), (M, "kept for others")], 28, 352)
    s.text(28, 380, "If memory runs short, the tip that nobody holds and that was unused for longest is dropped first.", 13, maxw=900)
    s.source(f"Source: {V}: srt/mem_cache/radix_cache.py lines 748 to 763. The lengths are invented."); s.save("svg/sglang-tree.svg")


def scheduler():
    col = {"used": C.MEMORY, "idle": C.WAIT, "answer": C.GOOD}; F = sim.simulate(13); fr = []
    for f in F:
        cells = [("" if n == "open" else n, col[k]) for k, n in f["cells"]]
        fr.append(({"act": [(f["act"], C.COMPUTE if f["act"] == "reads" else C.GOOD)], "bet": [(f"{100 * f['bet']:.0f}%", C.DRAFT)], "cells": cells, "wait": [(n, C.WAIT) for n in f["waiting"]], "run": [(n, C.INK) for n in f["running"]]}, f["note"]))
    Stage("anim/sglang-scheduler.svg", "Reading first, and a bet on how long the answers will be", "Toy sizes with the default rules: 20 cells of memory. A, B and D begin with the same five tokens", "Flip-book of thirteen scheduler steps in SGLang.",
          {"act": ("This step", 28, 104, 1, 1, 110, 40), "run": ("Running", 28, 178, 4, 1, 34, 34), "wait": ("Waiting", 28, 246, 4, 1, 34, 34), "cells": ("Memory of the chip", 236, 104, 10, 2, 50, 50), "bet": ("Bet: share of the longest answer", 236, 246, 1, 1, 110, 34)}, fr,
          f"Source: simulation in scripts/calc/sglang_scheduler.py, after scheduler.py, prefill_budget.py and schedule_batch.py in {V}.", 400, secs=2.6, legend=[(C.MEMORY, "notes in use"), (C.WAIT, "notes in the tree that nobody uses"), (C.GOOD, "answer being written")])


def readfirst():
    s = SVG(960, 366, "Two ways to share a chip between readers and writers", "In SGLang a step reads or writes, so a new prompt stops all writers. In vLLM every step does both: writers get one token each and readers the rest.")
    s.heading("SGLang stops the writers for a new prompt. vLLM mixes both in every step", "Eight steps while two long prompts arrive. Default settings, simplified")
    for y, head, pat, note in ((92, "SGLang: a step reads or writes", "WWRRWRRW", "Prompts are read sooner. The answers stand still meanwhile."), (212, "vLLM: a step does both", "MMMMMMMM", "The answers never stop. Each prompt takes a little longer.")):
        s.text(28, y, head, 14.5, bold=True)
        for i, p in enumerate(pat):
            x = 28 + i * 113
            if p == "M":
                s.rect(x, y + 12, 107, 20, C.GOOD, r=5); s.rect(x, y + 35, 107, 27, C.COMPUTE if i in (2, 3, 4, 5, 6) else C.SURFACE, C.COMPUTE if i in (2, 3, 4, 5, 6) else C.WAIT, 1.1, 5, "" if i in (2, 3, 4, 5, 6) else "4 3")
            else:
                s.rect(x, y + 12, 107, 50, C.GOOD if p == "W" else C.COMPUTE, r=5); s.text(x + 53, y + 42, "write" if p == "W" else "read", 13, "#ffffff", True, "middle")
        s.text(28, y + 82, note, 13, C.INK2)
    s.legend([(C.COMPUTE, "reading prompts"), (C.GOOD, "writing answers"), ], 28, 322)
    s.source(f"Source: {V}: managers/scheduler.py line 5116; vLLM v0.36.0: v1/core/sched/scheduler.py. Schematic."); s.save("svg/sglang-read-first.svg")


def machines():
    def tp(s, x, y, w):
        for g in range(4):
            s.rect(x + g * w / 4, y, w / 4 - 5, 104, C.TINT[C.COMPUTE], C.COMPUTE, r=6)
            for l in range(4):
                s.rect(x + g * w / 4 + 7, y + 12 + l * 22, w / 4 - 19, 15, C.COMPUTE, r=3)

    def ep(s, x, y, w):
        for g in range(4):
            s.rect(x + g * w / 4, y, w / 4 - 5, 48, C.TINT[C.MEMORY], C.MEMORY, r=6); s.text(x + g * w / 4 + (w / 4 - 5) / 2, y + 29, "copy", 12, anchor="middle")
            s.rect(x + g * w / 4, y + 56, w / 4 - 5, 48, C.COMPUTE, r=6); s.text(x + g * w / 4 + (w / 4 - 5) / 2, y + 85, f"{64 * g + 1}+", 12, "#ffffff", True, "middle")

    def pd(s, x, y, w):
        s.box(x, y, w, 40, "Reader", "", C.COMPUTE, size=13); s.box(x, y + 58, w, 48, "Writer", "reserves room first", C.MEMORY, size=13, body_size=11); s.line(x + w / 2, y + 42, x + w / 2, y + 56, C.NETWORK, 2.4, arrow=True)

    def rt(s, x, y, w):
        s.box(x, y, w, 36, "sgl-router", "", C.NETWORK, size=13)
        for g in range(3):
            s.rect(x + g * w / 3, y + 62, w / 3 - 6, 42, C.TINT[C.INK], C.INK, r=6); s.text(x + g * w / 3 + (w / 3 - 6) / 2, y + 88, "server", 12, anchor="middle"); s.line(x + w / 2, y + 38, x + g * w / 3 + (w / 3 - 6) / 2, y + 60, C.INK2, 1.3, arrow=True)
    panels("svg/sglang-machines.svg", "Four ways to use many chips", "All are off by default: one server, one chip", "Panels: every layer over chips; copies of attention with spread experts; reading apart from writing; whole copies behind a router.",
           [("Cut every layer", "--tp-size", tp, "The model does not fit on one chip, and the chips share a fast link."), ("Copy attention, spread experts", "--attn-dp-size, --ep-size", ep, "Very large expert models with many users."), ("Read apart from writing", "--disaggregation-mode", pd, "Long prompts keep interrupting the answers. The reader pushes its notes over while it still reads."), ("Whole copies", "a separate program, in Rust", rt, "More traffic than one server can take. The router ignores the cache unless told otherwise.")],
           f"Source: {V}: docs/advanced_features, srt/disaggregation; sgl-router 0.1.0, November 2026.", draw_h=112)


def rivals():
    NAME = {"DeepSeek-V4.1-Flash": "DeepSeek V4.1 Flash", "MiniMax-M3.1-Flash": "MiniMax M3.1 Flash", "DeepSeek-V4-Pro": "DeepSeek V4 Pro", "Kimi-K3.1-Pro": "Kimi K3.1 Pro"}; r = calc("sglang_vllm_pairs.csv"); mid = lambda q: float(q["middle_ratio"])
    rows = sorted((q for q in r if q["layout"] == "split"), key=mid, reverse=True) + sorted((q for q in r if q["layout"] != "split"), key=mid, reverse=True); n = sum(q["layout"] == "split" for q in r)
    fig, ax = K.figure("No winner, but a pattern: vLLM on one server, SGLang with the split", "SGLang's output divided by vLLM's on the same chip, at the low, middle and high end of the shared speeds. All 31 pairs", h=9.2, left=.3, bottom=.085, right=.96, top=.905); say = []
    for i, q in enumerate(rows[::-1]):
        v = [float(q[k]) for k in ("low_ratio", "middle_ratio", "high_ratio")]; c = C.COMPUTE if v[1] > 1.05 else C.INK3
        ax.plot([min(v), max(v)], [i, i], color=C.TINT[C.COMPUTE], lw=8, solid_capstyle="round", zorder=1); ax.scatter(v, [i] * 3, s=(26, 95, 26), color=c, zorder=3, edgecolors="white", linewidths=1); ax.text(1.05 if .66 < max(v) < 1.03 else max(v) * 1.08, i, f"{v[1]:.2f}×", va="center", fontweight="bold", fontsize=9.5)
        say.append(f"{q['model']} on {q['chip']}, {q['layout']}: {v[0]}, {v[1]}, {v[2]}")
    ax.axvline(1, color=C.INK2, lw=1.4); ax.axhline(len(rows) - n - .5, color=C.INK3, lw=1.2); ax.set_xscale("log"); ax.set_xlim(.125, 3.4); ax.set_xticks((.25, .5, 1, 2), ("0.25×", "0.5×", "1× equal", "2×")); ax.minorticks_off(); ax.grid(axis="y", visible=False)
    ax.set_yticks(range(len(rows)), [f"{NAME.get(q['model'], q['model'])}, {q['chip'].upper().replace('RTX6000PRO', 'RTX 6000 Pro')}" for q in rows[::-1]], fontsize=9); ax.set_ylim(-.7, len(rows) + .5)
    ax.text(.13, len(rows) - .25, "reading split from writing", fontsize=10, fontweight="bold", color=C.INK2); ax.text(.13, len(rows) - n - 1.25, "one server", fontsize=10, fontweight="bold", color=C.INK2)
    K.save(fig, "charts/sglang-rivals.svg", "Source: InferenceX, recorded coding sessions, September to December 2026; data/calc/sglang_vllm_pairs.csv. Large dot: middle. Read from the curves of InferenceX, for Kimi from our straight lines. Dates and recipes differ inside a pair, so treat gaps under 5% as ties.", "SGLang against vLLM", "; ".join(say))


def training():
    s = SVG(960, 300, "The engine inside a training loop", "A model writes answers in SGLang. A judge scores them. A training program changes the weights. The new weights go back to SGLang without a restart.")
    s.heading("Training by trial: most of the time is spent writing answers", "Why programs that train models contain an inference engine")
    for x, t, b, c in ((28, "1. Write", "SGLang writes thousands of answers", C.COMPUTE), (262, "2. Judge", "a program or a model gives points", C.DRAFT), (496, "3. Learn", "the training program changes the weights", C.INK), (730, "4. Swap", "new weights enter the engine without a restart", C.NETWORK)):
        s.box(x, 92, 202, 84, t, b, c, size=14, body_size=12.5)
        if x > 28:
            s.line(x - 30, 134, x - 3, 134, arrow=True)
    s.path("M831,178 L831,214 L129,214 L129,179", C.NETWORK, 2, arrow=True); s.text(480, 236, "again, thousands of times", 13, C.INK2, anchor="middle")
    s.source(f"Source: {V}: docs on reinforcement learning; READMEs of slime, Miles and AReaL, 2025 and 2026. Schematic."); s.save("svg/sglang-training.svg")


if __name__ == "__main__":
    timeline(); language(); family(); architecture(); tree(); scheduler(); readfirst(); machines(); rivals(); training()
