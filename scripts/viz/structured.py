"""Pictures for card 2.15, structured output, tool calls and agents."""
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
import tool_calls as T


def before_after():
    s = SVG(960, 392, "The model picks freely, or only from what the format allows", "The model has written an opening brace, the word temp and a colon. Before: any next token is possible, and the likeliest is a word that breaks the format. After: tokens that would break the format are crossed out, and the model picks the best of the rest.")
    s.heading("Cross out what would break the format, then let the model choose", "The model must fill in a form. It has written {\"temp\": and now picks the next piece of text")
    opts = [("about", .46, False), ("21", .31, True), ("\"warm\"", .12, False), ("null", .06, False), ("-", .05, True)]
    for k, (x, t) in enumerate(((28, "Before: anything goes"), (500, "After: only a number is allowed here"))):
        s.text(x, 92, t, 14.5, bold=True)
        for i, (w, p, ok) in enumerate(opts):
            y = 108 + i * 38; off = k == 1 and not ok; pick = (k == 0 and i == 0) or (k == 1 and i == 1)
            s.rect(x, y, 432, 32, C.TINT[C.GOOD] if pick and k else C.TINT[C.BAD] if pick else C.PANEL, (C.GOOD if k else C.BAD) if pick else "none", 1.6)
            s.text(x + 12, y + 21, w, 14, C.INK3 if off else C.INK, pick, mono=True)
            s.rect(x + 130, y + 9, 230 * p / .46, 14, C.TINT[C.WAIT] if off else C.COMPUTE, r=3)
            s.text(x + 420, y + 21, "✕ not allowed" if off else ("picked" if pick else ""), 12.5, C.INK2, anchor="end")
        s.rect(x, 306, 432, 34, C.PANEL); s.text(x + 14, 328, '{"temp": about ...' if k == 0 else '{"temp": 21 ...', 14, C.INK, mono=True); s.text(x + 420, 328, "✕ program fails" if k == 0 else "✓ program reads it", 13, C.INK, True, "end")
    s.text(28, 362, "Bars: how likely the model finds each piece. Real models choose among 100,000 or more.", 12.5, C.INK2)
    s.source("Source: schematic, this repo, after Willard and Louf (arXiv 2307.09702, July 2023). Probabilities are illustrative.")
    s.save("svg/struct-before-after.svg")


def animation():
    toks = [('{"', 0), ('city', 0), ('": "', 0), ('Par', 1), ('is', 1), ('", "', 0), ('days', 0), ('": ', 0), ('3', 1), ('}', 0)]
    s = SVG(960, 330, "Much of a form is already decided", "A tool call is written piece by piece. Gray pieces are forced by the format, so no choice is needed. Blue pieces are chosen by the model. Of ten pieces, three are real choices.")
    s.heading("In a tool call, much of the text is not a choice", "Gray: the format allows only one way to go on. Blue: the model decides")

    def draw(i):
        x = 60
        for k, (t, free) in enumerate(toks[:i + 1]):
            w = 26 + len(t) * 11; s.rect(x, 110, w, 54, C.COMPUTE if free else C.TINT[C.WAIT], C.COMPUTE if free else C.WAIT, 1.4, 6); s.text(x + w / 2, 144, t, 16, "#ffffff" if free else C.INK, True, "middle", mono=True); x += w + 6
        f = sum(q for _, q in toks[:i + 1]); s.rect(28, 196, 904, 34, C.PANEL)
        s.text(42, 218, "Forced by the format. Nothing to decide." if not toks[i][1] else "A real choice. The model has to run.", 14)
        s.text(60, 266, f"forced: {i + 1 - f}", 14, bold=True); s.rect(150, 254, 40 * (i + 1 - f) + 1, 16, C.WAIT, r=3); s.text(560, 266, f"chosen: {f}", 14, bold=True); s.rect(660, 254, 40 * f + 1, 16, C.COMPUTE, r=3)
    s.frames(draw, len(toks), 1.0)
    s.source("Source: schematic, this repo, after the jump-forward idea of SGLang (February 2024). A short example: in one benchmark of function calls 40% was fixed.")
    s.save("anim/struct-forced.svg")


