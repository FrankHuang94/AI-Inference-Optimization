"""Pictures for card 2.13, pruning, sparsity and distillation."""
import random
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
import expert_pruning as T


def grid(s, x, y, cols, rows, keep, size=17, gap=3, done=None, color=C.COMPUTE):
    for r in range(rows):
        for c in range(cols):
            k = r * cols + c; full = keep(r, c); hit = done is not None and k < done
            fill = (color if hit else C.TINT[color]) if full else ("#ffffff" if not hit else C.TINT[C.WAIT])
            s.rect(x + c * (size + gap), y + r * (size + gap), size, size, fill, color if full else C.WAIT, 1.1, 3, "" if full else "2 3")


def before_after():
    rnd = random.Random(4); holes = {(r, c) for r in range(8) for c in range(8) if rnd.random() < .5}
    s = SVG(960, 386, "Three ways to a smaller model", "The original model as a grid of 64 weights. Pruning single weights leaves a grid of the same size with holes. Pruning whole rows and columns leaves a smaller full grid. Distillation trains a new, smaller model on the answers of the large one.")
    s.heading("Holes save little. A smaller grid saves work", "Each square is a weight. A chip works through the whole grid, holes included, unless it was built to skip them")
    cols = [("Before", "the full model", "64 steps"), ("Prune single weights", "half are zero, at random places", "still 64 steps on a normal chip"), ("Prune whole parts", "drop rows, heads or layers", "36 steps"), ("Distill", "learn from the large model", "25 steps")]
    for i, (t, sub, st) in enumerate(cols):
        x = 28 + i * 231; w = 211; s.rect(x, 80, w, 262, C.PANEL); s.text(x + w / 2, 104, t, 14, bold=True, anchor="middle"); s.text(x + w / 2, 123, sub, 12, C.INK2, anchor="middle", maxw=w - 12)
        if i == 0:
            grid(s, x + 27, 144, 8, 8, lambda r, c: True)
        elif i == 1:
            grid(s, x + 27, 144, 8, 8, lambda r, c: (r, c) not in holes)
        elif i == 2:
            grid(s, x + 27, 144, 8, 8, lambda r, c: False); grid(s, x + 27, 144, 6, 6, lambda r, c: True)
        else:
            s.rect(x + 24, 150, 72, 72, C.TINT[C.COMPUTE], C.COMPUTE, 1.4); s.text(x + 60, 190, "teacher", 12.5, bold=True, anchor="middle"); s.path(f"M{x + 60},226 C{x + 60},262 {x + 74},270 {x + 92},270", C.INK2, 1.8, arrow=True); s.text(x + 20, 296, "its answers", 12, C.INK2)
            grid(s, x + 98, 218, 5, 5, lambda r, c: True)
        s.text(x + w / 2, 330, st, 12.5, bold=True, anchor="middle")
    s.source("Source: schematic, this repo, after SparseGPT (January 2023), Minitron (July 2024) and Hinton et al. (March 2015).")
    s.save("svg/slim-before-after.svg")


def animation():
    rnd = random.Random(9); holes = {(r, c) for r in range(8) for c in range(8) if rnd.random() < .5}
    s = SVG(960, 372, "A chip walks through holes as slowly as through weights", "Two grids are processed at the same rate. The left has 64 places of which half are empty, and takes 64 steps. The right has 32 full places and takes 32 steps. Both have the same number of real weights.")
    s.heading("Both have 32 weights. Only one is faster", "A normal chip multiplies row by row and does not look for zeros")
    steps = [0, 8, 16, 24, 32, 40, 48, 56, 64]

    def draw(i):
        k = steps[i]
        s.text(100, 96, "Half the weights are zero", 14, bold=True); grid(s, 100, 110, 8, 8, lambda r, c: (r, c) not in holes, 21, 3, k)
        s.text(560, 96, "Half the rows are gone", 14, bold=True); grid(s, 560, 110, 8, 4, lambda r, c: True, 21, 3, min(k, 32))
        s.text(310, 200, f"{k} of 64 steps", 14, bold=True); s.text(770, 200, f"{min(k, 32)} of 32 steps", 14, bold=True)
        if k >= 32:
            s.text(770, 222, "✓ done", 14, C.GOOD, True)
        if k >= 64:
            s.text(310, 222, "✓ done", 14, C.GOOD, True)
    s.frames(draw, len(steps), 1.0)
    s.source("Source: schematic, this repo, December 2026. Some chips can skip zeros in fixed patterns; see the card.")
    s.save("anim/slim-holes.svg")


