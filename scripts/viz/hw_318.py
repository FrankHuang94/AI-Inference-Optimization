"""Page 3.18: hardware in one short chapter: what the software must do differently."""
import math
import sys
from pathlib import Path

import palette as C
import chartkit as K
import engine_kit as EK
from svgkit import SVG
from timeline import column_timeline

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "calc"))
import pairing

H = {r["hardware_id"]: r for r in K.rows("hardware_generations.csv")}


def spread():
    P = [("nvidia-b200-sxm", "NVIDIA B200", 0, 0), ("nvidia-rubin", "NVIDIA Rubin", 0, 0), ("amd-mi455x", "AMD MI455X", 0, 0), ("google-tpu7x-ironwood", "Google TPU v7", 0, 0), ("aws-trainium3", "AWS Trainium3", 0, 0), ("nvidia-groq3-lpu", "NVIDIA Groq 3 LPU", 0, 0), ("cerebras-wse3", "Cerebras wafer", 0, 0), ("apple-m5-max", "Apple M5 Max", 0, 0)]; OFF = {"nvidia-b200-sxm": (-1, "right", 8, 0), "nvidia-rubin": (1, "right", -9, 6), "amd-mi455x": (1, "left", 9, 2), "google-tpu7x-ironwood": (1, "left", 8, -11), "aws-trainium3": (1, "right", -8, -8), "nvidia-groq3-lpu": (1, "left", 10, 0), "cerebras-wse3": (1, "right", -10, 0), "apple-m5-max": (1, "left", 9, -3)}
    fig, ax = K.figure("Two families: much memory, or fast memory", "Memory of one chip or wafer, both scales in steps of ten", h=4.6, left=.11, bottom=.15, top=.8, right=.96); say = []
    for ms in (20, .003):
        x = [.2, 900]; ax.plot(x, [v / ms for v in x], color=C.WAIT, lw=1.2, ls=(0, (5, 4)), zorder=1)
    ax.text(3, 3 / 20 * 1.6, "reads itself once in 20 ms", rotation=13, fontsize=9.5, color=C.INK2); ax.text(2.2, 2.2 / .003 * 1.6, "in 0.003 ms", rotation=13, fontsize=9.5, color=C.INK2)
    for h, n, _, _ in P:
        g, b = float(H[h]["memory_gb"]), float(H[h]["bandwidth_tb_s"]); c = C.COMPUTE if b > 100 else C.INK2 if "Apple" in n else C.MEMORY; ax.scatter([g], [b], s=90, color=c, zorder=3); _, ha, dx, dy = OFF[h]; ax.annotate(n, (g, b), (dx if h != "nvidia-b200-sxm" else -9, dy), textcoords="offset points", ha=ha, va="center", fontsize=10.5, fontweight="bold"); say.append(f"{n}: {g:g} GB at {b:g} TB/s")
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(.3, 1500); ax.set_ylim(.05, 60000); ax.set_xticks([1, 10, 100, 1000], ["1 GB", "10 GB", "100 GB", "1,000 GB"]); ax.set_yticks([.1, 1, 10, 100, 1000, 10000], ["0.1 TB/s", "1", "10", "100", "1,000", "10,000"]); ax.xaxis.minorticks_off(); ax.yaxis.minorticks_off()
    K.save(fig, "charts/hw-spread.svg", "Source: makers' data sheets, data/hardware_generations.csv, December 2026. The LPU and the wafer count only memory on the chip.", "Memory size and speed", "; ".join(say))


def hold():
    M = {r["model_id"]: float(r["weights_gb"]) for r in K.rows("models.csv") if r["weights_gb"]}; w = M["kimi-k3.1-pro"]; R = [(n, math.ceil(w / float(H[h]["memory_gb"])), c) for h, n, c in (("amd-mi455x", "AMD MI455X", C.MEMORY), ("nvidia-rubin", "NVIDIA Rubin", C.MEMORY), ("nvidia-b200-sxm", "NVIDIA B200", C.MEMORY), ("aws-trainium3", "AWS Trainium3", C.MEMORY), ("cerebras-wse3", "Cerebras wafer", C.COMPUTE), ("nvidia-groq3-lpu", "NVIDIA Groq 3 LPU", C.COMPUTE))]
    fig, ax = K.figure("Fast memory is small, so one model fills a hall", f"Chips needed only to hold the weights of Kimi K3.1 Pro, {w:,.0f} GB. Scale in steps of ten", h=3.5, left=.22, bottom=.08, top=.78, right=.93)
    for i, (n, v, c) in enumerate(R[::-1]):
        ax.barh(i, v, height=.6, color=c); ax.text(v * 1.08, i, f"{v:,}", va="center", fontweight="bold", fontsize=12.5)
    ax.set_xscale("log"); ax.set_xlim(1, 9000); ax.set_yticks(range(len(R)), [n for n, _, _ in R[::-1]]); ax.set_xticks([]); ax.xaxis.minorticks_off(); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/hw-hold.svg", "Source: data/models.csv and data/hardware_generations.csv, December 2026, our arithmetic. A lower limit: no room for notes and no copies.", "Chips to hold one model", "; ".join(f"{n}: {v:,}" for n, v, _ in R))