def timeline():
    P, E, X, O = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/struct-timeline.svg", "Five years from a database trick to every engine, and the calls still fail", "Blue: paper. Green: software. Orange: product. Red: removed, or a fault.",
                    "Timeline of constrained writing and tool calls from PICARD in September 2021 to December 2026.",
                    [("c215-ms-03", "PICARD rejects wrong database text", P), ("c215-ms-04", "First code of Microsoft's Guidance", E), ("c215-ms-06", "OpenAI adds function calling", O), ("c215-ms-07", "Outlines looks allowed tokens up", P), ("c215-ms-08", "llama.cpp adds grammars", E),
                     ("c215-ms-28", "CodeAct: agents write a script", P), ("c215-ms-10", "InferCept: a tool call is a pause", P), ("c215-ms-09", "SGLang skips forced text", E), ("c215-ms-12", "OpenAI sells guaranteed forms", O), ("c215-ms-13", "XGrammar makes the check almost free", P),
                     ("c215-ms-14", "vLLM adopts it as its default", E), ("c215-ms-15", "SGLang removes the skipping", X), ("c215-ms-18", "Kimi K2: 76% of calls valid on vLLM", X), ("c215-ms-23", "One bad pattern hangs a vLLM worker", X), ("c215-ms-26", "Skipping returns as free guesses", P)],
                    "Source: data/milestones.csv: papers, first commits, tagged code and advisories, 2021 to 2026.")


def family():
    tree("svg/struct-family-tree.svg", "Four lines of work that meet in an agent", "Each row is one idea. The last box says where it stands in December 2026",
         "Four branches. Guarantee the form: standard in every main engine. Skip forced text: removed from SGLang, returning in research. Fewer round trips: sold by several labs. Mind the pause: emerging.",
         [("Guarantee the form", [("2019, 2021", "Rules as a state machine"), ("July 2023", "Outlines"), ("Nov 2024", "XGrammar"), ("Jan 2026", "XGrammar-2")], "good", "in all four main engines"),
          ("Skip forced text", [("Nov 2022", "Guidance"), ("Feb 2024", "SGLang jump-forward"), ("Nov 2026", "Forced tokens as guesses")], "bad", "in no main server engine"),
          ("Fewer round trips", [("Dec 2023", "Tools in parallel"), ("Feb 2024", "CodeAct"), ("Sept 2025", "Code Mode"), ("July 2026", "At OpenAI")], "wait", "sold; gains vary by model"),
          ("Mind the pause", [("Feb 2024", "InferCept"), ("Nov 2025", "Continuum"), ("Dec 2026", "Leases in vLLM")], "new", "new; off by default")],
         "Source: papers and tagged code in data/milestones.csv and data/framework_features.csv, rows c215.")


def insight():
    b = lambda k: K.bench("c215-bm-mask-" + k); it = [("Check every word, each time", "none"), ("Fewer states to track", "merge"), ("Look most answers up in a table", "table"), ("All tricks together", "all")]
    fig, ax = K.figure("Making the list in advance turned the check from a brake into nothing", "Milliseconds to find the allowed words for one written token. Each mark is ten times the last", h=3.9, left=.29, bottom=.13, right=.95)
    for i, (n, k) in enumerate(it[::-1]):
        ax.barh(i, b(k) - .003, left=.003, height=.56, color=C.GOOD if b(k) < 1 else C.BAD); ax.text(b(k) * 1.25, i, f"{b(k):.3g} ms", va="center", fontweight="bold", fontsize=10.5)
    ax.set_xscale("log"); ax.set_xlim(.003, 500); ax.axvline(b("model"), color=C.INK2, lw=1.4, ls=(0, (6, 4))); ax.text(b("model") * 1.15, .45, f"the model itself:\n{b('model')} ms", fontsize=10, va="center", color=C.INK2)
    ax.set_yticks(range(4), [q[0] for q in it[::-1]]); ax.set_xticks([.01, .1, 1, 10, 100], ["0.01", "0.1", "1", "10", "100"]); ax.minorticks_off(); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/struct-insight.svg", "Source: XGrammar (arXiv 2411.15100, version of May 2025), tables 2 and 3, grade C: the authors' own test, engine version not stated.", "Time to check one token", "; ".join(f"{n}: {b(k):.3g} ms" for n, k in it) + f"; the model itself: {b('model')} ms")


