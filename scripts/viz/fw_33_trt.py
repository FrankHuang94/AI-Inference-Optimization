"""Pictures for deep dive 3.3, TensorRT-LLM. Data: milestones, data/calc/trt_*.csv. Code read at v1.3.0."""
import statistics
import sys
from collections import defaultdict
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "calc"), str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import trt_scheduler as sim
from engine_kit import Stage, bands, borrowed, calc, releases
from svgkit import SVG
from timeline import column_timeline

V = "TensorRT-LLM v1.3.0, commit c66df86 (16 November 2026)"


def timeline():
    P, G, X = C.COMPUTE, C.GOOD, C.BAD
    column_timeline("svg/trt-timeline.svg", "The compiler in its name is gone", "Blue: code. Green: opened to others. Red: a complaint, something dropped, or a security problem.", "Timeline of TensorRT-LLM from 2016 to 2026.",
                    [("h-tensorrt16", "TensorRT, a compiler for NVIDIA's chips", P), ("h-fastertransformer19", "FasterTransformer, a box of fast kernels", P), ("h-trtllm23", "TensorRT-LLM joins the two", P), ("f33-ms-reuse23", "Reuses notes of earlier requests", P), ("f33-ms-builder24", "Baseten sells relief from the build step", X), ("f33-ms-pytorch25", "A second way, on PyTorch", P),
                     ("f33-ms-open25", "Development moves into the open", G), ("f33-ms-flashinfer25", "Its best kernels also go to rivals", G), ("f33-ms-default25", "Version 1.0: PyTorch is the default", P), ("f33-ms-nim26", "NVIDIA's paid package drops the engine", X), ("f33-ms-removed26", "The compiler path is deleted", X), ("f33-ms-cves26", "Twelve security notices on one day", X), ("f33-ms-licence26", "Version 1.3, read here", P)],
                    "Source: data/milestones.csv: git history, package index, NVIDIA posts and documentation, 2016 to 2026.")


def family():
    borrowed("svg/trt-family.svg", "NVIDIA's own tools went in, and its rivals got the kernels", "Left: what it grew from. Right: who uses its parts", "Ideas flowing into TensorRT-LLM and projects that use its parts.",
             [("FasterTransformer", "NVIDIA's kernels, 2019"), ("TensorRT", "NVIDIA's compiler, 2016"), ("SGLang and NanoFlow", "overlapping processor and chip"), ("DeepSeek", "kernels for expert models"), ("Baseten", "finding repeated text for guesses")],
             "TensorRT-LLM", "time many kernels on the spot",
             [("FlashInfer", "NVIDIA's kernels for everybody"), ("vLLM", "takes them through FlashInfer"), ("SGLang", "default attention on a B200"), ("NVIDIA Dynamo", "one of its engines"), ("Baseten", "both of its engine lines")],
             f"Source: {V}: code and license file; FlashInfer, SGLang and Baseten code, 2023 to 2026.")


def architecture():
    bands("svg/trt-architecture.svg", "Every chip runs the same loop, and the closed part is at the bottom", "One server with the newer cache manager. Every process below the queue exists once for each chip", "Bands: web process; worker with loop, scheduler, cache manager and model runner; open and closed kernels.",
          [("Web process", "Python", C.INK, [("trtllm-serve", "OpenAI-style requests"), ("Text to tokens", "and back"), ("Proxy", "puts requests on a queue")], "tokens", "new tokens"),
           ("Worker", "one process for each chip", C.COMPUTE, [("Endless loop", "all chips make the same plan"), ("Scheduler", "who runs in this step"), ("Cache manager", "blocks in a tree, chip and ordinary memory"), ("Model runner", "PyTorch, replays recorded steps")], "a launch, chosen by rule or by race", ""),
           ("Kernels", "C++ and CUDA", C.MEMORY, [("Open", "504,000 lines with the runtime, Apache 2.0"), ("Closed", "9,330 compiled programs under NVIDIA's own license")])],
          f"Source: {V}: source code and license files, counted by us.", left=150, gap=42)


