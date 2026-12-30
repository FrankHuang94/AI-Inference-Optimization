"""Pictures for card 2.10, parallelism and rack-scale serving."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import palette as C
import chartkit as K
import card_charts as CC
from card_trees import tree
from svgkit import SVG
from timeline import column_timeline

sys.path.insert(0, str(K.ROOT / "scripts/calc"))
import parallel_scaling as T


def before_after():
    s = SVG(960, 430, "Four ways to divide one model over four chips",
            "One chip cannot hold the model. Copies: each of four machines holds everything. Tensor parallel: every layer is cut into four parts. Pipeline: each chip holds a quarter of the layers. Expert parallel: shared layers everywhere, experts spread out.")
    s.heading("One model, four chips, four ways to cut it", "Rows are layers. Color shows which chip holds the part. Under each drawing: what must travel between chips")
    shade = ["#0b4a94", C.COMPUTE, "#7fb4ef", "#c3dcf8"]      # four strengths of the compute color, one for each chip
    cols = [("Before: one chip", "the model does not fit, or is slow", "nothing"), ("Cut every layer", "tensor parallel", "sums, twice in each layer"), ("Cut between layers", "pipeline parallel", "one handover between stages"), ("Spread the experts", "expert parallel", "each token goes to its expert")]
    for i, (t, sub, net) in enumerate(cols):
        x = 28 + i * 231; w = 211; s.rect(x, 80, w, 290, C.PANEL); s.text(x + w / 2, 104, t, 14, bold=True, anchor="middle"); s.text(x + w / 2, 122, sub, 12, C.INK2, anchor="middle")
        for l in range(8):
            y = 138 + l * 22
            if i == 0:
                s.rect(x + 20, y, 171, 18, C.WAIT, r=3)
            elif i == 1:
                for c in range(4):
                    s.rect(x + 20 + c * 43.2, y, 41, 18, shade[c], r=3)
            elif i == 2:
                s.rect(x + 20, y, 171, 18, shade[l // 2], r=3)
            elif l % 2 == 0:
                for c in range(4):
                    s.rect(x + 20 + c * 43.2, y, 41, 18, "#ffffff", shade[c], 1.6, 3)
            else:
                for c in range(8):
                    s.rect(x + 20 + c * 21.6, y, 19.6, 18, shade[c // 2], r=3)
        s.text(x + w / 2, 334, "between chips:", 12, C.INK2, anchor="middle"); s.text(x + w / 2, 352, net, 12.5, bold=True, anchor="middle", maxw=w - 8)
    s.legend([(shade[c], f"chip {c + 1}") for c in range(4)], 28, 394)
    s.text(380, 394, "White with a colored edge: small shared layers, a copy on every chip", 12.5, C.INK2)
    s.source("Source: schematic after Megatron-LM (2019), GPipe (2018), GShard (2020) and Pope et al. (2022).")
    s.save("svg/par-four-ways.svg")


def animation():
    s = SVG(960, 366, "Twice the chips halve the arithmetic and not the talking",
            "Four chips and eight chips work on the same six layers. Each layer is arithmetic followed by an exchange. With eight chips the arithmetic takes half as long, the exchange as long as before, so the whole is 1.5 times faster and not 2.")
    s.heading("Twice the chips halve the arithmetic, and the talking stays", "The same six layers. After each layer, all chips must add up their partial results")
    rows = [("4 chips", 80, 40, 110), ("8 chips", 40, 40, 210)]; n = 6; end = 720

    def draw(i):
        t = (i + 1) * 90
        for name, a, b, y in rows:
            s.text(28, y + 24, name, 14, bold=True); s.rect(110, y, end, 38, C.PANEL, r=4); x = 0
            for l in range(n):
                for w, c in ((a, C.COMPUTE), (b, C.NETWORK)):
                    d = max(0, min(w, t - x))
                    if d > 0:
                        s.rect(110 + x, y, max(d - 1.5, .5), 38, c, r=3)
                    x += w
            if t >= x:
                s.text(110 + x, y - 8, f"done after {x} units", 13, C.INK, True, "end")
        s.line(110 + min(t, end), 92, 110 + min(t, end), 262, C.INK2, 1.4, "5 4")
        s.rect(28, 290, 904, 34, C.PANEL); s.text(42, 312, ["Each layer starts with arithmetic.", "Then the chips exchange their partial sums.", "Eight chips spend half of their time talking.", "Four chips spend a third.", "Eight chips are done first.", "They finish 1.5 times sooner, not 2.", "The share of talking grows with every doubling.", "The share of talking grows with every doubling."][i], 14)
    s.frames(draw, 8, 1.2)
    s.legend([(C.COMPUTE, "arithmetic"), (C.NETWORK, "exchange")], 700, 86)
    s.source("Source: schematic of tensor parallelism, this repo, December 2026. Units are illustrative.")
    s.save("anim/parallel-talking.svg")


def timeline():
    P, E, X = C.COMPUTE, C.GOOD, C.MONEY
    column_timeline("svg/par-timeline.svg", "Every way of cutting a model is years old. The rack made wide cuts pay", "Blue: paper. Green: software. Orange: chip, product or live service.",
                    "Timeline of parallel serving from 2018 to November 2026.",
                    [("c210-ms-pipedream18", "PipeDream cuts between layers", P), ("c210-ms-meshtf18", "Google cuts every layer", P), ("c210-ms-megatron19", "Megatron-LM makes it simple", E), ("h-pope22", "Google computes the best layout", P), ("c210-ms-vllm-tp23", "vLLM cuts every layer", E),
                     ("c210-ms-nvl72-24", "GB200: 72 chips, one fast network", X), ("c210-ms-metacp24", "Meta shares one long prompt", P), ("c210-ms-cm384-25", "Huawei writes with 160 chips", P), ("c210-ms-helix25", "Helix shares the notes, then the model", P), ("c210-ms-vllm-dcp25", "vLLM shares the notes", E),
                     ("c210-ms-aic26", "NVIDIA picks layouts by computer", E), ("c210-ms-pplx26", "Perplexity: 4 chips read, 16 write", X), ("c210-ms-tilert26", "8 chips beat a rack for one user", E), ("c210-ms-elastic26", "vLLM adds chips without a stop", E), ("c210-ms-mistral26", "Mistral: the rack is the unit", X)],
                    "Source: data/milestones.csv: papers, tagged code and company posts, 2018 to 2026.")


def family():
    tree("svg/par-family-tree.svg", "Five ways to share the work, and all of them are alive", "Each row is one idea. The last box says where it stands in December 2026",
         "Five branches: whole copies, cut between layers, cut every layer, share the text, spread the experts.",
         [("Whole copies", [("2023", "AlpaServe")], "good", "the default for models that fit"),
          ("Cut between layers", [("June 2018", "PipeDream"), ("Nov 2018", "GPipe"), ("Jan 2026", "SGLang, for reading")], "new", "back again, for long prompts"),
          ("Cut every layer", [("Nov 2018", "Mesh"), ("Aug 2019", "Megatron-LM"), ("June 2023", "vLLM")], "good", "standard, 2 to 16 chips"),
          ("Share the text", [("Oct 2023", "Ring Attention"), ("Nov 2024", "Meta"), ("July 2025", "Helix"), ("2025, 2026", "vLLM, SGLang")], "new", "new in the main engines"),
          ("Spread the experts", [("2022", "DeepSpeed"), ("2025", "Main engines"), ("May 2026", "16 of 72 chips")], "good", "standard for expert models")],
         "Source: papers and tagged code in data/milestones.csv, rows c210 and c29.")


def scaling():
    a, b = T.fit("b200"); sp = T.speeds("b200"); fig, ax = K.figure("One part of the work divides. The other does not", "Milliseconds for each written token. Llama 3.3 70B on B200, four users", h=4.6, left=.08, bottom=.13, top=.75, right=.96); say = []
    for i, n in enumerate(T.CHIPS):
        ax.bar(i, b, width=.55, color=C.BAD); ax.bar(i, a / n, bottom=b, width=.55, color=C.COMPUTE)
        ax.text(i, b / 2, f"{b:.1f}", ha="center", va="center", color="white", fontweight="bold")
        if a / n > 1.2: ax.text(i, b + a / n / 2, f"{a / n:.1f}", ha="center", va="center", color="white", fontweight="bold")
        t = 1000 / sp[n]; ax.plot([i - .36, i + .36], [t, t], color=C.INK, lw=2.5); ax.text(i, max(t, b + a / n) + .45, f"{t:.1f} ms, {sp[n] / sp[1]:.2f}× as fast" if n > 1 else f"{t:.1f} ms", ha="center", fontweight="bold")
        say.append(f"{n} chips: rule {a / n + b:.1f} ms, measured {t:.1f} ms, {sp[n] / sp[1]:.2f} times as fast")
    ax.set_xticks(range(4), ["1 chip"] + [f"{n} chips" for n in T.CHIPS[1:]]); ax.set_ylim(0, 19); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=C.COMPUTE, label="divides over the chips"), K.plt.Rectangle((0, 0), 1, 1, color=C.BAD, label="does not divide"), K.plt.Line2D([], [], color=C.INK, lw=2.5, label="measured")], loc="upper left", bbox_to_anchor=(.02, .85), ncols=3, fontsize=10)
    K.save(fig, "charts/par-scaling.svg", "Source: InferenceX, October 2025, medians of about 24 days, 8-bit, 8,192 tokens in, grade A. The rule is fitted to 1 and 8 chips: scripts/calc/parallel_scaling.py.", "Time per token by number of chips", "; ".join(say))


def crossover():
    w = (2, 4, 8, 16); work = [K.bench(f"c210-bm-pplx-work-{n}") for n in w]; talk = [K.bench(f"c210-bm-pplx-talk-{n}") for n in w]
    fig, ax = K.figure("Work shrinks with every chip. Talk grows", "Microseconds for one expert layer of Qwen3 235B on a GB200 rack, while writing", h=4.4, left=.08, bottom=.18, right=.84)
    for y, c, n in ((work, C.COMPUTE, "work"), (talk, C.NETWORK, "talk"), ([p + q for p, q in zip(work, talk)], C.INK, "both")):
        ax.plot(range(4), y, color=c, marker="o", ms=8, mec="white", lw=2.6); ax.text(3.08, y[-1], f"{n}: {y[-1]:.0f}", va="center", fontweight="bold")
        for i, v in enumerate(y[:-1]): ax.text(i, v + (7 if n != "talk" else -17), f"{v:.0f}", ha="center", fontsize=10.5)
    ax.set_xticks(range(4), [f"{n} chips" for n in w]); ax.set_xlim(-.15, 3.05); ax.set_ylim(0, 225); ax.set_yticks([0, 50, 100, 150, 200])
    K.save(fig, "charts/par-crossover.svg", "Source: Perplexity, May 2026, figures 5 and 6, grade D: its own engine, version not stated. Tests of single programs, not of the whole model.", "Work and talk by number of chips", "; ".join(f"{n} chips: work {a:.0f}, talk {b:.0f}" for n, a, b in zip(w, work, talk)))


def widths():
    fig, ax = K.figure("The best width depends on the speed that you promise", "Output of one chip against the speed that each user gets. Llama 3.3 70B on B200", h=4.7, left=.1, bottom=.16, right=.95); say = []
    for n, c in zip(T.CHIPS, (C.WAIT, "#7fb4ef", C.COMPUTE, "#0b4a94")):
        p = sorted((float(r["speed_per_user_tps"]), float(r["output_tps_per_gpu"])) for r in K.rows("curves.csv") if r["curve_id"] == f"c210-cv-l70-b200-{n}")
        ax.plot([q[0] for q in p], [q[1] for q in p], color=c, marker="o", ms=7, mec="white"); x, y = p[0]; ax.text(x - 3, y, f"{n} chip{'s' if n > 1 else ''}", fontweight="bold", va="center", ha="right"); say.append(f"{n}: " + ", ".join(f"{b:.0f} at {a:.0f}" for a, b in p))
    ax.set_xlabel("Tokens a second for each user"); ax.set_ylabel("Output tokens a second per chip"); ax.set_ylim(0, None); ax.set_xlim(-8, 165); ax.set_xticks([0, 25, 50, 75, 100, 125, 150]); ax.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}")
    K.save(fig, "charts/par-widths.svg", "Source: InferenceX, October 2025, one day, TensorRT-LLM, 8-bit, 8,192 tokens in, 1,024 out, grade A. Points in data/curves.csv, c210-cv-l70.", "Output per chip against speed per user for 1, 2, 4 and 8 chips", "; ".join(say))


def rack():
    x = (25, 75, 125, 200, 275); y = [K.bench(f"c210-bm-ix-r1-rack-{v}", "gain_x") for v in x]
    fig, ax = K.figure("A rack wins big in the middle, and little at either end", "Output for each chip, 72-chip rack against 8-chip servers. DeepSeek R1, equal speed for each user", h=4.3, left=.08, bottom=.19)
    ax.bar(range(5), y, width=.56, color=[C.GOOD if v >= 1 else C.BAD for v in y])
    for i, v in enumerate(y): ax.text(i, v + .1 if v >= 1 else v - .12, f"{v:.2f}×", ha="center", va="bottom" if v >= 1 else "top", color=C.INK if v >= 1 else "white", fontweight="bold")
    ax.axhline(1, color=C.INK2, lw=1.3, ls=(0, (6, 4)), zorder=0); ax.set_xticks(range(5), x); ax.set_ylim(0, 5); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.set_xlabel("Tokens a second for each user")
    K.save(fig, "charts/par-rack.svg", "Source: InferenceX, GB200 (23 March 2026) and B200 (29 January 2026), 4-bit, with speculation, 1,024 tokens in and out, grade B: different days.", "Rack against servers by speed per user", "; ".join(f"{a} tokens/s: {b:.2f} times" for a, b in zip(x, y)))


def evidence():
    CC.evidence("charts/par-evidence.svg", "Spreading helps until the model, the chip or the network says no", "Change against fewer chips or a smaller system. Letter is the evidence grade.",
                [("", [("c210-bm-ix-l70-b200-8", "Speed: 8 B200 against 1, 70B model"), ("c210-bm-ix-goss-b200-8", "Speed: 8 B200 against 1, small expert model"), ("c210-bm-ix-r1-b200-floor", "Speed: 8 B200 against 4, one user"), ("c210-bm-ix-l70-h200-8slower", "Speed: 8 H200 against 4, 128 users")]),
                 ("", [("c210-bm-mlperf60-r1-int", "Per chip: 72 against 8, strict limit"), ("c210-bm-ix-v41-rack-150", "Per chip: rack, 552-billion model"), ("c210-bm-mlperf61-r1-off-8v72", "Per chip: 72 against 8, no limit"), ("c210-bm-ix-m3-rack-135", "Per chip: rack, 428-billion model"), ("c210-bm-pplx-h200-16", "Per chip: 16 against 8, over two servers")])],
                "Source: data/benchmarks.csv, 2025 and 2026. Loads differ; conditions are in the table on the page.", left=.38, log=True)


def case():
    b = lambda k: K.bench("c210-bm-blast-" + k)
    CC.hbars("charts/par-case.svg", "Wider groups serve more users, and lose more of them at once", "Agent sessions that stop if one tray of four chips fails. DeepSeek V4.1 Flash on 32 GB300 chips", [("One group of 16 chips, 7,600 sessions", b("wide"), C.BAD), ("Eight groups of 4 chips, 2,560 sessions", b("narrow"), C.WAIT)],
             "Source: our reading of two published layouts, InferenceX, December 2026, grade B. Not a measured failure.", fmt="{:,.0f}", left=.4, h=2.8)


def steps():
    g = [K.bench("c210-bm-sgl-" + k) for k in ("h100", "rack-jun", "rack-sep", "rack-4bit")]
    CC.hbars("charts/par-steps.svg", "Behind a 4.8 times gain: a faster chip, better code and smaller numbers", "Tokens written each second by one chip. SGLang, DeepSeek R1, 2,000 tokens in", [("H100 servers, May 2025", g[0], C.WAIT), ("GB200 rack, June 2025", g[1], C.COMPUTE), ("Same, better software, September 2025", g[2], C.COMPUTE), ("Same, with 4-bit experts", g[3], C.GOOD)],
             "Source: LMSYS posts of 5 May, 16 June and 25 September 2025, grade D: engine versions not stated.", fmt="{:,.0f}", left=.35)


def cancel():
    x = (1, 2, 4, 8); n = K.rows("benchmarks.csv"); import re
    t = [r for r in n if r["benchmark_id"] == "c210-bm-ix-l70-4bit-1chip"][0]["notes"]; y = [float(re.search(rf"{v} chips? ([\d.]+)x", t).group(1)) for v in x]
    fig, ax = K.figure("4-bit weights help one chip, and do nothing for eight", "Speed for each user, 4-bit against 8-bit weights. Llama 3.3 70B on B200, four users", h=4.1, left=.08, bottom=.13, right=.96)
    ax.bar(range(4), y, width=.55, color=[C.GOOD if v >= 1 else C.BAD for v in y])
    for i, v in enumerate(y): ax.text(i, v + .03 if v >= 1 else v - .04, f"{v:.2f}×", ha="center", va="bottom" if v >= 1 else "top", color=C.INK if v >= 1 else "white", fontweight="bold")
    ax.axhline(1, color=C.INK2, lw=1.3, ls=(0, (6, 4)), zorder=0); ax.set_xticks(range(4), ["1 chip", "2 chips", "4 chips", "8 chips"]); ax.set_ylim(0, 1.45); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/par-cancel.svg", "Source: InferenceX, October 2025, medians of daily runs, TensorRT-LLM, 8,192 tokens in, 1,024 out, grade A.", "Gain of 4-bit weights by number of chips", "; ".join(f"{a} chips: {b:.2f} times" for a, b in zip(x, y)))


def adoption():
    CC.adoption("charts/par-adoption.svg", "From paper to vLLM in 55 months. Shared notes took two", "Months after Mesh-TensorFlow, 5 November 2018",
                [("c210-ms-meshtf18", "Paper"), ("c210-ms-megatron19", "Megatron-LM,\nopen code"), ("h-dsinference21", "DeepSpeed,\nfor serving"), ("c210-ms-vllm-tp23", "In vLLM"), ("c210-ms-vllm-dcp25", "Shared notes\nin vLLM")], "Source: data/milestones.csv: papers and tagged code, 2018 to 2025.")


if __name__ == "__main__":
    before_after(); animation(); timeline(); family(); scaling(); crossover(); widths(); rack(); evidence(); case(); steps(); cancel(); adoption()