def timeline():
    P, E, X, O = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/slim-timeline.svg", "Thirty-eight years of pruning, and the teacher that made it work", "Blue: paper. Green: software. Orange: product. Red: removed or closed.",
                    "Timeline of pruning and distillation from 1988 to December 2026.",
                    [("c213-ms-skeleton88", "Skeletonization removes idle units", P), ("c213-ms-obd89", "Optimal Brain Damage", P), ("c213-ms-bucila06", "Cornell: a small model copies many", P), ("c213-ms-hinton15", "Google names it distillation", P), ("c213-ms-distilbert19", "DistilBERT: 40% smaller", E),
                     ("c213-ms-sparsegpt23", "SparseGPT: half the weights to zero", P), ("c213-ms-gkd23", "The teacher corrects the student's text", P), ("c213-ms-minitron24", "Minitron: prune, then teach", P), ("c213-ms-vllm-24-add", "vLLM learns to skip zeros", E), ("c213-ms-r1distill25", "DeepSeek's six small R1 models", O),
                     ("c213-ms-reap25", "REAP deletes whole experts", P), ("c213-ms-vllm-24-gone", "vLLM deletes its code for zeros", X), ("c213-ms-dsv4-opd26", "DeepSeek V4 learns from ten teachers", P), ("c213-ms-llmc-reap26", "Expert pruning in vLLM's toolkit", E), ("c213-ms-oai-ft-gone26", "OpenAI closes self-serve tuning", X)],
                    "Source: data/milestones.csv: papers, tagged code and company notices, 1988 to 2026.")


def family():
    tree("svg/slim-family-tree.svg", "Four ways to make a model smaller", "Each row is one idea. The last box says where it stands in December 2026",
         "Four branches. Set single weights to zero: removed from vLLM. Cut rows and layers: used at NVIDIA. Delete experts: new. Learn from a teacher: common, mostly to add skills.",
         [("Zeros", [("1989", "Brain Damage"), ("Jan 2023", "SparseGPT"), ("Dec 2024", "2:4 zeros in vLLM")], "bad", "removed from vLLM in April 2026"),
          ("Rows and layers", [("Oct 2023", "Sheared LLaMA"), ("July 2024", "Minitron")], "wait", "in use at NVIDIA; needs training"),
          ("Whole experts", [("June 2022", "Task pruning"), ("Oct 2025", "REAP"), ("Nov 2026", "MoNe in vLLM")], "new", "new; for models that do not fit"),
          ("A teacher", [("2006", "Cornell"), ("March 2015", "Distillation"), ("June 2023", "Correct the student"), ("April 2026", "Many teachers")], "good", "common, mostly to add skills")],
         "Source: papers and tagged code in data/milestones.csv and data/framework_features.csv, rows c213.")


def teacher():
    b = lambda k: K.bench("c213-bm-teach-" + k)
    CC.hbars("charts/slim-teacher.svg", "A pruned model is broken until the original teaches it again", "Average of eight tests, percent right. Nemotron 3 Nano, cut from 31.6 to 22 billion weights", [("Pruned, not taught", b("cut"), C.BAD), ("After 2.5 billion tokens of teaching", b("some"), C.DRAFT), ("After 100 billion tokens", b("full"), C.GOOD), ("The original", b("orig"), C.WAIT)],
             "Source: NVIDIA Model Optimizer tutorial, December 2026, grade C: the maker's own test, with its commands published.", fmt="{:.1f}", left=.33)