def race():
    s = SVG(960, 414, "From a compiler to a race", "In 2023 the engine built one file for one chip before it could start. In 2026 it loads the model and lets several programs race on the chip for each kind of step. The fastest is used.")
    s.heading("First a compiler chose the kernels. Now many of them race at every start", "For multiplications and expert layers the engine tries the candidates. Attention mostly follows written rules")
    for y, yr, steps in ((104, "2023", (("Build", "minutes to hours, on the same kind of chip", C.WAIT), ("One file", "for one chip and one size", C.INK), ("Run", "", C.GOOD))), (190, "2026", (("Load", "the model as published", C.INK), ("Race", "each candidate is timed on this chip", C.COMPUTE), ("Record", "the steps that repeat", C.INK), ("Run", "", C.GOOD)))):
        s.text(28, y + 32, yr, 17, bold=True); n = len(steps); w = (830 - (n - 1) * 26) / n
        for i, (h, b, c) in enumerate(steps):
            x = 102 + i * (w + 26); s.box(x, y - 4, w, 64, h, b, c, size=13.5, body_size=12)
            if i:
                s.line(x - 24, y + 28, x - 3, y + 28, arrow=True)
    s.text(28, 288, "One race, for one size of one step", 14, bold=True)
    for i, (n, v, win) in enumerate((("program A, setting 1", 412, False), ("program A, setting 2", 300, False), ("program B, setting 1", 232, True), ("program C", 365, False))):
        x = 28 + (i % 2) * 456; y = 302 + (i // 2) * 30; s.text(x, y + 16, n, 12.5, C.INK2); s.rect(x + 140, y + 2, v * .52, 20, C.GOOD if win else C.WAIT, r=4); s.text(x + 148 + v * .52, y + 17, "fastest, used from now on" if win else "", 12.5, C.INK, True)
    s.source(f"Source: {V}: tensorrt_llm/_torch/autotuner.py lines 1455 to 1504. The times are invented."); s.save("svg/trt-race.svg")


def kernels():
    r = calc("trt_kernels.csv"); fig, ax = K.figure("The number of ready-made programs rose fifty-fold, with a dip on the way", "Compiled programs for single jobs on single chips, in each release", h=4, left=.05, bottom=.16, right=.97, top=.8)
    for i, q in enumerate(r):
        v = int(q["compiled_programs"]); ax.bar(i, v, width=.62, color=C.COMPUTE); ax.text(i, v + 160, f"{v:,}", ha="center", fontweight="bold", fontsize=10)
    ax.set_xticks(range(len(r)), [q["version"][1:] for q in r]); ax.set_ylim(0, 10400); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/trt-kernels.svg", "Source: our count of compiled files at each tag, October 2023 to November 2026; data/calc/trt_kernels.csv. Of the last, 4,819 are for Rubin, 3,144 for B200 and 1,281 for B300.", "Compiled programs by version", "; ".join(f"{q['version']}: {q['compiled_programs']}" for q in r))


def reserve():
    s = SVG(960, 402, "Two promises to a request that has started", "Left: each request keeps the memory for its longest possible answer, so nobody is ever paused, and only two fit. Right: each gets only what it needs now, so four fit, and the last may be paused.")
    s.heading("Keep a table for the longest dinner, or seat everyone and ask the last to wait", "Twenty blocks of memory. Each request has read two blocks and may write up to eight more")
    for x, h, sub, seats, end, c in ((28, "Never pause", "GUARANTEED_NO_EVICT", ((2, 1, 7), (2, 2, 6)), "Two run. Thirteen blocks stand empty, just in case.", C.BAD), (494, "Fill the chip", "MAX_UTILIZATION", ((2, 1, 0), (2, 2, 0), (2, 3, 0), (2, 1, 0)), "Four run. If memory ends, the last to start is paused.", C.GOOD)):
        s.rect(x, 80, 438, 252, C.PANEL); s.text(x + 16, 106, h, 15.5, bold=True); s.text(x + 16, 124, sub, 11.5, C.INK2, mono=True)
        for i, (a, b, k) in enumerate(seats):
            y = 140 + i * 40; s.text(x + 16, y + 19, "ABCD"[i], 14, bold=True)
            for j in range(a + b + k):
                kind = C.MEMORY if j < a else C.GOOD if j < a + b else None; s.rect(x + 42 + j * 37, y, 32, 28, kind or C.SURFACE, C.WAIT if kind is None else "none", 1.1, 5, "" if kind else "4 3")
        s.text(x + 16, 320, end, 12.5, bold=True, maxw=410)
    s.legend([(C.MEMORY, "read"), (C.GOOD, "written"), (C.WAIT, "dashed: kept free for later")], 28, 352)
    s.source(f"Source: {V}: capacityScheduler.cpp lines 281 to 446, scheduler_v2.py lines 201 to 206. Schematic."); s.save("svg/trt-reserve.svg")


def scheduler():
    fr = []; NAME = {"writing": C.GOOD, "waiting": C.WAIT, "suspended": C.BAD, "done": C.INK}
    for f in sim.simulate():
        fr.append(({"mem": [(b, C.MEMORY if s == "used" else C.WAIT) for b, s in f["cells"]], "host": [(b, C.NETWORK) for b in f["host"]], **{n: [("paused" if v == "suspended" else v, NAME[v])] for n, v in f["states"].items()}}, f["note"]))
    Stage("anim/trt-scheduler.svg", "Writers first, twins wait, and the last to start steps aside", "Toy sizes: seven blocks of memory, twelve tokens a step. A and B begin with the same block S1", "Flip-book of ten steps of TensorRT-LLM's newer scheduler.",
          {"A": ("Request A", 28, 104, 1, 1, 110, 38), "B": ("Request B", 156, 104, 1, 1, 110, 38), "C": ("Request C", 284, 104, 1, 1, 110, 38), "mem": ("Memory of the chip", 28, 186, 7, 1, 66, 50), "host": ("Moved to ordinary memory", 560, 186, 3, 1, 66, 50)}, fr,
          f"Source: simulation in scripts/calc/trt_scheduler.py, after scheduler_v2.py in {V}.", 376, secs=2.8, legend=[(C.MEMORY, "in use"), (C.WAIT, "kept, nobody uses it now"), (C.NETWORK, "outside the chip")])


def evidence():
    g = defaultdict(list)
    for q in calc("trt_ratios.csv"):
        g[(q["test"], q["trt_series"], q["rival_series"], q["rival_date"])].append((float(q["speed_per_user"]), float(q["ratio"])))
    pick = [("GLM-5.3, agent traces", "gb300", "sglang", "2026-12-16", "GLM-5.3, coding, GB300, December"), ("Kimi-K2.5, 8k", "gb200", "vllm", "", "Kimi K2.5, GB200"), ("DeepSeek-R1, 8k in, 1k out, one", "b200", "sglang", "", "DeepSeek R1, B200"), ("MiniMax-M3, agent traces, preview", "vr200", "vllm", "", "MiniMax M3, coding, Vera Rubin"), ("gpt-oss-120b, 8k", "b200", "vllm", "", "gpt-oss-120b, long prompts, B200"),
            ("DeepSeek-V4-Pro, 8k in, 1k out, split, MTP", "gb300", "sglang", "", "DeepSeek V4 Pro, GB300"), ("GLM-5.2, agent traces", "gb300", "sglang", "2026-10-20", "GLM-5.2, coding, GB300, November"), ("gpt-oss-120b, 1k", "b200", "vllm", "", "gpt-oss-120b, short prompts, B200"), ("MiniMax-M3, agent traces", "b200", "vllm", "", "MiniMax M3, coding, B200"), ("gpt-oss-120b, 8k", "h200", "vllm", "", "gpt-oss-120b, long prompts, H200"), ("DeepSeek-V4-Pro, agent traces", "gb300", "", "2026-10-23", "DeepSeek V4 Pro, coding, GB300")]
    fig, ax = K.figure("It leads on some models, and loses badly on others", "Work per chip divided by the best open rival's, at every shared speed. Large dot: middle reading", h=6.0, left=.33, bottom=.12, right=.95, top=.83); say = []
    for i, (t, h, rv, d, lab) in enumerate(pick[::-1]):
        k = next(k for k in g if k[0].startswith(t) and k[1].startswith(h) and rv in k[2] and (not d or k[3] == d) and not (t == "MiniMax-M3, agent traces" and "preview" in k[0])); v = [r for _, r in sorted(g[k])]; m = statistics.median(v); c = C.COMPUTE if m >= 1 else C.INK3
        ax.plot([max(min(v), .1), max(v)], [i, i], color=C.TINT[C.COMPUTE], lw=10, solid_capstyle="round", zorder=1); ax.scatter([max(x, .1) for x in v], [i] * len(v), s=26, color=c, zorder=3, edgecolors="white", linewidths=.9); ax.scatter([m], [i], s=130, color=c, zorder=4, edgecolors="white", linewidths=1.2)
        ax.text(max(max(v) * 1.1, 1.07), i, f"{m:.2f}× to {'SGLang' if 'sglang' in k[2] else 'vLLM'}", va="center", fontweight="bold", fontsize=10); say.append(f"{lab}: {min(v)} to {max(v)}, middle {m:.2f}")
    ax.axvline(1, color=C.INK2, lw=1.5); ax.set_xscale("log"); ax.set_xlim(.09, 8); ax.set_xticks((.1, .25, .5, 1, 2), ("0.1× or less", "0.25×", "0.5×", "1×", "2×")); ax.minorticks_off(); ax.grid(axis="y", visible=False); ax.set_yticks(range(len(pick)), [p[-1] for p in pick[::-1]], fontsize=10)
    K.save(fig, "charts/trt-evidence.svg", "Source: InferenceX, May to December 2026; data/calc/trt_ratios.csv. In the last case and for MiniMax M3 on B200 the rival's run is seven weeks newer. Some builds are newer than version 1.3.", "TensorRT-LLM against its rivals", "; ".join(say))


def tempo():
    r = calc("trt_releases.csv")
    releases("charts/trt-tempo.svg", "Three stable versions in 2026, and 45 candidates", "Uploads to Python's package index by year", [(q["year"], int(q["stable"]), int(q["release_candidates"]) + int(q["dev_builds"])) for q in r],
             "Source: package index PyPI, to 30 December 2026; data/calc/trt_releases.csv.", big="stable", small="test versions")


if __name__ == "__main__":
    timeline(); family(); architecture(); race(); kernels(); reserve(); scheduler(); evidence(); tempo()
