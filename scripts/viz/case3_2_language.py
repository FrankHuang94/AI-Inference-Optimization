"""Case 3.19.2: SGLang turns from a language for prompts into a serving engine."""
import statistics as st

import palette as C
import chartkit as K
import engine_kit as EK
from story_kit import two_panels
from svgkit import SVG

N = {r["name"]: float(r["value"]) for r in EK.calc("case_counts.csv")}
ISSUES = {k: tuple(int(N[f"sglang_issues_{t}_{k}"]) for t in ("language", "server")) for k in ("before", "after")}


def swap():
    def boxes(first, second, big):
        def draw(s, x, y):
            for i, (n, t, c) in enumerate((first, second)):
                h = 78 if i == 0 else 50; yy = y + 14 + i * 96; s.rect(x, yy, 432, h, C.TINT[c], c, 1.6); s.text(x + 16, yy + 28, n, 15 if i == 0 else 13.5, bold=True); s.text(x + 16, yy + (50 if i == 0 else 42), t, 12.5, C.INK2, maxw=400)
        return draw
    two_panels("svg/lang-swap.svg", "One line of the README changed places", "How the project introduced itself, before and after 19 July 2024", "Before: SGLang is a structured generation language, with a server behind it. After: SGLang is a fast serving framework, with a language in front of it.",
               ("January 2024", boxes(("A language for programs that ask a model often", "\"a structured generation language\"", C.NETWORK), ("and a server that runs it", "", C.COMPUTE), 0), "The language is the product", C.INK), ("From 19 July 2024", boxes(("A server for large models", "\"a fast serving framework\"", C.COMPUTE), ("and a language, for those who want it", "", C.NETWORK), 1), "The server is the product", C.INK),
               "Source: README of SGLang, commits of January and 19 July 2024.", h=390)


def work():
    q = EK.calc("sglang_language_commits.csv"); H = {}
    for r in q:
        y, m = r["month"].split("-"); k = f"{y}\n{'first' if int(m) < 7 else 'second'} half"; a, b = H.get(k, (0, 0)); H[k] = (a + int(r["language_commits"]), b + int(r["engine_commits"]))
    H = dict(list(H.items())[:6]); fig, ax = K.figure("The work moved to the server", "Changes to the code that touch the language, as a share of both parts", h=3.9, left=.07, bottom=.2, top=.77, right=.96)
    for i, (k, (a, b)) in enumerate(H.items()):
        v = 100 * a / (a + b); ax.bar(i, v, width=.56, color=C.NETWORK); ax.text(i, v + .8, f"{v:.1f}%", ha="center", fontweight="bold", fontsize=11.5); ax.text(i, -6.4 if False else v + 4.2, f"{a} of {a + b:,}", ha="center", fontsize=10, color=C.INK2)
    ax.set_xticks(range(len(H)), list(H), fontsize=10); ax.set_ylim(0, 42); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/lang-work.svg", "Source: SGLang git history, our count; data/calc/sglang_language_commits.csv.", "Share of changes to the language", "; ".join(f"{k.replace(chr(10), ' ')}: {100 * a / (a + b):.1f}%" for k, (a, b) in H.items()))


def questions():
    fig, axs = __import__("matplotlib.pyplot", fromlist=["x"]).subplots(1, 2, figsize=(9.6, 3.6), gridspec_kw=dict(wspace=.3)); fig.subplots_adjust(top=.68, bottom=.1, left=.2, right=.93)
    fig.text(.03, 1 - .32 / 3.6, "Reports name the server, before the turn and after", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 3.6, "Reports by users that name the starting command of the server, or the language", fontsize=10.5, color=C.INK2, va="center")
    for ax, (k, t) in zip(axs, (("before", "Before 19 July 2024"), ("after", "Since then"))):
        l, s = ISSUES[k]; m = max(l, s)
        for i, (n, v, c) in enumerate((("the language", l, C.NETWORK), ("the server", s, C.COMPUTE))):
            ax.barh(i, v, height=.56, color=c); ax.text(v + m * .02, i, f"{v:,}", va="center", fontweight="bold", fontsize=12)
        ax.set_yticks([0, 1], ["the language", "the server"] if k == "before" else ["", ""]); ax.set_xlim(0, m * 1.2); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False); ax.set_title(t, fontsize=11.5, loc="left", fontweight="bold")
    K.save(fig, "charts/lang-questions.svg", "Source: search of GitHub issues on 30 December 2026 for \"sgl.function\" and \"launch_server\", grade B. A count of texts, not of users. A new report form of 17 July 2024 asks for the command.", "What users asked about", f"Before: language {ISSUES['before'][0]}, server {ISSUES['before'][1]}. After: language {ISSUES['after'][0]}, server {ISSUES['after'][1]}")