def worked():
    it = [("Hard forms", "hard"), ("Function calls", "glaive"), ("Medium forms", "medium"), ("Easy forms", "easy")]
    fig, ax = K.figure("If the form fixes 48% of the text, nearly half of the time goes", "Milliseconds for each token. Llama 3.1 8B on one A100, one user", h=4.3, left=.08, bottom=.19, right=.96, top=.76)
    say = []
    for i, (n, k) in enumerate(it):
        q = T.forced(k)
        for d, v, c in ((-.27, q["plain"], C.WAIT), (0, q["predicted"], C.TINT[C.COMPUTE]), (.27, q["measured"], C.COMPUTE)):
            ax.bar(i + d, v, width=.25, color=c, edgecolor=C.COMPUTE if c == C.TINT[C.COMPUTE] else "none", lw=1); ax.text(i + d, v + 1.2, f"{v:.0f}", ha="center", fontsize=10.5, fontweight="bold" if c == C.COMPUTE else "normal")
        say.append(f"{n}, {q['share']:.0%} forced: {q['plain']:.0f} without skipping, {q['predicted']:.0f} predicted, {q['measured']:.0f} measured")
    ax.set_xticks(range(4), [f"{n}\n{T.forced(k)['share']:.0%} forced" for n, k in it]); ax.set_yticks([]); ax.set_ylim(0, 80); ax.grid(False); ax.spines["left"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, facecolor=c, edgecolor=C.COMPUTE if c != C.WAIT else C.WAIT, label=l) for c, l in ((C.WAIT, "forced text is written"), (C.TINT[C.COMPUTE], "our sum: forced text is free"), (C.COMPUTE, "measured with skipping"))], loc="upper left", bbox_to_anchor=(.02, .855), ncols=3, fontsize=10)
    K.save(fig, "charts/struct-worked.svg", "Source: JSONSchemaBench (arXiv 2501.10868), table 14, February 2025, grade B; sums in scripts/calc/tool_calls.py. XGrammar against Guidance on one engine.", "Time for each token with and without skipping", "; ".join(say))


def evidence():
    CC.evidence("charts/struct-evidence.svg", "From 2.4 times faster to half as fast, for the same guarantee", "Speed against the stated baseline, on a scale that multiplies. Letter is the evidence grade. Red: slower.",
                [("", [("c215-bm-01", "Guidance skips forced text, against no form"), ("c215-bm-04", "Skipping against not skipping, hard forms"), ("c215-bm-08", "XGrammar-2 against XGrammar, 128 users"), ("c215-bm-11", "Forced text as guesses, 64 users")]),
                 ("", [("c215-bm-06", "XGrammar against no form, 16 users"), ("c215-bm-15x", "Strict mode at four sellers"), ("c215-bm-02", "llama.cpp's grammar of 2024, against no form")])],
                "Source: data/benchmarks.csv, February 2025 to December 2026. Models and engines differ; conditions are in the table on the page.", left=.40, log=True)


