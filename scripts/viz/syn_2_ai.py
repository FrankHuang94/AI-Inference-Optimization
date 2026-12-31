"""Pictures for page 6.2: what AI-written optimization changes."""
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc, esc

E = {r["evidence_id"].replace("fu10-ev-", ""): r for r in calc("ai_code_evidence.csv")}; v = lambda k, f="value": float(E[k][f].replace(",", ""))

# 1 rungs
G, Y, B, N = C.GOOD, C.DRAFT, C.BAD, None
Z.grid("svg/ai-rungs.svg", "The higher the rung, the thinner the proof", "Five things that AI agents have written, December 2026", "Grid of five rungs with the best evidence, what stands against it, and use in service. One kernel: 6.5 times in an outside test; 18 of 20 contest leaders failed on other inputs; common. One model's fast path: 1.4 to 6.2 times at InferenceX; no code and no run record; OpenAI says yes. A whole engine: 1.09 to 3.4 times by its authors; no code; no. Another chip: 127 programs moved at AMD, 38 accepted; no speed given; some. A lab's serving code: 25 percent of tasks done alone.",
       ["Best evidence", "What stands against it", "In real service?"], [
           ("One kernel", "one operation", [("up to 6.5 times", "outside test, 11 models", G), ("18 of 20 failed", "contest leaders, other inputs", B), ("yes", "common", G)]),
           ("One model's fast path", "all kernels of a model", [("1.4 to 6.2 times", "GPT-Ada at InferenceX, preview", Y), ("no code, no run record", "0 of 18 rows have a link", B), ("OpenAI says yes", "nobody has checked", Y)]),
           ("A whole engine", "for one model, one chip", [("1.09 to 3.4 times", "same layout, authors only", Y), ("no code", "4 to 22 days of search", Y), ("no", "", B)]),
           ("The move to another chip", "from NVIDIA to AMD", [("127 programs moved", "by AMD's agents in six months", Y), ("38 accepted so far", "no speed was given", Y), ("some", "", Y)]),
           ("A lab's own serving code", "OpenAI's agents alone", [("25% of tasks done", "OpenAI's own count", Y), ("among its weakest fields", "79% for watching training", Y), ("yes, with people", "", G)])],
       "Source: FastKernels, an audit of GPU MODE's contests, InferenceX, NVIDIA with the University of Toronto, AMD and OpenAI, February to December 2026; data/calc/ai_code_evidence.csv, grades A to D.", first=200, rowh=48)

# 2 against what people wrote
L = [("Arm's hand-made library", "kernels for Arm processors", [(v("kshift-hand"), C.BAD, "o", f"{v('kshift-hand'):.2f}")]), ("PyTorch, with a fair clock", "best of seven models", [(v("kbv"), C.BAD, "o", f"{v('kbv'):.2f}")]),
     ("The kernels in use, whole models", "five agents, 11 models", [(.96, C.BAD, "o", "0.96"), (1.25, C.GOOD, "o", "1.25")]), ("llama.cpp's fast path, reading", "two models, Arm processors", [(1.3, C.GOOD, "s", "1.3"), (1.6, C.GOOD, "s", "1.6")]),
     ("Best public runs, same layout", "a whole engine, DeepSeek", [(1.09, C.GOOD, "s", "1.09"), (3.4, C.GOOD, "s", "3.4")]), ("Best public runs", "GPT-Ada, Kimi K3.1 Pro", [(1.4, C.GOOD, "^", "1.4"), (6.2, C.GOOD, "^", "6.2")])]
fig, ax = K.figure("Behind where experts have polished for years, ahead elsewhere", "Speed of machine-written code against code that people wrote. 1 means level", h=5.0, left=.34, right=.96, bottom=.13, top=.76); n = len(L)
for i, (a, b, pts) in enumerate(L):
    y = n - 1 - i
    if len(pts) > 1:
        ax.plot([p[0] for p in pts], [y, y], color=C.GRID, lw=6, zorder=1, solid_capstyle="round")
    for x, c, m, t in pts:
        ax.scatter([x], [y], s=100, color=c, marker=m, edgecolors="white", zorder=3); ax.annotate(t, (x, y), xytext=(0, 10), textcoords="offset points", ha="center", fontweight="bold", fontsize=10.8)
    ax.text(-.015, y + .13, a, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=11.2, fontweight="bold"); ax.text(-.015, y - .24, b, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=10, color=C.INK2)