def busy():
    import numpy as np
    x = np.array([1, 2, 4, 8, 16, 32, 64, 128])
    fig, ax = K.figure("One user needs four experts either way. A crowd needs them all", "Different experts fetched for one step, if all are equally popular. 4 of them for each token", h=4.4, left=.08, bottom=.18, right=.8)
    for n, c, st in ((64, C.WAIT, "-"), (48, C.MEMORY, "-")):
        y = [T.fetched(v, n) for v in x]; ax.plot(x, y, color=c, ls=st, marker="o", ms=7, mec="white"); ax.text(136, y[-1], f"{'all 64' if n == 64 else '48 left'}: {y[-1]:.0f}", va="center", fontweight="bold")
    ax.text(1.1, 8, "4 and 4", fontweight="bold", va="center"); ax.set_xscale("log", base=2); ax.set_xlim(.9, 130); ax.set_ylim(0, 70); ax.set_xticks(x, [str(v) for v in x]); ax.set_yticks([0, 20, 40, 60]); ax.set_xlabel("Users writing at once")
    K.save(fig, "charts/slim-busy.svg", "Source: scripts/calc/expert_pruning.py, December 2026, a formula: experts x (1 - (1 - used / experts) ^ users). Real traffic is uneven and needs somewhat fewer.", "Experts fetched against users", "; ".join(f"{n} experts: " + ", ".join(f"{T.fetched(v, n):.0f} at {v}" for v in (1, 8, 32, 128)) for n in (64, 48)))


def worked():
    fig, ax = K.figure("Fewer bytes to fetch, and part of that arrives as speed", "Gain over the full GLM-4.7-Flash. One H100, 128 prompts at once", h=4.1, left=.08, bottom=.17, right=.96, top=.74)
    say = []
    for i, s in enumerate((25, 50)):
        a, b = T.cut(s)
        for d, v, c in ((-.18, a, C.TINT[C.MEMORY]), (.18, b, C.COMPUTE)):
            ax.bar(i + d, v, width=.33, color=c, edgecolor=C.MEMORY if d < 0 else "none"); ax.text(i + d, v + .03, f"{v:.2f}×", ha="center", fontweight="bold")
        say.append(f"{s}% of experts deleted: {a:.2f} times fewer bytes, {b:.2f} times the speed")
    ax.axhline(1, color=C.INK2, lw=1.3, ls=(0, (6, 4))); ax.set_xticks([0, 1], ["25% of experts deleted", "50% of experts deleted"]); ax.set_ylim(0, 2.2); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, facecolor=c, edgecolor=e, label=l) for c, e, l in ((C.TINT[C.MEMORY], C.MEMORY, "if time followed the bytes"), (C.COMPUTE, C.COMPUTE, "measured"))], loc="upper left", bbox_to_anchor=(.02, .84), ncols=2, fontsize=10)
    K.save(fig, "charts/slim-worked.svg", "Source: engineers of Red Hat and of the pruning toolkit, August 2026, grade C: one run, engine version not stated. Rows c213-bm-glm47f in data/benchmarks.csv.", "Bytes saved against speed gained", "; ".join(say))


def together():
    g = lambda k: K.bench(f"c213-bm-nem3nano-{k}", "gain_x"); it = [("Pruned and\ntaught", g("prune"), C.COMPUTE), ("8-bit\nformat", g("fp8"), C.COMPUTE), ("Multiplied", g("prune") * g("fp8"), "none"), ("Both,\nmeasured", g("both"), C.GOOD)]
    fig, ax = K.figure("Two gains of about 2 make 2.6, not 4.4", "Written tokens a second against the original in 16 bits. Nemotron 3 Nano, one H100", h=4.1, left=.08, bottom=.2, right=.96)
    for i, (n, v, c) in enumerate(it):
        ax.bar(i, v, width=.58, color=c if c != "none" else "white", edgecolor=C.WAIT if c == "none" else "none", ls=(0, (4, 3)) if c == "none" else "-", lw=1.5); ax.text(i, v + .08, f"{v:.2f}×", ha="center", fontweight="bold", color=C.INK2 if c == "none" else C.INK)
    ax.axhline(1, color=C.INK2, lw=1.3, ls=(0, (6, 4))); ax.set_xticks(range(4), [q[0] for q in it]); ax.set_ylim(0, 5); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/slim-together.svg", "Source: NVIDIA Model Optimizer tutorial, December 2026, grade C; 32,768 tokens in, 1,024 out. The 8-bit runs also use an 8-bit cache.", "Pruning and 8-bit, alone and together", "; ".join(f"{n.replace(chr(10), ' ')}: {v:.2f} times" for n, v, _ in it))


