"""Pictures for technique card 2.1. Data: benchmarks.csv, milestones.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K
import card_charts as CC
from timeline import column_timeline


def before_after():
    s = SVG(960, 400, "Attention as separate steps and as one fused program",
            "Before: four separate programs each read their input from slow memory and write a large table back. After: one program works tile by tile inside fast on-chip memory, and reads and writes slow memory once.")
    s.heading("Almost the same arithmetic, far fewer trips to slow memory", "One attention step for a prompt, drawn two ways")
    s.text(28, 96, "Before: four small programs, each hands a big table to the next through slow memory", 14, bold=True)
    for i, (t, b) in enumerate([("Multiply", "compare all pairs"), ("Mask", "hide later tokens"), ("Softmax", "turn scores into shares"), ("Multiply", "mix the values")]):
        x = 28 + i * 232
        s.box(x, 108, 190, 52, t, b, C.COMPUTE, size=13.5, body_size=12)
        if i < 3:
            s.path(f"M{x + 150},162 L{x + 150},182", C.MEMORY, 2.2, arrow=True); s.path(f"M{x + 262},184 L{x + 262},164", C.MEMORY, 2.2, arrow=True)
    s.rect(28, 184, 886, 26, C.TINT[C.MEMORY], C.MEMORY); s.text(471, 202, "slow memory (HBM): the full table of scores is written and read again at each arrow", 12.5, anchor="middle")
    s.text(28, 248, "After: one fused program (the idea of FlashAttention)", 14, bold=True)
    s.box(260, 260, 422, 62, "One program, tile by tile", "each small tile stays in fast on-chip memory until it is finished", C.COMPUTE, size=14, body_size=12.5)
    s.path("M200,338 C200,291 230,291 257,291", C.MEMORY, 2.2, arrow=True); s.path("M684,291 C720,291 742,300 742,336", C.MEMORY, 2.2, arrow=True)
    s.text(150, 300, "read once", 12.5, C.INK2, anchor="middle"); s.text(800, 300, "write once", 12.5, C.INK2, anchor="middle")
    s.rect(28, 338, 886, 26, C.TINT[C.MEMORY], C.MEMORY); s.text(471, 356, "slow memory (HBM): the full table of scores is never stored", 12.5, anchor="middle")
    s.source("Source: schematic of the method in Dao et al. (arXiv 2205.14135, 27 May 2022).")
    s.save("svg/kern-before-after.svg")


def animation():
    n, L, R = 8, 1.0, 1.0                                     # eight small programs; each takes 1 unit to launch and 1 to run
    total_a, total_b = n * (L + R), L + n * R
    s = SVG(960, 372, "Launching programs one by one, or replaying a recorded list",
            "Top: the processor launches eight small programs one at a time and the chip waits between them. Bottom: the processor sends one recorded list, and the chip runs the eight programs back to back. The bottom row finishes after 9 units, the top after 16.")
    s.heading("The chip waits for instructions, unless it gets the whole list at once", "Eight small programs. Launching one is drawn as long as running it. Illustrative.")
    x0, u = 150, 47.5

    def draw(i):
        t = min(i, total_a)
        for y, name, sub in ((86, "One by one", ""), (206, "Recorded list", "")):
            s.text(28, y + 4, name, 14.5, bold=True); s.text(28, y + 32, "processor", 12.5, C.INK2); s.text(28, y + 66, "chip", 12.5, C.INK2)
            for q in (y + 16, y + 50):
                s.rect(x0, q, total_a * u, 24, C.PANEL, r=4)
        for j in range(n):
            a = j * (L + R)
            if t > a:
                s.rect(x0 + a * u, 102, min(L, t - a) * u - 1, 24, C.INK3, r=3); s.rect(x0 + a * u, 136, min(L, t - a) * u - 1, 24, C.TINT[C.WAIT], C.WAIT, 1, 3)
            if t > a + L:
                s.rect(x0 + (a + L) * u, 136, min(R, t - a - L) * u - 1, 24, C.COMPUTE, r=3); s.text(x0 + (a + L + .5) * u, 153, str(j + 1), 12.5, "#ffffff", True, "middle")
        if t > 0:
            s.rect(x0, 222, min(L, t) * u - 1, 24, C.INK3, r=3); s.rect(x0, 256, min(L, t) * u - 1, 24, C.TINT[C.WAIT], C.WAIT, 1, 3)
        for j in range(n):
            if t > L + j:
                s.rect(x0 + (L + j) * u, 256, u - 1, 24, C.COMPUTE, r=3); s.text(x0 + (L + j + .5) * u, 273, str(j + 1), 12.5, "#ffffff", True, "middle")
        if t >= total_b:
            s.text(x0 + total_b * u + 12, 273, "✓ done after 9", 13, C.INK, True)
        if t >= total_a:
            s.text(x0 + total_a * u, 180, "✓ done after 16", 13, C.INK, True, "end")
        s.path(f"M{x0 + t * u:.1f},96 L{x0 + t * u:.1f},168 M{x0 + min(t, total_b) * u:.1f},216 L{x0 + min(t, total_b) * u:.1f},288", C.INK, 1.2, "3 3")
    s.frames(draw, 19, .6)
    s.legend([(C.INK3, "launching"), (C.WAIT, "chip waits"), (C.COMPUTE, "chip computes")], x0, 316)
    s.source("Source: schematic of CUDA graphs as described in NVIDIA's and vLLM's documentation, December 2026. Times are illustrative.")
    s.save("anim/kernel-launch.svg")


def timeline():
    P, E, X = C.COMPUTE, C.GOOD, C.BAD
    column_timeline("svg/kern-timeline.svg", "Compilers came first, hand-written kernels won, and the two are meeting again", "Blue: technical step. Green: released code or production use. Red: dropped.",
                    "Timeline of kernels and compilers from TensorRT in 2016 to December 2026.",
                    [("h-tensorrt16", "NVIDIA announces TensorRT: compile a model for one chip", P), ("c21-ms-tvm18", "TVM: one compiler for many tools and chips", P), ("h-fastertransformer19", "FasterTransformer: kernels written by hand", E), ("c21-ms-cudagraphs19", "NVIDIA explains recorded launches (CUDA graphs)", P),
                     ("c21-ms-fmha21", "NVIDIA fuses all of attention into one kernel, for short texts", E), ("h-flashattention22", "FlashAttention: tiles that never leave the chip", P), ("h-torchcompile23", "PyTorch 2.0 ships torch.compile and FlashAttention", E), ("c21-ms-flashdecoding23", "Its authors: writing needs a different design", P),
                     ("c21-ms-vllm-graphs23", "vLLM records launches by default", E), ("c21-ms-nanoflow24", "NanoFlow: plan the next step while the chip works", P), ("c21-ms-sgl-overlap24", "SGLang does so by default", E), ("c21-ms-vllm-v1compile25", "vLLM rebuilds its engine around torch.compile", E),
                     ("c21-ms-fa4-26", "FlashAttention-4 for Blackwell chips", P), ("c21-ms-breakable26", "SGLang records launches without a compiler", E), ("c21-ms-tlx26", "Meta's compiler language matches FlashAttention-4", P), ("c21-ms-sgl-retire26", "SGLang drops the compiler for prompts", X), ("h-trtremoved26", "TensorRT-LLM removes TensorRT", X), ("c21-ms-vllm-stop26", "vLLM stops work on its compiler path", X)],
                    "Source: data/milestones.csv; papers, release notes and tagged code, 2016 to 2026.")


def insight():
    fig, axs = K.plt.subplots(1, 3, figsize=(9.6, 4.0)); fig.subplots_adjust(top=.68, bottom=.2, left=.05, right=.97, wspace=.25)
    fig.text(.03, 1 - .32 / 4, "More arithmetic, a ninth of the memory traffic, a sixth of the time", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 4, "The same attention step, standard and FlashAttention. GPT-2 medium on one A100, a training pass", fontsize=10.5, color=C.INK2, va="center")
    for ax, (t, k, u, c) in zip(axs, [("Arithmetic", "ops", " billion", C.COMPUTE), ("Memory read and written", "data", " GB", C.MEMORY), ("Time", "time", " ms", C.INK2)]):
        a, b = K.bench(f"c21-bm-fa1-{k}-std"), K.bench(f"c21-bm-fa1-{k}-flash"); ax.set_title(t, loc="left", fontsize=11.5, fontweight="bold")
        for i, (n, v, f) in enumerate([("standard", a, C.WAIT), ("FlashAttention", b, c)]):
            ax.bar(i, v, width=.6, color=f); ax.text(i, v + max(a, b) * .03, f"{v:g}{u}", ha="center", fontweight="bold", fontsize=10.5)
        ax.set_xticks([0, 1], ["standard", "FlashAttention"]); ax.set_yticks([]); ax.set_ylim(0, max(a, b) * 1.2); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/kern-flashattention.svg", "Source: Dao et al., version 2 (June 2022), Figure 2: 1,024 tokens, 64 texts at a time, forward and backward pass. Rows c21-bm-fa1 in data/benchmarks.csv.", "Arithmetic, memory traffic and time with and without FlashAttention",
           "Arithmetic rises from 66.6 to 75.2 billion operations. Memory traffic falls from 40.3 to 4.4 gigabytes. Time falls from 41.7 to 7.3 milliseconds.")


def fixed_saving():
    import numpy as np
    pts = [("c21-bm-graph-h100-b1", "H100, 1 user", 1, .012, "left"), ("c21-bm-graph-h100-b4-2k", "H100, 4 users, 2K tokens each", 1, .012, "left"), ("c21-bm-graph-h100-b4-4k", "4K", -1, -.028, "right"), ("c21-bm-graph-h100-b4-8k", "8K", 1, .012, "left"), ("c21-bm-graph-h100-b4", "16K", 0, .016, "center"), ("c21-bm-graph-l4-b1", "L4, a slower chip, 1 user", 1, -.03, "right")]
    fig, ax = K.figure("Recording launches saves 1.6 to 3 ms, so it matters most on fast steps", "Gain from replaying a recorded list, against the length of a step before the change", h=4.8, bottom=.18, left=.1, right=.95)
    x = np.linspace(9, 70, 200); s = 1.9
    ax.plot(x, x / (x - s), color=C.COMPUTE, lw=1.8, ls=(0, (5, 3))); ax.text(9.6, 1.33, f"line: {s:g} ms saved\non each step", fontsize=10, color=C.INK2, va="top")
    for i, n, dx, dy, ha in pts:
        g = K.bench(i, "gain_x"); v = K.bench(i) * g
        ax.plot([v], [g], "o", ms=10, color=C.COMPUTE, mec="white", mew=1.6); ax.text(v + dx, g + dy, f"{n}: {g:.2f}×", fontsize=10, ha=ha, fontweight="bold")
    ax.set_xlim(8, 70); ax.set_ylim(.98, 1.36); ax.set_xlabel("Milliseconds for each step, launched one by one"); ax.set_yticks([1, 1.1, 1.2, 1.3], ["1.0×", "1.1×", "1.2×", "1.3×"])
    K.save(fig, "charts/kern-fixed-saving.svg", "Source: arXiv 2605.30571 (May 2026), section 5 and tables 3 and 4: Qwen 2.5 7B, PyTorch, BF16, grade B. Line: step ÷ (step − 1.9 ms), the typical saving with four users.", "Gain from recorded launches against step time",
           "1.26 times on an H100 with one user; 1.11, 1.09, 1.06 and 1.04 with four users and texts of 2K, 4K, 8K and 16K tokens; 1.03 on the slower L4.")


def ladder():
    it = [("Compiler-made kernels", "c21-bm-tk-compile"), ("+ recorded launches", "c21-bm-tk-graphs"), ("+ kernels overlap", "c21-bm-tk-pdl"), ("One hand-built kernel for\nthe whole model", "c21-bm-tk-megakernel")]
    CC.hbars("charts/kern-ladder.svg", "Most of a hand-built kernel's lead came from launching, not from arithmetic", "Tokens a second for one user. Llama 1B on one H100", [(n, K.bench(i), C.TINT[C.COMPUTE] if k == 3 else C.COMPUTE) for k, (n, i) in enumerate(it)],
             "Source: Together AI, 16 November 2026, grade D: engine version and text lengths not stated. Rows c21-bm-tk in data/benchmarks.csv.", fmt="{:,.0f}", left=.27, h=3.9)


def evidence():
    CC.evidence("charts/kern-evidence.svg", "Large gains against nothing, small gains against a good rival, and real losses", "Gain in speed over the stated baseline, on a scale that multiplies. Letter is the evidence grade. Red: slower.",
                [("", [("c21-bm-marin-eager", "vLLM, recording and compiling on against off"), ("c21-bm-fa1-io", "FlashAttention, training pass"), ("c21-bm-fa1-fwd", "FlashAttention, forward pass, 4K tokens"), ("c21-bm-trt-pad64", "More recorded sizes, best case")]),
                 ("", [("c21-bm-fi-long-ttft", "FlashInfer, first word, long prompts"), ("c21-bm-graph-h100-b1", "Recorded launches, H100, 1 user"), ("c21-bm-infire-vllm", "Cloudflare's engine against vLLM"), ("c21-bm-graph-l4-b1", "Recorded launches, slower L4 chip")]),
                 ("", [("c21-bm-fi-vllm-bf16", "FlashInfer inside vLLM"), ("c21-bm-fa2-decode-loss", "FlashAttention-2 for writing"), ("c21-bm-swiglu-compile", "torch.compile on one block")])],
                "Source: data/benchmarks.csv, 2022 to 2026. Baselines differ, so do not rank the rows; conditions are in the table on the page.", left=.4, log=True)


def startup():
    c, w, k, g = (K.bench("c21-bm-coldstart-" + q) for q in ("cold", "warm", "kernels", "graphs"))
    fig, ax = K.figure("Building kernels, not recording launches, makes a cold start slow", "Seconds from launch to ready. vLLM with Llama 3.2 1B on two H200 chips, December 2026", h=3.3, left=.15, bottom=.2, right=.95, top=.72)
    for y, parts in ((1, [(k, C.COMPUTE, f"building kernels {k:.0f}", "white"), (g, C.NETWORK, "", ""), (c - k - g, C.WAIT, f"everything else {c - k - g:.0f}", C.INK)]), (0, [(w, C.WAIT, f"warm: {w:.0f}, with saved kernels", C.INK)])):
        x = 0
        for v, col, t, ink in parts:
            ax.barh(y, v, left=x, height=.55, color=col, edgecolor="white", lw=1); ax.text(x + v / 2, y, t, ha="center", va="center", color=ink or C.INK, fontsize=10.5, fontweight="bold") if t else None
            x += v
        ax.text(x + 2, y, f"{x:.0f} s", va="center", fontweight="bold")
    ax.annotate(f"recording launches {g:.0f}", (k + g / 2, 1.28), xytext=(k + g / 2, 1.5), ha="center", fontsize=10, color=C.INK2)
    ax.set_yticks([0, 1], ["Warm start", "Cold start"]); ax.set_xlim(0, 165); ax.set_ylim(-.45, 1.75); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/kern-startup.svg", "Source: vLLM pull request 74339, December 2026, grade C, read through a page summary tool. Rows c21-bm-coldstart in data/benchmarks.csv.", "Cold and warm start of vLLM", f"Cold start {c:.0f} seconds: {k:.0f} building kernels, {g:.0f} recording launches. Warm start {w:.0f} seconds.")


def cloudflare():
    CC.hbars("charts/kern-infire.svg", "Seven percent ahead on a bare machine, 86% when the processor is scarce", "Tokens a second. Llama 3.1 8B on one H100, 200 requests at once", [("Cloudflare's Infire", K.bench("c21-bm-infire-vllm")), ("vLLM 0.10.0", K.bench("c21-bm-infire-vllmbare"), C.WAIT), ("vLLM in Cloudflare's\nsandbox", K.bench("c21-bm-infire-vllmbox"), C.WAIT), ("vLLM in the sandbox,\none processor core", K.bench("c21-bm-infire-vllm1cpu"), C.WAIT)],
             "Source: Cloudflare, 27 August 2025, grade D: number format and Infire version not stated.", fmt="{:,.0f}", left=.25, h=3.9)


def engines():
    s = SVG(960, 330, "What three engines switch on by default, December 2026", "Matrix of vLLM, SGLang and TensorRT-LLM against hand-written kernels, recorded launches, overlapped planning and a whole-model compiler. The first three are on in all engines. The compiler is on for many models in vLLM, unmaintained in SGLang and removed in TensorRT-LLM.")
    s.heading("Three engines agree on three habits and are leaving the fourth", "Default settings at the pinned versions, December 2026")
    cols = ["Hand-written kernels", "Recorded launches", "Plan ahead of the chip", "Compile the whole model"]
    rows = [("vLLM 0.36.0", ["on", "on", "on", "on for many models"]), ("SGLang 1.0.1", ["on", "on", "on", "off, unmaintained"]), ("TensorRT-LLM 1.3", ["on", "on for writing", "on", "removed"])]
    for j, c in enumerate(cols):
        s.text(190 + j * 190 + 90, 94, c, 13, bold=True, anchor="middle", maxw=176)
    for i, (n, v) in enumerate(rows):
        y = 112 + i * 58; s.text(28, y + 30, n, 14, bold=True)
        for j, t in enumerate(v):
            col = C.GOOD if t.startswith("on") else C.BAD if t == "removed" else C.WAIT
            s.rect(190 + j * 190, y, 180, 48, C.TINT[col], col, 1.5); s.text(190 + j * 190 + 90, y + 29, ("✓ " if col == C.GOOD else "✕ ") + t, 13, bold=True, anchor="middle")
    s.source("Source: code and documentation at the pinned commits; rows c21 in data/framework_features.csv. vLLM's notice of 25 December 2026 ends active work on its compiler path.")
    s.save("svg/kern-engines.svg")


def adoption():
    d = CC.day; m = lambda a, b: (d(b) - d(a)).days / 30.44
    it = [("Plan ahead (overlap)", m("c21-ms-nanoflow24", "c21-ms-sgl-overlap24"), C.GOOD), ("Fused attention in tiles", m("h-flashattention22", "h-torchcompile23"), C.GOOD), ("Recorded launches", m("c21-ms-cudagraphs19", "c21-ms-vllm-graphs23"), C.GOOD)]
    CC.hbars("charts/kern-adoption.svg", "From first publication to a default in a main tool: 3 to 51 months", "Months", it, "Source: data/milestones.csv. First publication to SGLang 0.3.6, PyTorch 2.0 and vLLM 0.2.6.", fmt="{:.0f}", left=.25, h=3.1)


if __name__ == "__main__":
    before_after(); animation(); timeline(); insight(); fixed_saving(); ladder(); evidence(); startup(); cloudflare(); engines(); adoption()