ax.axvline(1, color=C.INK2, lw=1.4); ax.set_xscale("log"); ax.set_xlim(.55, 8); ax.set_ylim(-.6, n - .3); ax.set_yticks([]); ax.xaxis.set_major_locator(K.matplotlib.ticker.FixedLocator([.7, 1, 2, 4, 7])); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.xaxis.set_major_formatter(lambda x, _: f"{x:g}×"); ax.grid(axis="y", visible=False)
fig.legend(handles=[K.plt.Line2D([], [], marker=m, color=C.INK2, ls="", ms=8, label=t) for m, t in (("o", "outside or cautious test"), ("s", "authors test themselves"), ("^", "preview at InferenceX, no code"))], loc="upper left", bbox_to_anchor=(.02, .865), ncols=3, fontsize=10)
K.save(fig, "charts/ai-against-best.svg", "Source: KernelShift, KernelBench-Verified, FastKernels, µSmith and InferenceX, June to December 2026, data/calc/ai_code_evidence.csv and data/benchmarks.csv, grades B and C. The baselines differ; compare each row with 1 only.", "Behind where experts have polished for years, ahead elsewhere",
       "Dots on a multiplying scale around 1. " + "; ".join(f"{a} ({b}): {' to '.join(p[3] for p in pts)} times" for a, b, pts in L) + ".")

# 3 AMD's agents
M = [("Programs looked at", v("moat-screened"), C.WAIT), ("Moved, own tests passed", v("moat-ports"), C.COMPUTE), ("Sent to their makers", v("moat-prs"), C.COMPUTE), ("Accepted by them", v("moat-merged"), C.GOOD)]
Z.bars("charts/ai-moat.svg", "Moving a program is quick. Being accepted takes people", "AMD's project MOAT: programs for NVIDIA's chips, moved to AMD's by AI agents in six months", [(a, x, c, f"{x:.0f}") for a, x, c in M],
       "Source: AMD, late May to 30 November 2026, data/calc/ai_code_evidence.csv, grade C. The agents were Claude Code and Codex. AMD gives no speed. Some requests were still open.", "Bars. " + "; ".join(f"{a} {x:.0f}" for a, x, _ in M) + ".", left=.25)

# 4 two roads
Z.layers("svg/ai-two-roads.svg", "Two older machines that wrote code, and how far they got", "The first replaced the hand within 18 months. The second was still behind the best hand after seven years", "Two rows of four boxes. FORTRAN: fear in 1954, first delivery in April 1957, in April 1958 more than half of 26 sites use it for most problems, by autumn 1958 it writes more than half of all machine instructions. ATLAS: first release in 1997, in 2003 one man's hand-made kernels run on 7 of the 10 fastest computers, in 2005 ATLAS is behind the hand on 7 of 10 machines, in 2011 Intel's library holds 3,984 functions made by a similar program.", [
    ("Compiler: FORTRAN", [("1954", "Its makers fear: at half the speed of the hand nobody will use it", C.WAIT), ("April 1957", "First delivery", C.COMPUTE), ("April 1958", "Over half of 26 sites use it for most of their problems", C.COMPUTE), ("Autumn 1958", "It writes more than half of all machine instructions", C.GOOD)]),
    ("Kernel tuner: ATLAS", [("December 1997", "It searches for fast kernels by timing them", C.COMPUTE), ("2003", "One man's hand-made kernels run on 7 of the 10 fastest computers", C.MONEY), ("2005", "Behind the hand on 7 of 10 machines, level on 1", C.BAD), ("2011", "A similar program wrote 3,984 functions of Intel's own library", C.DRAFT)])],
    "Source: Backus (1978, 1981), Yotov and others (2005), The New York Times (2005), Carnegie Mellon (2011); data/calc/ai_code_evidence.csv, grades B, C and E.", first=150)

# 5 who gains, who loses
Z.grid("svg/ai-winners.svg", "Who gains when code gets cheap", "Our reading, December 2026", "Grid of seven groups with what helps, what hurts and our reading. Labs with traffic: gain. Makers of chips with weak software: gain. Free engines: gain. NVIDIA: open. Hosts: open. Sellers of speed alone: lose. Kernel engineers: open.",
       ["What helps", "What hurts", "Our reading"], [
           ("Labs with traffic", "", [("own writer, own chips", "best writers not for sale", N), ("rivals have one, too", "", N), ("gain", "", G)]),
           ("Chips with weak software", "AMD and others", [("127 programs moved", "in six months", N), ("few test machines", "under a tenth of NVIDIA's", N), ("gain", "", G)]),
           ("Free engines", "vLLM, SGLang", [("AI named in 46% and 18%", "of changes, late December", N), ("people must read it all", "", N), ("gain", "", G)]),
           ("NVIDIA", "", [("uses agents itself", "and writes SGLang's fast path", N), ("its wall gets lower", "", N), ("open", "", Y)]),
           ("Hosts of open models", "", [("scarce chips, operation", "", N), ("a lead lasts weeks", "18, 65 and 73 days", N), ("open", "", Y)]),
           ("Sellers of speed alone", "", [("correctness as a product", "", N), ("5 of 7 host models now", "", N), ("lose", "", B)]),
           ("Kernel engineers", "", [("more job ads than in 2025", "US, January to August", N), ("juniors: no figures", "", N), ("open", "", Y)])],
       "Source: this repo's judgment; facts from data/calc/ai_code_evidence.csv, engine_leads.csv and kernel_jobs.csv, 2026, grades A to E.", first=200, rowh=44)
