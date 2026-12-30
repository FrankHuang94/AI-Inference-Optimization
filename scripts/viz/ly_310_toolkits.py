"""Chapter 3.10: which engine reads which file, births and deaths, the price of repair, pushing the error on, two scores that part, tuning."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "calc"))
import rounding_toy

import palette as C
import chartkit as K
import engine_kit as EK
from story_kit import two_panels
from svgkit import SVG
from timeline import column_timeline

import matplotlib.pyplot as plt

READS = [("LLM Compressor", "Red Hat, vLLM project", "yes, recommended", "yes"), ("Model Optimizer", "NVIDIA", "yes", "yes"), ("AutoRound", "Intel", "yes", "yes"), ("AWQ and GPTQ files", "from tools old and new", "yes", "partly"), ("Quark", "AMD", "yes", "yes"),
         ("bitsandbytes", "sponsored by Hugging Face", "plug-in only", "yes"), ("GGUF files", "llama.cpp", "plug-in only", "NVIDIA only"), ("TorchAO", "PyTorch team", "leaves in 0.37", "no")]


def files():
    s = SVG(960, 92 + len(READS) * 38 + 44, "Which engine reads which tool's file", "; ".join(f"{a}: vLLM {v}, SGLang {g}" for a, _, v, g in READS)); s.heading("The file outlives the tool, if the engine still reads it", "Tools that shrink a model, and whether the two open engines read their files")
    for x, t in ((548, "vLLM 0.36.0"), (752, "SGLang 1.0.1")):
        s.text(x + 90, 84, t, 13.5, bold=True, anchor="middle")
    for j, (a, b, v, g) in enumerate(READS):
        y = 94 + j * 38; s.text(28, y + 21, a, 14, bold=True); s.text(232, y + 21, b, 13, C.INK2)
        for x, t in ((548, v), (752, g)):
            ok = t.startswith("yes"); no = t in ("no", "leaves in 0.37"); s.rect(x, y, 180, 31, C.INK if ok else C.SURFACE if no else C.TINT[C.INK], C.WAIT if no else "none", 1.1, 5, "4 3" if no else ""); s.text(x + 90, y + 20, t, 12.5, "#ffffff" if ok else C.INK, ok, "middle")
    s.source("Source: source code and documentation of vLLM 0.36.0 and SGLang 1.0.1, December 2026."); s.save("svg/kit-files.svg")


def timeline():
    P, G, X = C.COMPUTE, C.GOOD, C.BAD
    column_timeline("svg/kit-timeline.svg", "The best-known tools died while they were still popular", "Blue: a new tool. Green: taken over by an engine or a larger project. Red: ended or pushed out", "Timeline of toolkits from April 2023 to December 2026.",
                    [("l310-ms-autogptq23", "AutoGPTQ", P), ("l310-ms-hfgptq23", "Hugging Face builds it in", G), ("l310-ms-autoawq23", "AutoAWQ, by one person", P), ("l310-ms-autoround24", "AutoRound, by Intel", P), ("l310-ms-llmc24", "LLM Compressor", G), ("l310-ms-gptqmodel24", "GPTQModel takes over AutoGPTQ", P),
                     ("l310-ms-modelopt-open25", "NVIDIA opens Model Optimizer", P), ("l310-ms-autogptq-end25", "AutoGPTQ ends", X), ("l310-ms-autoawq-end25", "AutoAWQ ends", X), ("l310-ms-specforge25", "SpecForge trains guessers", P), ("l310-ms-gguf-out26", "GGUF leaves vLLM's core", X), ("l310-ms-bnb-out26", "bitsandbytes leaves, too", X),
                     ("l310-ms-torchao-out26", "TorchAO is on its way out", X), ("l310-ms-aisim26", "NVIDIA's forecaster gets its third name", P)],
                    "Source: data/milestones.csv: package index, git history and release notes, 2023 to 2026.")


def price():
    q = {r["job"][:14]: r for r in EK.calc("toolkit_runs.csv")}; R = [("Round to 4 bits, write the file", 1.7, 13, C.COMPUTE, "Qwen3.6, 35 billion weights"), ("Retrain after rounding", 735, 5652, C.MONEY, ""), ("Cut a third of the weights", 4, 18, C.COMPUTE, "Nemotron 3 Nano, 32 billion"), ("Retrain after cutting", 9000, 41310, C.MONEY, "")]
    assert float(q["Round Qwen3.6 "]["gpu_hours"]) + float(q["Write the file"]["gpu_hours"]) == 1.7 and q["Retrain it wit"]["usd"] == "5652" and q["Retrain the pr"]["usd"] == "41310"
    fig, ax = K.figure("Making a model smaller is nearly free. Making it good again is not", "Chip-hours for two models, on a scale that multiplies", h=3.8, left=.29, bottom=.15, top=.78, right=.72)
    for i, (n, h, usd, c, m) in enumerate(R[::-1]):
        ax.plot([1, h], [i, i], color=C.TINT[c], lw=12, solid_capstyle="butt", zorder=1); ax.plot(h, i, "o", ms=13, color=c, zorder=3); ax.text(h * 1.5, i, f"{h:,g} hours, about ${usd:,}", va="center", fontweight="bold", fontsize=11)
    ax.set_yticks(range(4), [f"{n}\n{m}" if m else n for n, _, _, _, m in R[::-1]]); ax.set_xscale("log"); ax.set_xlim(1, 12000); ax.set_xticks([1, 10, 100, 1000, 10000], ["1", "10", "100", "1,000", "10,000"]); ax.xaxis.minorticks_off(); ax.set_ylim(-.6, 3.6); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/kit-price.svg", "Source: NVIDIA Model Optimizer 0.49.0, tutorials for two models, 2026, grade C; data/calc/toolkit_runs.csv. Dollars: ours, with rental prices of $7.69 for an hour of B200 and $4.59 for H100.", "Price of shrinking and of repair", "; ".join(f"{n}: {h} chip-hours, {u} dollars" for n, h, u, _, _ in R))


def push():
    t = rounding_toy.compare(4)

    def row(kind):
        def draw(s, x, y):
            for i in range(8):
                c = C.COMPUTE if i < 3 else C.INK if i == 3 else C.SURFACE; s.rect(x + i * 54, y + 26, 48, 48, c, C.INK3, 1.2, 6); s.text(x + i * 54 + 24, y + 55, "4 bit" if i <= 3 else "16 bit", 11, "#ffffff" if i <= 3 else C.INK, anchor="middle")
                if kind == "push on" and i > 3:
                    s.path(f"M{x + 3 * 54 + 24},{y + 24} C{x + 3 * 54 + 24},{y - 4} {x + i * 54 + 24},{y - 4} {x + i * 54 + 24},{y + 22}", C.BAD, 1.6, arrow=True)
            s.text(x, y + 100, "each column alone" if kind == "plain" else "the error of this column moves on to the open ones", 12.5, C.INK2)
            for j, (n, k) in enumerate((("Error of the weights", "weights"), ("Error of the result", "output"))):
                v = t[kind][k]; yy = y + 128 + j * 40; s.text(x, yy + 15, n, 13); s.rect(x + 160, yy, v * 14, 22, C.INK3 if k == "weights" else C.BAD if kind == "plain" else C.GOOD, r=3); s.text(x + 168 + v * 14, yy + 16, f"{v}%", 13, bold=True)
        return draw
    two_panels("svg/kit-push.svg", "Give up the weights to save the result", "Rounding one layer to 4 bits, column by column. Black: the column being rounded now", f"Left, plain rounding: weights are off by {t['plain']['weights']}% and the result by {t['plain']['output']}%. Right, the error is pushed on to the columns not rounded yet: weights are off by {t['push on']['weights']}% and the result only by {t['push on']['output']}%.",
               ("Plain rounding", row("plain"), "The errors add up", C.BAD), ("Rounding that pushes the error on", row("push on"), "The errors cancel", C.GOOD), "Source: scripts/calc/rounding_toy.py, a toy layer with random numbers, after LLM Compressor 0.16.0, December 2026.", h=400)


def scores():
    q = EK.calc("retraining_quality.csv"); x = range(len(q)); fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.3)); fig.subplots_adjust(top=.66, bottom=.2, left=.07, right=.97, wspace=.2)
    fig.text(.03, 1 - .32 / 4.3, "The average of six tests hardly moves. The seventh test does", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 4.3, "Qwen3.6 35B before and after rounding to 4 bits, and after retraining", fontsize=10.5, color=C.INK2, va="center")
    lab = ["original\n16 bits", "4-bit\nweights", "4-bit weights\nand arithmetic", "after\nretraining"]
    for ax, k, t, c, lim in ((axs[0], "six_test_average", "Average of six tests", C.INK2, (0, 90)), (axs[1], "omniscience_index", "Index that punishes guessing", C.BAD, (-32, 4))):
        v = [float(r[k]) for r in q]; ax.bar(x, v, width=.56, color=c); ax.set_title(t, fontsize=11, loc="left", fontweight="bold", x=-.02); ax.set_xticks(x, lab, fontsize=9.5); ax.set_ylim(*lim); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
        for i, a in zip(x, v):
            ax.text(i, a + (2 if a > 0 else -1), f"{a:.1f}", ha="center", va="bottom" if a > 0 else "top", fontweight="bold", fontsize=11)
        if k.startswith("omni"):
            ax.xaxis.set_ticks_position("top"); ax.spines["bottom"].set_visible(False); ax.axhline(0, color=C.INK2, lw=1); ax.tick_params(length=0); ax.set_title(t, fontsize=11, loc="left", fontweight="bold", x=-.02, pad=40)
    K.save(fig, "charts/kit-scores.svg", "Source: NVIDIA Model Optimizer 0.49.0, tutorial for Qwen3.6 35B, 2026, grade C; data/calc/retraining_quality.csv.", "Two kinds of tests", "; ".join(f"{r['step']}: average {r['six_test_average']}, index {r['omniscience_index']}" for r in q))


def tuning():
    q = EK.calc("inferencebench_search.csv"); by = {r["method"]: r for r in q}; R = []
    for e in ("vLLM", "SGLang", "TGI"):                      # the best of the three searches, separately for each of the two tests
        tried = [r for r in q if r["method"].startswith(e + ",")]; R += [(f"{e} as installed", by[f"{e} as installed"], C.INK3), (f"{e}, best of 3 searches", {k: max(float(r[k]) for r in tried) for k in ("writing", "throughput")}, C.COMPUTE)]
    R.append(("Best AI agent", by["best AI agent (Claude Sonnet 4.6)"], C.INK))
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.9), sharey=True); fig.subplots_adjust(top=.76, bottom=.1, left=.24, right=.96, wspace=.12)
    fig.text(.03, 1 - .32 / 4.9, "Tuning helps a few users. For a full server the defaults are hard to beat", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 4.9, "Times as fast as plain PyTorch, Mistral 7B on one H100, two hours for each search", fontsize=10.5, color=C.INK2, va="center")
    for ax, k, t in ((axs[0], "writing", "Speed of writing, one user"), (axs[1], "throughput", "Total work, 64 users")):
        m = max(float(r[k]) for _, r, _ in R)
        for i, (n, r, c) in enumerate(R[::-1]):
            v = float(r[k]); ax.barh(i, v, height=.6, color=c); ax.text(v + m * .02, i, f"{v + 1e-9:.1f}×", va="center", fontweight="bold", fontsize=11)
        ax.set_title(t, fontsize=11, loc="left", fontweight="bold"); ax.set_xlim(0, m * 1.2); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    axs[0].set_yticks(range(len(R)), [n for n, _, _ in R[::-1]])
    K.save(fig, "charts/kit-tuning.svg", "Source: InferenceBench, May 2026, grade B; data/calc/inferencebench_search.csv. The best agent was built on Claude Sonnet 4.6, by Anthropic.", "Search against the default", "; ".join(f"{n}: writing {float(r['writing']):.1f}, total work {float(r['throughput']):.1f}" for n, r, _ in R))


if __name__ == "__main__":
    files(); timeline(); price(); push(); scores(); tuning()
