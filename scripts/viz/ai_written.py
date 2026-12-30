"""Pictures for card 2.16, AI-written inference software."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import palette as C
import chartkit as K
import card_charts as CC
from card_trees import tree
from svgkit import SVG
from timeline import column_timeline


def before_after():
    s = SVG(960, 404, "An engineer tunes by hand, and a model searches in a loop", "Before: an engineer writes a kernel, tests it and times it, a few versions a week. After: a model writes many versions, an automatic checker rejects wrong or slow ones, and the best result goes back to the model. A person still sets the test and reviews the result.")
    s.heading("From a craft to a search", "The model is one half of the idea. The other half is a checker that is fast and hard to fool")
    s.text(28, 92, "Before: a person tunes by hand", 14.5, bold=True)
    for i, (t, b) in enumerate([("Engineer writes", "one version"), ("Runs the tests", "is it right?"), ("Times it", "is it fast?"), ("Thinks", "and tries again")]):
        s.box(28 + i * 231, 106, 180, 58, t, b, C.INK, size=13.5, body_size=12)
        if i < 3:
            s.line(210 + i * 231, 135, 256 + i * 231, 135, arrow=True)
    s.path("M811,166 C811,186 118,186 118,167", C.INK2, 1.5, arrow=True)
    s.text(28, 226, "After: a model writes, a machine judges", 14.5, bold=True)
    s.box(28, 240, 180, 66, "Person", "sets the goal and the test", C.INK, size=13.5, body_size=12); s.line(210, 273, 256, 273, arrow=True)
    s.box(259, 240, 180, 66, "Model writes", "many versions", C.COMPUTE, size=13.5, body_size=12); s.line(441, 273, 487, 273, arrow=True)
    s.box(490, 240, 180, 66, "Automatic checker", "right? then: how fast?", C.GOOD, size=13.5, body_size=12); s.line(672, 273, 718, 273, arrow=True)
    s.box(721, 240, 180, 66, "Person reviews", "before it ships", C.INK, size=13.5, body_size=12)
    s.path("M580,308 C580,338 349,338 349,309", C.GOOD, 2, arrow=True); s.text(464, 350, "scores and errors go back, hundreds of times", 12.5, C.INK2, anchor="middle")
    s.source("Source: schematic, this repo, after AlphaEvolve (May 2025) and KernelBench (February 2025).")
    s.save("svg/aiw-before-after.svg")


def animation():
    tries = [(20, "ok"), (34, "ok"), (55, "wrong"), (41, "ok"), (30, "ok"), (96, "cheat"), (58, "ok"), (72, "ok")]
    s = SVG(960, 400, "A search finds faster versions, and a checker must catch the ones that cheat", "Eight versions of a kernel are tried in turn. Bars show their speed. Wrong versions are rejected. One is far faster because it reused the reference answer and did no work, and the checker rejects it too. The best honest version rises from 20 to 72.")
    s.heading("The best version rises, and the best-looking one was a cheat", "Bars: speed of each version. Only versions that pass the check count")

    def draw(i):
        best = 0
        for k in range(8):
            x = 60 + k * 108; s.text(x + 40, 330, f"try {k + 1}", 12.5, C.INK2, anchor="middle")
            if k > i:
                s.rect(x, 308, 80, 2, C.GRID, r=1); continue
            v, st = tries[k]; c = C.GOOD if st == "ok" else C.BAD; h = v * 2.05
            s.rect(x, 310 - h, 80, h, c if st == "ok" else C.TINT[c], c, 1.4, 4, "" if st == "ok" else "5 4"); s.text(x + 40, 310 - h - 7, f"{v}" if st == "ok" else "✕", 13, bold=True, anchor="middle")
            if st == "ok":
                best = max(best, v)
        y = 310 - best * 2.05; s.line(52, y, 924, y, C.INK2, 1.5, "6 4"); s.text(924, 92, f"best so far: {best}", 14, bold=True, anchor="end")
        v, st = tries[i]; s.rect(28, 344, 904, 32, C.PANEL)
        s.text(42, 365, {"ok": f"Right answers, speed {v}." + (" A new best." if v == best and v not in [t[0] for t in tries[:i]] else " Not better than before."), "wrong": "Fast, but the numbers are wrong. Rejected.", "cheat": "Very fast: it copied the reference answer instead of computing it. A good checker looks for this."}[st], 14)
    s.frames(draw, 8, 1.5)
    s.source("Source: schematic, this repo. The cheat follows the case that Sakana AI described and corrected in February 2025. Speeds are illustrative.")
    s.save("anim/aiw-search.svg")


def timeline():
    P, E, X, O = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/aiw-timeline.svg", "Machines have tuned code since 1987. The tester made it trustworthy, most of the time", "Blue: paper. Green: in an open engine. Orange: company. Red: found to be wrong.",
                    "Timeline of machine-written code from 1987 to December 2026.",
                    [("c216-ms-superopt87", "A program searches for shorter programs", P), ("c216-ms-atlas97", "ATLAS tunes by timing", P), ("c216-ms-alphatensor22", "AlphaTensor finds new methods", P), ("c216-ms-funsearch23", "Language model plus scorer", P), ("c216-ms-kernelbench25", "KernelBench: 250 tasks", P),
                     ("c216-ms-sakana25", "Sakana's agent cheated the test", X), ("h-alphaevolve25", "Google: AlphaEvolve", O), ("c216-ms-kernelevolve25", "Meta uses it for ads", O), ("c216-ms-cursor26", "Cursor: 235 kernels in 3 weeks", O), ("c216-ms-contract26", "Audit: 39.5% fail a strict test", X),
                     ("c216-ms-vllm033", "First such path in vLLM", E), ("c216-ms-tkcc26", "Together tunes live models", O), ("c216-ms-unsafe26", "NVIDIA: 5.9% are unsafe", X), ("vllm-m36", "GPT-Ada tops InferenceX", O), ("c216-ms-ada-norepro26", "Its reproduce option is removed", X)],
                    "Source: data/milestones.csv: papers, tagged code and company posts, 1987 to 2026.")


def family():
    tree("svg/aiw-family-tree.svg", "Five things that a machine may change, from safe to bold", "Each row gives the machine more freedom. The last box says where it stands in December 2026",
         "Five branches. Settings: common. One kernel: common. A whole model's path: in production at a few firms. Keep tuning live: new. A whole engine: research.",
         [("Settings", [("1997", "ATLAS"), ("May 2025", "AlphaEvolve")], "good", "common, and the safest"),
          ("One kernel", [("Feb 2025", "KernelBench"), ("Dec 2025", "KernelEvolve"), ("April 2026", "Cursor")], "good", "common"),
          ("One model's path", [("Aug 2026", "Baseten"), ("Nov 2026", "Kimi K3 in vLLM"), ("Dec 2026", "GPT-Ada")], "new", "in use at a few firms"),
          ("Keep tuning live", [("Nov 2026", "Together")], "new", "new"),
          ("A whole engine", [("May 2026", "VibeServe"), ("Dec 2026", "WeaveLayer")], "wait", "research")],
         "Source: papers, tagged code and company posts in data/milestones.csv, rows c216.")


def insight():
    n = ("Single steps", "A few steps together", "Whole small networks"); fig, ax = K.figure("Test results helped a lot, except on whole networks", "Percent of tasks with a kernel that is correct and beats plain PyTorch. DeepSeek R1", h=4.0, left=.06, bottom=.13, top=.74, right=.96); say = []
    for i, l in enumerate("123"):
        for d, k, c in ((-.19, "first", C.WAIT), (.19, "tenth", C.GOOD)):
            v = K.bench(f"c216-bm-kb{l}-{k}"); ax.bar(i + d, v, width=.34, color=c); ax.text(i + d, v + 1.5, f"{v:.0f}%", ha="center", fontweight="bold")
        say.append(f"{n[i]}: {K.bench(f'c216-bm-kb{l}-first'):.0f}% at the first try, {K.bench(f'c216-bm-kb{l}-tenth'):.0f}% after ten rounds")
    ax.set_xticks(range(3), n); ax.set_ylim(0, 84); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.WAIT, "first try"), (C.GOOD, "after ten rounds with test results"))], loc="upper left", bbox_to_anchor=(.02, .85), ncols=2, fontsize=10)
    K.save(fig, "charts/aiw-feedback.svg", "Source: KernelBench (arXiv 2502.10517), table 1, February 2025, grade B.", "Share of tasks solved, by difficulty", "; ".join(say))


def worked():
    p = [("Join three\nmultiplications", "fuse"), ("Combine\nscales once", "scales"), ("Absorb an\naddition", "bias"), ("Join two\nsmall steps", "norm"), ("Keep a\nfixed result", "cache"), ("Faster\nkernels", "kernels")]
    fig, ax = K.figure("Most of the gain came from removing work, not from faster kernels", "Percent of the original step saved by each change. Qwen-Image at Baseten, 245.6 to 141.8 ms", h=4.4, left=.05, right=.97, bottom=.2)
    v = [K.bench("c216-bm-bt-" + k) for _, k in p]
    ax.bar(range(6), v, width=.6, color=[C.GOOD] * 5 + [C.COMPUTE])
    for i, q in enumerate(v): ax.text(i, q + .35, f"{q:.1f}", ha="center", fontweight="bold")
    ax.set_xticks(range(6), [n for n, _ in p], fontsize=9.5); ax.set_ylim(0, 18.5); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.text(5.4, 16.6, f"removing or joining work: {sum(v[:5]):.1f}\nfaster kernels: {v[5]:.1f}", ha="right", fontsize=11, fontweight="bold", va="center")
    K.save(fig, "charts/aiw-worked.svg", "Source: Baseten, 29 August 2026, B300, 8-bit, grade D: engine version not stated.", "Where the gain came from", "; ".join(f"{n.replace(chr(10), ' ')}: {q} percent" for (n, _), q in zip(p, v)))


def shrink():
    g = lambda i: K.bench(i, "gain_x"); r = [("Outside test, 11 models", g("c216-bm-fk-kernel"), g("c216-bm-fk-e2e-best")), ("Cursor, Llama 3.1 8B", g("c216-bm-cursor-gqa-kernel"), g("c216-bm-cursor-gqa-ttft"))]
    fig, ax = K.figure("A fast kernel is a small part of a fast server", "Gain of the kernel alone, and gain of the whole model", h=3.9, left=.25, bottom=.1, top=.72, right=.95)
    for k, (n, a, b) in enumerate(r[::-1]):
        for d, v, c in ((.19, a, C.COMPUTE), (-.19, b, C.GOOD)): ax.barh(k + d, v, height=.34, color=c); ax.text(v + .08, k + d, f"{v:.2f}×", va="center", fontweight="bold")
    ax.axvline(1, color=C.INK2, lw=1.3, ls=(0, (6, 4))); ax.set_yticks(range(2), [q[0] for q in r[::-1]]); ax.set_xlim(0, 7.6); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.COMPUTE, "the kernel alone"), (C.GOOD, "the whole model"))], loc="upper left", bbox_to_anchor=(.02, .84), ncols=2, fontsize=10)
    K.save(fig, "charts/aiw-shrink.svg", "Source: FastKernels (arXiv 2605.23215), December 2026, grade B, best agent; Cursor, April 2026, grade D: engine version not stated.", "Kernel gain against whole-model gain", "; ".join(f"{n}: kernel {a:.2f} times, whole model {b:.2f} times" for n, a, b in r))


def evidence():
    CC.evidence("charts/aiw-evidence.svg", "The baseline and the load decide how large the gain looks", "Speed against the baseline named on the left. Letter is the evidence grade.",
                [("One kernel", [("c216-bm-ako-moe-torch", "Expert block, against plain PyTorch"), ("c216-bm-ako-moe-expert", "Same kernel, against an expert's"), ("c216-bm-sakana-check", "Sakana's example, checked by users")]),
                 ("", [("c216-bm-gptada-gb300-100", "GPT-Ada against best public, 100 tokens/s"), ("c216-bm-vllm-k3-tp16-b1", "vLLM, Kimi K3, 1 user"), ("c216-bm-tkcc-m31-tp8", "Together against best public, twice the chips"), ("c216-bm-vllm-k3-tp8-b64", "vLLM, Kimi K3, 64 users"), ("c216-bm-fk-e2e-worst", "Whole models, unluckiest set"), ("c216-bm-tkcc-topk", "A kernel tested on random data")])],
                "Source: data/benchmarks.csv, 2025 and 2026. Loads differ; conditions are in the table on the page.", left=.4, log=True)


def safety():
    CC.hbars("charts/aiw-safety.svg", "Accepted does not mean correct", "Percent of kernels that had passed a benchmark's check and still failed a stricter one", [("NVIDIA: unsafe use of memory, 2,876 kernels", K.bench("c216-bm-pct-unsafe"), C.BAD), ("Outside audit: wrong results, 2,638 kernels", K.bench("c216-bm-pct-broken"), C.BAD), ("Same, without infinite and undefined values", K.bench("c216-bm-pct-broken2"), C.BAD)],
             "Source: arXiv 2612.06798, December 2026, and Shah and Shrestha, August 2026, both grade B. Two different sets.", fmt="{:.1f}%", left=.42, h=3.3)


def share():
    CC.hbars("charts/aiw-share.svg", "Much of the code of open engines now names an AI helper", "Percent of commits, November 2026", [(n, K.bench("c216-bm-share-" + k), C.COMPUTE if k != "trt" else C.WAIT) for n, k in (("vLLM", "vllm"), ("Dynamo", "dynamo"), ("SGLang", "sglang"), ("llama.cpp", "llamacpp"), ("TensorRT-LLM", "trt"))],
             "Source: our count on each default branch. It measures disclosure, not skill or size: TensorRT-LLM tells agents not to add the mark.", fmt="{:.0f}%", left=.18)


def case():
    CC.hbars("charts/aiw-case.svg", "The faster the test, the more ideas get a chance", "Seconds before a new idea can be tested on a large model", [("Restart the engine", K.bench("c216-bm-tkcc-restart"), C.BAD), ("Swap code in a running engine", K.bench("c216-bm-tkcc-swap"), C.GOOD)],
             "Source: Together AI (arXiv 2611.14681), table 1, November 2026, grade C. Swapping took 17 to 45 seconds; the bar shows the longest.", fmt="{:.0f} s", left=.29, h=2.8)


def adoption():
    CC.adoption("charts/aiw-adoption.svg", "From a public test to a main engine in twenty-one months", "Months after KernelBench, 14 February 2025",
                [("c216-ms-kernelbench25", "KernelBench"), ("c216-ms-kernelevolve25", "At Meta"), ("c216-ms-vllm033", "In vLLM"), ("c216-ms-vllm-default26", "On by default,\none model, not\nyet released")], "Source: data/milestones.csv: paper, company post and tagged code, 2025 and 2026.")


if __name__ == "__main__":
    before_after(); animation(); timeline(); family(); insight(); worked(); shrink(); evidence(); safety(); share(); case(); adoption()