def quality():
    b = lambda k: K.bench("c215-bm-tax-" + k); it = [("Answer in free text", b("free"), C.WAIT), ("Ask for a format", b("ask"), C.DRAFT), ("Ask for it and enforce it", b("mask"), C.COMPUTE)]
    CC.hbars("charts/struct-quality.svg", "Most of the loss comes from asking for the format, not from enforcing it", "Share of right answers. Average of six open models with 3 to 32 billion weights", it, "Source: The Format Tax, UC San Diego (April 2026), grade B. The enforced format raised valid output from 55.7% to 92.2%.", fmt="{:.1f}%", left=.27, h=3.2)


def sellers():
    b = lambda k: K.bench("c215-bm-seller-" + k); it = [("Moonshot itself", b("own"), C.GOOD), ("Best four outside sellers", b("best"), C.GOOD), ("vLLM as downloaded", b("vllm"), C.BAD), ("SGLang as downloaded", b("sglang"), C.BAD), ("Baseten", b("baseten"), C.BAD), ("Together AI", b("together"), C.BAD)]
    CC.hbars("charts/struct-sellers.svg", "The same weights, and one call in four came out broken", "Share of tool calls that match the form. Kimi K2 0905, 4,000 fixed requests to each seller", it, "Source: Moonshot's K2 Vendor Verifier, test of 15 November 2025, grade C: the model's maker tests its own sellers.", fmt="{:.0f}%", left=.27)


def scripts():
    it = [("Qwen3.8 27B", "qwen"), ("Nemotron", "nemotron"), ("Gemma 4", "gemma")]; b = lambda m, k: K.bench(f"c215-bm-code-{m}-{k}")
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 3.9)); fig.subplots_adjust(top=.66, bottom=.16, left=.05, right=.97, wspace=.12)
    fig.text(.03, 1 - .32 / 3.9, "One script saves most of the tokens, and not always any time", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 3.9, "The same 119 tasks with single tool calls (gray) and with one script (blue)", fontsize=10.5, color=C.INK2, va="center")
    for ax, t, z, f in ((axs[0], "Tokens for each task", "tokens", "{:,.0f}"), (axs[1], "Seconds for each task, median", "time", "{:.1f}")):
        ax.set_title(t, loc="left", fontsize=11, fontweight="bold"); top = max(b(m, "calls-" + z) for _, m in it)
        for i, (n, m) in enumerate(it):
            u, v = b(m, "calls-" + z), b(m, "script-" + z); c = C.COMPUTE if v < u else C.BAD
            ax.bar(i - .2, u, width=.37, color=C.WAIT); ax.bar(i + .2, v, width=.37, color=c); ax.text(i - .2, u + top * .02, f.format(u), ha="center", fontsize=10); ax.text(i + .2, v + top * .02, f.format(v), ha="center", fontsize=10, fontweight="bold")
        ax.set_xticks(range(3), [q[0] for q in it]); ax.set_yticks([]); ax.set_ylim(0, top * 1.15); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/struct-scripts.svg", "Source: independent test of 14 November 2026 on one NVIDIA GB10, table 2, grade C: engine version not stated. Rows c215-bm-code in data/benchmarks.csv.", "Tokens and time, single calls against one script", "; ".join(f"{n}: {b(m, 'calls-tokens'):,.0f} to {b(m, 'script-tokens'):,.0f} tokens, {b(m, 'calls-time')} to {b(m, 'script-time')} seconds" for n, m in it))


def adoption():
    CC.adoption("charts/struct-adoption.svg", "Every engine had the guarantee within 17 months", "Months after the Outlines paper of 19 July 2023",
                [("c215-ms-07", "Paper (Outlines)"), ("c215-ms-08", "llama.cpp,\n4 days later"), ("c215-ms-12", "OpenAI"), ("c215-ms-14", "Fast version is\nvLLM's default")], "Source: data/milestones.csv: papers, first commits and tagged code, 2023 and 2024. TensorRT-LLM followed in the same month.")


if __name__ == "__main__":
    before_after(); animation(); timeline(); family(); insight(); worked(); evidence(); quality(); sellers(); scripts(); adoption()