def plan():
    T = [("NVIDIA, AMD, Intel GPU", "while it runs", "Small programs start one after another. A new model runs at once, if slowly", 0), ("Google TPU, AWS Trainium", "when the server starts", "A compiler makes a program for each size of batch. The start takes minutes", 1), ("Groq LPU, Cerebras, SambaNova", "before the server starts", "A compiler lays the whole model out. A new model needs a new bundle", 2), ("Taalas", "in the factory", "The weights are metal. A new model needs a new chip", 3)]; s = SVG(960, 330, "Who plans the work, and when", "; ".join(f"{a}: {b}. {c}" for a, b, c, _ in T)); s.heading("The faster the chip, the earlier the plan", "When it is decided which part of the chip does what")
    s.line(200, 98, 932, 98, C.INK2, 2, arrow=True); s.text(200, 88, "late, flexible", 12.5, C.INK2); s.text(932, 88, "early, rigid", 12.5, C.INK2, anchor="end")
    for a, b, c, i in T:
        x = 28 + i * 230; col = C.INK; s.rect(x, 114, 214, 170, C.TINT[col], col, 1.6); s.text(x + 14, 140, a, 14, bold=True, maxw=188); s.text(x + 14, 182, b, 13.5, C.INK, True); s.text(x + 14, 206, c, 12.5, C.INK2, maxw=188)
    s.source("Source: documentation of vLLM, Google, AWS, NVIDIA and Cerebras, and Taalas' site, 2026; the grouping is ours."); s.save("svg/hw-plan.svg")


def ways():
    s = SVG(960, 372, "Three ways to share one answer between two chips", "A: one reads, one writes. The notes cross once: 0.28 GB in this example, so the cable must be wide. B: one does attention, one the experts. A small vector crosses 122 times for each token, so the cable must be quick: 8.2 microseconds at 1,000 tokens a second. C: one guesses, one checks. Only word numbers cross, about 9 kilobytes."); s.heading("Three ways to pair two chips, and three kinds of cable", "One turn on DeepSeek-V3: 4,000 new tokens to read, 1,000 to write")
    for i, (k, l, r, what, how, need, w, c) in enumerate((("A", "reads", "writes", "the notes, once", "0.28 GB", "Wide. 5.6 ms at 400 Gbit/s", 12, C.NETWORK), ("B", "attention", "experts", "a vector, 122 times for each token", "1.75 GB", "Quick. At most 8.2 µs for each hand-over", 4, C.NETWORK), ("C", "guesses", "checks", "the numbers of the words", "about 9 KB", "Almost any, if it is short", 1.5, C.NETWORK))):
        y = 78 + i * 88; s.text(28, y + 42, k, 22, bold=True); s.rect(66, y, 150, 72, C.TINT[C.COMPUTE], C.COMPUTE, 1.6); s.text(141, y + 42, l, 14.5, bold=True, anchor="middle"); s.rect(476, y, 150, 72, C.TINT[C.MEMORY], C.MEMORY, 1.6); s.text(551, y + 42, r, 14.5, bold=True, anchor="middle"); s.line(222, y + 36, 470, y + 36, c, w); s.text(346, y + 20, what, 12, C.INK, anchor="middle"); s.text(346, y + 60, how, 12.5, C.INK2, True, anchor="middle"); s.text(650, y + 32, "The cable must be", 12, C.INK2); s.text(650, y + 52, need, 13, bold=True, maxw=290)
    s.source("Source: our arithmetic from the model's published size, 2026; 61 layers, notes in 16 bits, limit for B at 1,000 tokens a second for one user."); s.save("svg/hw-ways.svg")


