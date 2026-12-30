"""Pictures for technique card 2.6. Data: benchmarks.csv, milestones.csv, models.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K
import card_charts as CC
from timeline import column_timeline


def before_after():
    s = SVG(960, 380, "The same model in 16, 8 and 4 bits",
            "A model of 70 billion weights takes 140 gigabytes in 16-bit, 70 in 8-bit and about 39 in 4-bit with scales. Fewer chips can hold it and each step reads less memory.")
    s.heading("Fewer bits: less to store, and less to read for every token", "A model of 70 billion weights. Bar length is memory.")
    for i, (b, gb, n, c) in enumerate([("16 bits", 140, "two 80 GB chips", 65536), ("8 bits", 70, "one 80 GB chip, almost no room for notes", 256), ("4 bits", 39.4, "one 80 GB chip, half of it free", 16)]):
        y = 92 + i * 78
        s.text(28, y + 22, b, 16, bold=True); s.text(28, y + 42, f"{c:,} possible values", 12, C.INK2)
        s.rect(190, y, 560, 46, C.PANEL, r=4); s.rect(190, y, 560 * gb / 140, 46, C.MEMORY, r=4)
        s.text(202, y + 28, f"{gb:g} GB", 15, "#ffffff", True); s.text(766, y + 20, n, 12.5, C.INK2, maxw=180)
    s.text(28, 340, "The 4-bit figure includes a small scale for each block of 16 numbers, as in NVFP4: 4.5 bits for each weight.", 13, C.INK2)
    s.source("Source: arithmetic, 70 billion × bits ÷ 8. H100 memory from NVIDIA's data sheet. December 2026.")
    s.save("svg/quant-before-after.svg")


def animation():
    vals = [.8, -1.3, 2.1, .4, -2.6, 1.7, -.6, 3.0, 1.1, -2.2, 38.0, .9, -1.8, 2.7, -.3, 1.4]
    def snap(v, scale): return round(v / scale) * scale
    one = 38.0 / 7
    blocks = [vals[i:i + 4] for i in range(0, 16, 4)]
    sc = [max(abs(x) for x in b) / 7 for b in blocks]
    s = SVG(960, 432, "One scale for all numbers, or a scale for each small block",
            "Sixteen numbers, one of them 38 and the others between minus 3 and 3. With one shared scale of 4-bit steps, every small number is rounded to zero. With a scale for each block of four, only the block that holds the 38 is spoiled.")
    s.heading("One huge number ruins the rounding of all others, unless scales are local", "Sixteen numbers stored in 4 bits. Whole steps from −7 to 7, times a scale. Illustrative.")
    x0, w = 134, 49.5

    def cells(y, f, colors, label, sub):
        s.text(28, y + 20, label, 13.5, bold=True); s.text(28, y + 37, sub, 11.5, C.INK2)
        for j in range(16):
            v = f[j]
            if v is None:
                s.rect(x0 + j * w, y, w - 4, 40, C.PANEL, r=4); continue
            fill, ink = colors[j]
            s.rect(x0 + j * w, y, w - 4, 40, fill, r=4); s.text(x0 + (j + .5) * w - 2, y + 25, f"{v:.1f}".replace("-0.0", "0.0").replace("-", "−"), 13, ink, True, "middle")

    def draw(i):
        big = [(C.DRAFT if abs(v) > 9 else C.TINT[C.MEMORY], C.INK) for v in vals]
        cells(86, vals, big, "Original", "16 bits")
        a = [snap(v, one) for v in vals] if i >= 1 else [None] * 16
        cells(166, a, [((C.GOOD, "#ffffff") if abs(v - o) < .55 else (C.BAD, "#ffffff")) if v is not None else None for v, o in zip(a, vals)], "One scale", "for all 16")
        if i >= 1:
            s.text(x0, 224, f"scale {one:.1f}: nearly every small number becomes 0. Red: off by more than 0.55.", 12.5, C.INK2)
        b = []
        for k in range(4):
            b += [snap(v, sc[k]) for v in blocks[k]] if i >= 2 + k else [None] * 4
        cells(262, b, [((C.GOOD, "#ffffff") if abs(v - o) < .55 else (C.BAD, "#ffffff")) if v is not None else None for v, o in zip(b, vals)], "Own scale", "for each block")
        for k in range(4):
            if i >= 2 + k:
                s.path(f"M{x0 + k * 4 * w},308 L{x0 + k * 4 * w},314 L{x0 + (k * 4 + 4) * w - 5},314 L{x0 + (k * 4 + 4) * w - 5},308", C.INK2, 1.3); s.text(x0 + (k * 4 + 2) * w - 2, 330, f"scale {sc[k]:.1f}", 12.5, C.INK2, anchor="middle")
        msg = ["One of the sixteen numbers is far larger than the rest.", "A single scale must reach 38, so its steps are too coarse for everything else.", "Now each block of four gets its own scale.", "The first two blocks survive.", "The block with the 38 still suffers.", "Twelve of sixteen numbers are safe.", "Real formats use blocks of 16 or 32 numbers, and the chip handles the scales."][i]
        s.rect(28, 352, 904, 34, C.PANEL); s.text(42, 374, msg, 14)
    s.frames(draw, 7, 1.7)
    s.source("Source: schematic of block scaling, the idea behind MX formats and NVFP4. Numbers are illustrative; computed in scripts/viz/quantization.py.")
    s.save("anim/quant-block-scale.svg")


def timeline():
    P, E, X = C.COMPUTE, C.GOOD, C.BAD
    column_timeline("svg/quant-timeline.svg", "From saving memory to a format that chips compute in", "Blue: technical step. Green: released model or code. Red: a problem admitted or a retreat.",
                    "Timeline of quantization from Google's integer inference in 2017 to December 2026.",
                    [("c26-jacob17", "Google: whole-number models with one scale each", P), ("c26-bertbusters21", "Researchers find a few extreme channels in BERT", P), ("h-llmint8-22", "LLM.int8(): the extremes are systematic", P), ("c26-glm130b22", "GLM-130B runs in 4 bits on gaming cards", E), ("h-gptq22", "GPTQ: 4 bits for models in general", P),
                     ("h-smoothquant22", "SmoothQuant: 8-bit arithmetic without retraining", P), ("c26-mx23", "Microsoft and Meta: a scale for each small block", P), ("h-llamacpp23", "llama.cpp: 4 bits on a laptop", E), ("c26-mxspec23", "Seven companies agree on a block standard", P), ("c26-nvfp4engines25", "NVFP4 reaches TensorRT-LLM, then vLLM", E),
                     ("h-gptoss25", "OpenAI ships gpt-oss in 4 bits only", E), ("h-k2think25", "Moonshot trains Kimi K2 Thinking for 4 bits", E), ("c26-umans26", "A coding service withdraws a 4-bit model", X), ("c26-dq26", "One format to read, another to write", P), ("c26-vllm34", "vLLM adds 3-bit weights for NVIDIA's Rubin", E)],
                    "Source: data/milestones.csv; papers, release notes and company posts, 2017 to 2026.")


def family():
    s = SVG(960, 418, "Family tree of quantization", "Five branches: scale tricks after training, rotation, small blocks with their own scale, training for low bits, and codebooks. Each lists its steps in time.")
    s.heading("Five answers to one problem: a few numbers are far larger than the rest", "Read each column downward in time")
    s.box(330, 74, 300, 46, "A few channels carry giant values", "2021 to 2022", C.INK, size=13.5, body_size=12)
    cols = [("Protect or smooth them", [("LLM.int8()", "2022: keep them in 16 bits"), ("SmoothQuant, AWQ", "2022, 2023: rescale"), ("Standard for 8 bits", "in every engine")], 0), ("Rotate them away", [("QuIP", "2023"), ("QuaRot, SpinQuant", "2024"), ("In vLLM", "November 2026")], 0), ("A scale for each block", [("Shared exponents", "2023, Microsoft and Meta"), ("MX standard", "2023, blocks of 32"), ("NVFP4", "2025, blocks of 16")], 1),
            ("Train for few bits", [("Google, phones", "2017"), ("Gemma 3", "April 2025"), ("Kimi K2 Thinking, K3", "2025, 2026")], 0), ("Look up in a codebook", [("AQLM", "2024; dropped 2025"), ("Rubin's 3-bit units", "2026"), ("In vLLM", "November 2026")], 0)]
    for i, (t, items, win) in enumerate(cols):
        x = 28 + i * 184
        s.path(f"M480,122 C480,150 {x + 84},140 {x + 84},164", C.INK2, 1.5, arrow=True)
        s.rect(x, 166, 168, 34, C.COMPUTE if win else C.INK, r=8); s.text(x + 84, 188, t, 12.5, "#ffffff", True, "middle")
        for j, (a, b) in enumerate(items):
            s.box(x, 212 + j * 58, 168, 50, a, b, C.COMPUTE if win else C.INK3, size=12.5, body_size=11)
    s.source("Source: data/milestones.csv and release notes, 2017 to 2026. Blue: the branch that chips now build in.")
    s.save("svg/quant-family-tree.svg")


def outliers():
    CC.hbars("charts/quant-outliers.svg", "Plain 8-bit rounding ruined a model. Smoothing a few channels repaired it", "Share of answers that are correct, average of four tests, OPT with 175 billion weights", [("16 bits", K.bench("c26-bm-outlier-16bit"), C.WAIT), ("8 bits, plain rounding", K.bench("c26-bm-outlier-plain"), C.BAD), ("8 bits, after smoothing", K.bench("c26-bm-outlier-smooth"), C.GOOD)],
             "Source: Xiao et al., SmoothQuant (arXiv 2211.10438, November 2022), table 4, grade B.", fmt="{:g}%", left=.24, h=3.3)


def bytes_and_speed():
    big, rest = 68.45, 2.10                                      # billions of values that shrink, and that stay in 16 bits (Hugging Face file index)
    size = [("16 bits", big * 2 + rest * 2, 0), ("FP8", big + rest * 2, 0), ("NVFP4", big * .5 + rest * 2, big / 16)]
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.0), gridspec_kw={"width_ratios": [1.15, 1]}); fig.subplots_adjust(top=.69, bottom=.17, left=.1, right=.95, wspace=.42)
    fig.text(.03, 1 - .32 / 4, "The files shrink as computed. The time saved is close to the prediction", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 4, "Llama 3.3 70B on one NVIDIA B200", fontsize=10.5, color=C.INK2, va="center")
    ax = axs[0]; ax.set_title("Gigabytes to store and to read for each token", loc="left", fontsize=11, fontweight="bold")
    for i, (n, a, sc) in enumerate(size[::-1]):
        ax.barh(i, a, height=.56, color=C.MEMORY); ax.barh(i, sc, left=a, height=.56, color=C.TINT[C.MEMORY], edgecolor=C.MEMORY, lw=1); ax.text(a + sc + 3, i, f"{a + sc:.1f}" + (f", of which scales {sc:.1f}" if sc else ""), va="center", fontweight="bold", fontsize=10.5)
    ax.set_yticks(range(3), [q[0] for q in size[::-1]]); ax.set_xlim(0, 175); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    ax = axs[1]; ax.set_title("Milliseconds for each token", loc="left", fontsize=11, fontweight="bold"); bw = 8000
    t8, t4 = 1000 / float(CC.bench("c26-bm-llama-8bit-1chip")["speed_per_user_tps"]), 1000 / float(CC.bench("c26-bm-llama-4bit-1chip")["speed_per_user_tps"]); r8, r4 = (size[1][1]) / bw * 1000, (size[2][1] + size[2][2]) / bw * 1000
    for i, (n, r, t) in enumerate([("NVFP4", r4, t4), ("FP8", r8, t8)]):
        ax.barh(i, r, height=.56, color=C.MEMORY); ax.barh(i, t - r, left=r, height=.56, color=C.WAIT); ax.text(r / 2, i, f"read {r:.1f}", ha="center", va="center", color="white", fontweight="bold", fontsize=10.5); ax.text(r + (t - r) / 2, i, f"other {t - r:.1f}", ha="center", va="center", fontsize=10.5); ax.text(t + .3, i, f"{t:.1f}", va="center", fontweight="bold")
    ax.set_yticks([0, 1], ["NVFP4", "FP8"]); ax.set_xlim(0, 19); ax.set_ylim(-.6, 1.6); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/quant-worked.svg", "Source: number of values from Hugging Face file indexes; reading time = file size ÷ 8,000 GB a second (NVIDIA). Totals measured by InferenceX, 29 October 2025, vLLM 0.10.2, four users. \"Other\" is the difference.", "File sizes and time for each token",
           f"Files: {size[0][1]:.1f}, {size[1][1]:.1f} and {size[2][1] + size[2][2]:.1f} GB. FP8 needs {r8:.1f} ms to read and {t8:.1f} ms in all. NVFP4 needs {r4:.1f} and {t4:.1f}.")


def chips():
    rows = {(r["curve_id"], r["concurrency"]): float(r["output_tps_per_gpu"]) for r in K.rows("curves.csv") if r["curve_id"].startswith("c26-cv")}
    it = [("16 bits\n8 chips", rows[("c26-cv-qwen-bf16-8", "64")]), ("FP8\n4 chips", rows[("c26-cv-qwen-fp8-4", "64")]), ("NVFP4\n2 chips", rows[("c26-cv-qwen-fp4-2", "64")])]
    CC.hbars("charts/quant-chips.svg", "Half the bits, half the chips, almost twice the output from each", "Output tokens a second for each chip, 64 users. Qwen3.5 with 397 billion weights on NVIDIA B200", [(n, v, C.COMPUTE) for n, v in it],
             "Source: InferenceX, 18 May 2026, SGLang 0.5.12, 8,192 tokens in, 1,024 out, grade A. The 16-bit run also used a larger cache format, so the step from FP8 to NVFP4 is the clean one.", fmt="{:,.0f}", left=.14, h=3.5)


def two_gains():
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 3.9), sharey=True); fig.subplots_adjust(top=.68, bottom=.2, left=.08, right=.97, wspace=.12)
    fig.text(.03, 1 - .32 / 3.9, "Fewer bits speed up writing. For reading, the format of the arithmetic decides", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 3.9, "Speed of one large matrix multiplication with 4-bit weights against 16 bits", fontsize=10.5, color=C.INK2, va="center")
    for ax, t, k in ((axs[0], "Writing: one token at a time", "1"), (axs[1], "Reading: 4,096 tokens at a time", "4096")):
        ax.set_title(t, loc="left", fontsize=11, fontweight="bold")
        bars = [("H100, NVFP4\nmultiplies in 16", f"c26-bm-gemm-h100-{k}"), ("B200, NVFP4\nmultiplies in 4", f"c26-bm-gemm-b200-{k}")]
        if k == "4096":
            bars.insert(1, ("H100, MXFP4\nmultiplies in 8", "c26-bm-gemm-h100-4096-mxfp4"))
        for i, (n, c) in enumerate(bars):
            v = K.bench(c, "gain_x"); ax.bar(i, v, width=.55, color=C.BAD if v < 1 else C.COMPUTE); ax.text(i, max(v, 1) + .06, f"{v:.2f}×", ha="center", fontweight="bold")
        ax.axhline(1, color=C.INK2, lw=1.3, ls=(0, (6, 4))); ax.set_xticks(range(len(bars)), [q[0] for q in bars], fontsize=9.5); ax.set_xlim(-.6, len(bars) - .4); ax.set_ylim(0, 3.6); ax.set_yticks([0, 1, 2, 3], ["0", "1×", "2×", "3×"]); ax.grid(axis="x", visible=False)
    K.save(fig, "charts/quant-two-gains.svg", "Source: InferenceX operator tests, 11 November 2026, 8,192 × 8,192 weights, grade B: kernel version not stated. Rows c26-bm-gemm in data/benchmarks.csv.", "NVFP4 against 16-bit on two chips", "; ".join(f"{c.upper()}, {w}: {K.bench(f'c26-bm-gemm-{c}-{k}', 'gain_x'):.2f} times" for c in ("h100", "b200") for k, w in (("1", "writing"), ("4096", "reading"))) + f"; H100 with MXFP4, reading: {K.bench('c26-bm-gemm-h100-4096-mxfp4', 'gain_x'):.2f} times")


def evidence():
    CC.evidence("charts/quant-evidence.svg", "Fewer bits usually pay, and sometimes cost speed", "Gain in speed or output over the stated baseline, on a scale that multiplies. Letter is the evidence grade. Red: worse.",
                [("", [("c26-bm-qwen-4bit-64", "Output: NVFP4 on 2 chips against FP8 on 4"), ("c26-bm-qwen-8bit-64", "Output: FP8 on 4 chips against 16 bits on 8"), ("c26-bm-redhat-async-fp8", "Output: FP8 against 16 bits, Llama 70B, full load"), ("c26-bm-dsr1-4bit", "Output: NVFP4 against FP8, DeepSeek-R1")]),
                 ("", [("c26-bm-llama-4bit-1chip", "Speed: NVFP4 against FP8, one chip"), ("c26-bm-glm53f-agentic", "Speed: NVFP4 against FP8, agent traffic")]),
                 ("", [("c26-bm-inflation-bbh", "Whole answers: a 4-bit model that thinks longer"), ("c26-bm-qwen-8bit-nogain", "Speed: FP8 against 16 bits, spread over 8 chips"), ("c26-bm-llama-4bit-8chips-loss", "Output: NVFP4 against FP8, 70B over 8 chips")])],
                "Source: data/benchmarks.csv, 2024 to 2026. Baselines differ; conditions are in the table on the page.", left=.43, log=True, xmax=2.6)


def cliff():
    b = [3.9, 3.5, 3.2, 2.9, 2.5, 2.1, 2.0, 1.8]; v = [K.bench(f"c26-bm-cliff-{x}") for x in b]
    fig, ax = K.figure("Quality holds down to three bits, then falls off a cliff", "Share of answers that are correct on a hard knowledge test. Qwen3.8 27B, shrunk after training", h=4.4, left=.09, right=.95, bottom=.18)
    ax.plot(b, v, color=C.COMPUTE, marker="o", ms=8, mec="white", mew=1.4); ax.axhline(84.6, color=C.INK2, lw=1.3, ls=(0, (6, 4))); ax.text(3.95, 87, "16 bits: 84.6%", fontsize=10.5, color=C.INK2)
    for x, y in zip(b, v):
        if x in (3.9, 2.9, 2.5, 2.1, 2.0, 1.8):
            ax.text(x - (.05 if x < 2.2 else 0), y - (6.5 if x >= 2.5 else 0), f"{y:g}%", ha="center" if x >= 2.5 else "left", va="center", fontweight="bold", fontsize=10.5)
    ax.set_xlim(4.05, 1.55); ax.set_ylim(0, 100); ax.set_xlabel("Bits for each weight, falling to the right"); ax.set_yticks([0, 25, 50, 75, 100], ["0", "25%", "50%", "75%", "100%"])
    K.save(fig, "charts/quant-cliff.svg", "Source: arXiv 2609.26333 (NVIDIA and ISTA, September 2026), table 5, grade B. Weights only; arithmetic stays in 16 bits. Bits computed from file sizes.", "Accuracy against bits per weight", "; ".join(f"{x} bits: {y:g}%" for x, y in zip(b, v)))


def labels():
    R = {r["model"]: r for r in K.rows("precision_labels.csv")}; it = [("GLM-5.3", "glm-5.3"), ("DeepSeek V4.1 Flash", "deepseek-v4.1-flash"), ("Gemma 4 31B", "gemma-4-31b-it"), ("Kimi K3", "kimi-k3"), ("gpt-oss-120b", "gpt-oss-120b")]
    parts = [("only_4bit", "4 bits", C.COMPUTE), ("only_8bit", "8 bits", C.TINT[C.COMPUTE]), ("only_16bit", "16 bits", C.INK2), ("several", "several", C.INK3), ("not_stated", "do not say", C.WAIT)]
    fig, ax = K.figure("Almost four hosts in ten do not say which number format they serve", "Hosts of five open models on OpenRouter, by the format they state", h=4.3, left=.21, right=.95, bottom=.13, top=.75)
    for i, (n, m) in enumerate(it[::-1]):
        x = 0
        for k, l, c in parts:
            v = int(R[m][k]); ax.barh(i, v, left=x, height=.6, color=c, edgecolor="white", lw=1)
            if v:
                ax.text(x + v / 2, i, str(v), ha="center", va="center", fontweight="bold", fontsize=10.5, color="white" if c in (C.COMPUTE, C.INK2) else C.INK)
            x += v
        ax.text(x + .4, i, f"{R[m]['hosts']} hosts", va="center", fontsize=10.5)
    ax.set_yticks(range(5), [q[0] for q in it[::-1]]); ax.set_xlim(0, 33); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for _, l, c in parts], loc="upper left", bbox_to_anchor=(.02, .85), ncols=5, fontsize=10)
    tot = sum(int(R[m]["hosts"]) for _, m in it); no = sum(int(R[m]["not_stated"]) for _, m in it)
    K.save(fig, "charts/quant-labels.svg", f"Source: OpenRouter's public interface, 30 December 2026; our count, {no} of {tot} silent. Hosts state the format themselves, and nobody checks it.", "Stated number formats by host", "; ".join(f"{n}: " + ", ".join(f"{R[m][k]} {l}" for k, l, _ in parts if int(R[m][k])) for n, m in it))


def adoption():
    m = lambda a, b: (CC.day(b) - CC.day(a)).days / 30.44
    v = lambda a, ver: (CC.vllm_day(ver) - CC.day(a)).days / 30.44
    it = [("4-bit weights:\nGPTQ to vLLM", v("h-gptq22", "0.2.6"), C.GOOD), ("8-bit arithmetic:\nLLM.int8() to vLLM", v("h-llmint8-22", "0.4.1"), C.GOOD), ("4-bit blocks:\nfirst paper to TensorRT-LLM", m("c26-mx23", "c26-nvfp4engines25"), C.GOOD), ("4-bit blocks:\nto a model that ships only so", m("c26-mx23", "h-gptoss25"), C.GOOD)]
    CC.hbars("charts/quant-adoption.svg", "One to two and a half years from paper to standard", "Months from the first paper", it, "Source: data/milestones.csv and vLLM release tags (GPTQ support 0.2.6, December 2023; FP8 support 0.4.1, April 2024).", fmt="{:.0f}", left=.3, h=3.7)


if __name__ == "__main__":
    before_after(); animation(); timeline(); family(); outliers(); bytes_and_speed(); chips(); two_gains(); evidence(); cliff(); labels(); adoption()