def evidence():
    CC.evidence("charts/slim-evidence.svg", "Large cuts of shape pay. Small cuts and zeros gain little", "Speed against the uncut model on the same chip and engine. Letter is the evidence grade.",
                [("", [("c213-bm-nem3nano-prune", "Pruned and taught: Nemotron 3 Nano"), ("c213-bm-glm47f-reap50", "Half of the experts: GLM-4.7-Flash"), ("c213-bm-moonlight-reap50", "Half of the experts: Moonlight"), ("c213-bm-linkedin-pruned", "Rows and layers: LinkedIn's ranker")]),
                 ("", [("c213-bm-wanda-24-own", "Half zeros in a fixed pattern, own test"), ("c213-bm-sheared-wanda24", "Half zeros, tested by a rival"), ("c213-bm-minitron7b", "14% smaller, fewer layers"), ("c213-bm-puzzletron7b", "14% smaller, all layers kept")])],
                "Source: data/benchmarks.csv, 2023 to 2026. Loads differ; conditions are in the table on the page.", left=.38, xmax=2.3)


def count():
    n = [r["teacher"] for r in K.rows("model_teachers.csv")]; b = lambda k: n.count(k) if k != "pruned" else sum(r["pruned"] == "yes" for r in K.rows("model_teachers.csv"))
    CC.hbars("charts/slim-count.svg", "Teachers are common, mostly to add skills. Nobody reports a cut", "The 20 most used open models, December 2026, by what their makers write", [("Distilled, says the maker", b("yes"), C.GOOD), ("Distilled, says a report on the family", b("family"), C.TINT[C.GOOD]), ("Nothing found", b("not_found"), C.WAIT), ("Pruned, says the maker", b("pruned"), C.BAD)],
             "Source: our reading of 20 model cards and the reports they cite, 30 December 2026: data/model_teachers.csv. Silence is not a denial.", fmt="{:.0f}", left=.34)


def language():
    b = lambda k: K.bench("c213-bm-lang-" + k)
    CC.hbars("charts/slim-language.svg", "Experts that English does not use may be the ones Lithuanian needs", "Points lost on a reading test after 25% of the experts were deleted, chosen with English text", [("English", b("en"), C.WAIT), ("Lithuanian", b("lt"), C.BAD)], "Source: Hostinger (arXiv 2611.07654), November 2026, grade B: median of four models.", fmt="{:.1f}", left=.16, h=2.8)


def case():
    CC.hbars("charts/slim-case.svg", "The cut gave 27%. Shorter texts gave the rest", "Job adverts scored each second by one H100. LinkedIn's ranking model", [("600 million weights, full texts", K.bench("c213-bm-linkedin-base"), C.WAIT), ("Pruned to 375 million", K.bench("c213-bm-linkedin-pruned"), C.COMPUTE), ("Pruned, and texts of 220 tokens, not 900", K.bench("c213-bm-linkedin-both"), C.GOOD)],
             "Source: LinkedIn (arXiv 2510.22101), table 7, October 2025, grade C: number format not stated.", fmt="{:,.0f}", left=.37, h=3.3)


def adoption():
    CC.adoption("charts/slim-adoption.svg", "Skipping zeros took 44 months to arrive and 15 to be removed", "Months after NVIDIA described the pattern of two zeros in every four weights, 16 April 2021",
                [("c213-ms-nm21", "Described"), ("c213-ms-sparsegpt23", "SparseGPT"), ("c213-ms-vllm-24-add", "In vLLM"), ("c213-ms-vllm-24-gone", "Out of vLLM"), ("c213-ms-llmc-sparse-gone26", "Out of the\ntoolkit")], "Source: data/milestones.csv: papers and tagged code, 2021 to 2026.", gone=("c213-ms-vllm-24-gone", "c213-ms-llmc-sparse-gone26"))


if __name__ == "__main__":
    before_after(); animation(); timeline(); family(); teacher(); busy(); worked(); together(); evidence(); count(); language(); case(); adoption()