def table():
    E = ["vLLM", "SGLang", "TensorRT-LLM", "llama.cpp", "The maker's own"]; Y, P, X, N = "main code", "plug-in", "early", "no"; T = [("NVIDIA GPU", Y, Y, Y, Y, "TensorRT-LLM"), ("AMD GPU", Y, Y, N, Y, "ATOM"), ("Intel GPU", Y, Y, N, Y, "OpenVINO"), ("Google TPU", P, "own version", N, N, "ended, 2026"), ("AWS Trainium", P, "plug-in, early", N, N, "being replaced"), ("Huawei Ascend", P, Y, N, Y, "not checked"), ("NVIDIA Groq 3 LPX", "reads only", N, N, N, "writes, early"), ("Cerebras", "reads only", "reads only", N, N, "writes, closed"), ("SambaNova SN50", "private", N, N, N, "not checked"), ("Meta MTIA", "private", N, N, N, "private"), ("OpenAI, Microsoft", N, N, N, N, "private"), ("Apple chips", P, "source only", N, Y, "MLX")]
    s = SVG(960, 104 + len(T) * 34 + 36, "Which engine runs on which kind of chip", "; ".join(f"{r[0]}: " + ", ".join(f"{e} {v}" for e, v in zip(E, r[1:])) for r in T)); s.heading("Two engines reach almost everything, in very different states", "Text models, state of December 2026"); X0 = lambda j: 232 + j * 141
    for j, e in enumerate(E):
        s.text(X0(j) + 67, 90, e, 13, bold=True, anchor="middle")
    for i, r in enumerate(T):
        y = 100 + i * 34; s.text(28, y + 21, r[0], 13, bold=True)
        for j, v in enumerate(r[1:]):
            c = C.TINT[C.GOOD] if v in (Y, "MLX", "TensorRT-LLM") else C.SURFACE if v == N or v == "not checked" else C.TINT[C.WAIT] if v in ("ended, 2026", "being replaced") else C.TINT[C.DRAFT] if "early" in v or "only" in v else C.TINT[C.COMPUTE]; s.rect(X0(j), y, 134, 30, c, C.GRID if v == N else "none", 1, 4); s.text(X0(j) + 67, y + 20, "none found" if v == N else v, 12.5, C.INK3 if v in (N, "not checked") else C.INK, v not in (N, "not checked"), "middle")
    s.source("Source: engines' code and documents, 30 December 2026. \"Early\": called preview or experimental. \"Private\": the maker says so, no public code."); s.save("svg/hw-table.svg")


def pairs():
    O = ["B200 alone", "MI355X servers", "B200 reads, SN50 writes", "B300 servers", "GB300 rack", "Rubin rack"]; plt = __import__("matplotlib.pyplot", fromlist=["x"]); fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.3), gridspec_kw=dict(wspace=.12)); fig.subplots_adjust(top=.74, bottom=.09, left=.25, right=.95); say = []
    fig.text(.03, 1 - .32 / 4.3, "The pair beats its own readers and loses to both racks", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 4.3, "Kimi K3.1 Pro with coding agents, all tokens a second for each chip, readers and writers counted", fontsize=10.5, color=C.INK2, va="center")
    for ax, (sp, work, _) in zip(axs, pairing.points(pairing.PAIR)):
        for i, n in enumerate(O[::-1]):
            v = work if n == pairing.PAIR else pairing.at_speed(n, sp); ax.barh(i, v, height=.6, color=C.COMPUTE if n == pairing.PAIR else C.INK3); ax.text(v + 1800, i, f"{v:,.0f}", va="center", fontweight="bold", fontsize=11.5); say.append(f"{sp:.0f} tokens a second, {n}: {v:,.0f}")
        ax.set_xlim(0, 152000); ax.set_xticks([]); ax.set_yticks(range(len(O)), O[::-1] if ax is axs[0] else [""] * len(O)); ax.grid(False); ax.spines["bottom"].set_visible(False); ax.set_title(f"At {sp:.0f} tokens a second for one user", fontsize=11, loc="left", fontweight="bold")
    K.save(fig, "charts/hw-pairs.svg", "Source: InferenceX, December 2026, grade B; data/calc/mixed_pairs.csv. Rivals read from straight lines between public results. The pair was handed in by SambaNova as a preview.", "A mixed pair against other systems", "; ".join(say))


def timeline():
    P, G, V = C.COMPUTE, C.GOOD, C.NETWORK
    column_timeline("svg/hw-timeline.svg", "One reads, one writes: fifteen months", "Blue: a chip or a test. Violet: a deal between companies. Green: in service", "Timeline of paired chips from September 2025 to December 2026.",
                    [("c28-ms-cpx25", "NVIDIA announces a chip that only reads", P), ("h-groqnvidia25", "NVIDIA takes a license to Groq's chip", V), ("c28-ms-aws-cerebras26", "Trainium reads, Cerebras writes", V), ("c28-ms-lpx26", "NVIDIA shows LPX beside Rubin", P), ("p318-ms-intelsn26", "Intel GPUs read, SambaNova writes", V), ("p318-ms-sn50aa26", "A tester measures SN50 beside older GPUs", P), ("c28-ms-jalapeno-nosplit26", "OpenAI's own chip does both", P), ("c28-ms-cerebras-prod26", "AMD reads, Cerebras writes, in service", G), ("c28-ms-nvidia-cerebras26", "NVIDIA reads, Cerebras writes", V), ("c28-ms-trainium3sr26", "AWS shows its own writing chip", P), ("c28-ms-gimlet26", "GB300 and Cerebras in one service", G), ("p318-ms-sn50ix26", "A pair enters a public benchmark", P)],
                    "Source: data/milestones.csv: company announcements and InferenceX, 2025 and 2026.")


if __name__ == "__main__":
    spread(); hold(); plan(); ways(); table(); pairs(); timeline()