def dots():
    q = EK.calc("sglang_july24.csv"); fig, ax = K.figure("\"Up to 3.1 times\" is one dot of 24", "Output of SGLang divided by a rival's, in the team's own test of the new server, July 2024", h=3.4, left=.22, bottom=.2, top=.74, right=.95); say = []
    for i, (k, n, c) in enumerate((("trtllm_height", "against\nTensorRT-LLM", C.INK2), ("vllm_height", "against vLLM\nwith default settings", C.COMPUTE))):
        v = sorted(float(r["sglang_height"]) / float(r[k]) for r in q if r[k]); m = st.median(v); ax.scatter(v, [i + (.09 if j % 2 else -.09) for j in range(len(v))], s=50, color=c, alpha=.5, edgecolors="none"); ax.plot([m, m], [i - .28, i + .28], color=C.INK, lw=3); ax.text(m, i + .32, f"middle {m:.2f}×", ha="center", va="bottom", fontweight="bold", fontsize=11); say.append(f"{n.replace(chr(10), ' ')}: {v[0]:.2f} to {v[-1]:.2f}, middle {m:.2f}, {len(v)} pairs")
        if i:
            ax.annotate("the headline", (v[-1], i + .09), (v[-1] - .02, i + .5), ha="right", fontsize=10, color=C.INK2)
    ax.axvline(1, color=C.INK2, lw=1.4); ax.set_yticks([0, 1], ["against\nTensorRT-LLM", "against vLLM\nwith default settings"]); ax.set_xlim(.6, 3.35); ax.set_ylim(-.5, 1.8); ax.set_xticks([1, 1.5, 2, 2.5, 3], ["1× equal", "1.5×", "2×", "2.5×", "3×"]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/lang-dots.svg", "Source: LMSYS, 25 July 2024, heights of its bars read by us, grade D; data/calc/sglang_july24.csv. Llama 3 with 8, 70 and 405 billion weights on A100 and H100.", "All pairs of the launch test", "; ".join(say))


MAP = [("fork: split a prompt into branches", "The tree of shared text", True), ("gen with a pattern", "Fixed formats", True), ("many calls at once", "Ordinary parallel requests", True), ("select among answers", "Scores of given answers; the choice is left to you", None), ("guessing ahead for closed services", "Nothing", False), ("a compiler for prompt programs", "Nothing. Deleted in 2025", False)]


def remains():
    s = SVG(960, 92 + len(MAP) * 46 + 38, "What the server kept of the language", "; ".join(f"{a} became: {b}" for a, b, _ in MAP)); s.heading("The server kept the lesson and dropped the grammar", "Six ideas of the language, and what does the same job in version 1.0.1")
    s.text(28, 84, "In the language", 13, C.INK2, True); s.text(560, 84, "In the server today", 13, C.INK2, True)
    for i, (a, b, ok) in enumerate(MAP):
        y = 94 + i * 46; s.rect(28, y, 380, 36, C.TINT[C.NETWORK]); s.text(42, y + 23, a, 13); c = C.GOOD if ok else C.WAIT if ok is None else C.BAD
        s.line(412, y + 18, 552, y + 18, c, 2, dash="" if ok else "5 4", arrow=True); s.rect(560, y, 372, 36, C.TINT[c]); s.text(574, y + 23, b, 13, maxw=350)
    s.source("Source: SGLang source code at versions 0.1.3 and 1.0.1, December 2026."); s.save("svg/lang-remains.svg")


if __name__ == "__main__":
    swap(); work(); questions(); dots(); remains()
