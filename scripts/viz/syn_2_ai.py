"""Pictures for page 6.2: what AI-written optimization changes."""
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc, esc

E = {r["evidence_id"].replace("fu10-ev-", ""): r for r in calc("ai_code_evidence.csv")}; v = lambda k, f="value": float(E[k][f].replace(",", ""))

# 1 rungs
G, Y, B, N = C.GOOD, C.DRAFT, C.BAD, None
Z.grid("svg/ai-rungs.svg", "What AI agents have written, and what stands against it", "Five rungs from one kernel to a lab's own code, December 2026", "Grid of five rungs with the best evidence, what stands against it, and use in service. One kernel: 1.6 to 1.8 times by four of five agents in an outside test; 18 of 20 contest leaders failed on other inputs; common in service. One model's fast path: 1.3 to 1.9 times in vLLM for Kimi K3 with public code; writing only and by its own test, GPT-Ada claims more without code; use in service not shown. A whole engine: KDA 4.4 times stock SGLang, rerun by a contest, code public; the rival was not the best one; Amazon says it runs one. Another chip: 127 programs moved at AMD, 38 accepted and 77 open; some in service. A lab's serving code: 36 percent of tasks done alone.",
       ["Best evidence", "What stands against it", "In real service?"], [
           ("One kernel", "one operation", [(f"{v('fk-ops', 'low'):.1f} to {v('fk-ops'):.1f} times", "4 of 5 agents, outside test", G), ("18 of 20 failed", "contest leaders, other inputs", B), ("yes", "common", G)]),
           ("One model's fast path", "all kernels of a model", [(f"{v('k3-path', 'low'):.1f} to {v('k3-path'):.1f} times", "vLLM for Kimi K3, code public", Y), ("writing only, own test", "GPT-Ada: more, but no code", Y), ("not shown", "off in released versions of vLLM", Y)]),
           ("A whole engine", "for one model, or a service", [(f"{v('kda'):.1f} times stock SGLang", "KDA, rerun by a contest", G), ("not the best rival", "521 messages from people", Y), ("Amazon says yes", "another account doubts it", Y)]),
           ("The move to another chip", "from NVIDIA to AMD", [("127 programs moved", "by AMD's agents in six months", Y), ("38 accepted, 77 open", "no speed was given", Y), ("some", "", Y)]),
           ("A lab's own serving code", "OpenAI's agents alone", [(f"{v('oai-serving'):.0f}% of tasks done", f"kernels {v('oai-kernels'):.0f}%, OpenAI's count", Y), ("among its weakest fields", "75% for watching runs", Y), ("yes, with people", "", G)])],
       "Source: FastKernels, an audit of GPU MODE's contests, vLLM, InferenceX, KDA, AMD and OpenAI, October to December 2026; data/calc/ai_code_evidence.csv, grades A to E.", first=200, rowh=48)

# 2 against what people wrote
L = [("Arm's hand-made library", "14 set-ups of agents, six kernels", [(v("kshift-hand", "low"), C.BAD, "o", "0.15"), (v("kshift-hand"), C.BAD, "o", "0.70")]), ("PyTorch", "GPT-5.5, one prompt; 32, 16 bits", [(v("kbv"), C.BAD, "o", "0.88"), (v("kbv-16"), C.GOOD, "o", "1.63")]),
     ("Kernels in use, whole models", "five agents, broken ones removed", [(v("fk-models", "low"), C.BAD, "o", "0.96"), (v("fk-models"), C.GOOD, "o", "1.25")]), ("llama.cpp's fast path", "writing and reading, Arm", [(1.04, C.GOOD, "o", "1.04"), (1.6, C.GOOD, "o", "1.6")]), ("Stock SGLang", "KDA, rerun by a contest", [(v("kda"), C.GOOD, "o", "4.42")]),
     ("Best public runs of 16 October", "µSmith, an engine for DeepSeek", [(v("musmith-dsf", "low"), C.GOOD, "s", "1.09"), (v("musmith-dsf"), C.GOOD, "s", "3.4")]), ("Best public runs of 29 December", "GPT-Ada on AMD, Kimi K3.1 Pro", [(v("ada-amd", "low"), C.GOOD, "^", "1.4"), (v("ada-amd"), C.GOOD, "^", "2.0")]), ("Best public runs of 29 December", "GPT-Ada on NVIDIA, same model", [(v("ada-nvidia", "low"), C.GOOD, "^", "2.0"), (v("ada-nvidia"), C.GOOD, "^", "6.2")])]
TITLE = "Behind a chip maker's best library, ahead of general code"; fig, ax = K.figure(TITLE, "Speed of machine-written code against code that people wrote. 1 means level", h=6.2, left=.36, right=.96, bottom=.11, top=.80); n = len(L)
for i, (a, b, pts) in enumerate(L):
    y = n - 1 - i
    if len(pts) > 1:
        ax.plot([p[0] for p in pts], [y, y], color=C.GRID, lw=6, zorder=1, solid_capstyle="round")
    for x, c, m, t in pts:
        near = {"0.96": (-7, "right"), "0.88": (-7, "right"), "1.04": (4, "left", -21), "1.09": (8, "left")}.get(t, (0, "center")); ax.scatter([x], [y], s=100, color=c, marker=m, edgecolors="white", zorder=3); ax.annotate(t, (x, y), xytext=(near[0], near[2] if len(near) > 2 else 9), textcoords="offset points", ha=near[1], fontweight="bold", fontsize=10.8, bbox=dict(boxstyle="square,pad=.08", fc=C.SURFACE, ec="none"), zorder=4)
    ax.text(-.015, y + .13, a, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=11.2, fontweight="bold"); ax.text(-.015, y - .24, b, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=10, color=C.INK2)
ax.axvline(1, color=C.INK2, lw=1.4, zorder=2); ax.set_xscale("log"); ax.set_xlim(.12, 9); ax.set_ylim(-.6, n - .3); ax.set_yticks([]); ax.xaxis.set_major_locator(K.matplotlib.ticker.FixedLocator([.2, .5, 1, 2, 5])); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.xaxis.set_major_formatter(lambda x, _: f"{x:g}×"); ax.grid(axis="y", visible=False)
fig.legend(handles=[K.plt.Line2D([], [], marker=m, color=C.INK2, ls="", ms=8, label=t) for m, t in (("o", "tested or rerun by others"), ("s", "authors test themselves"), ("^", "preview at InferenceX, no code"))], loc="upper left", bbox_to_anchor=(.02, .885), ncols=3, fontsize=10)
K.save(fig, "charts/ai-against-best.svg", "Source: KernelShift (two authors from Arm, which paid part), KernelBench-Verified, FastKernels, KDA, µSmith and InferenceX, June to December 2026, data/calc/ai_code_evidence.csv, grades B and C. The baselines differ; compare each row with 1 only.", TITLE,
       "Dots on a multiplying scale around 1. " + "; ".join(f"{a} ({b}): {' to '.join(p[3] for p in pts)} times" for a, b, pts in L) + ".")

# 3 AMD's agents
M = [("Programs looked at", v("moat-screened"), C.WAIT), ("Moved, own tests passed", v("moat-ports"), C.COMPUTE), ("Sent to their makers", v("moat-prs"), C.COMPUTE), ("Accepted by them", v("moat-merged"), C.GOOD), ("Still open", v("moat-open"), C.DRAFT), ("Closed", v("moat-closed"), C.BAD)]
Z.bars("charts/ai-moat.svg", "127 programs moved in six months. Most answers are still open", "AMD's project MOAT: programs for NVIDIA's chips, moved to AMD's by AI agents", [(a, x, c, f"{x:.0f}") for a, x, c in M],
       "Source: AMD, late May to 30 November 2026, data/calc/ai_code_evidence.csv, grade C. The agents were Claude Code and Codex. AMD gives no speed. Of the 587, 290 needed no move: no target, on AMD already, or moved by others.", "Bars. " + "; ".join(f"{a} {x:.0f}" for a, x, _ in M) + ".", left=.25)

# 4 two roads
Z.layers("svg/ai-two-roads.svg", "Two older machines that wrote code, and how far they got", "The first wrote more than half of all code within 18 months. The second never fully replaced the hand", "Two rows of four boxes. FORTRAN: fear for its success at the start, first delivery in April 1957, in April 1958 more than half of 26 sites use it for most problems, by autumn 1958 it writes more than half of all machine instructions. ATLAS: first release in 1997, in 2003 one man's hand-made kernels run on 7 of the 10 fastest computers, in 2005 its machine-made code is behind the best hand-made code on 9 of 10 machines, twice by little; by 2015 Intel stops tuning 3,984 functions that a similar program had written.", [
    ("Compiler: FORTRAN", [("At the start", "Its makers fear for it if it runs at half the speed of the hand", C.WAIT), ("April 1957", "First delivery", C.COMPUTE), ("April 1958", "Over half of 26 sites use it for most of their problems", C.COMPUTE), ("Autumn 1958", "It writes more than half of all machine instructions", C.GOOD)]),
    ("Kernel tuner: ATLAS", [("December 1997", "It searches for fast kernels by timing them", C.COMPUTE), ("2003", "One man's hand-made kernels run on 7 of the 10 fastest computers", C.MONEY), ("2005", "Behind the best hand on 9 of 10 machines, twice by little", C.BAD), ("By 2015", "Intel stops tuning 3,984 functions by a similar program", C.BAD)])],
    "Source: Backus (1978, 1981), Yotov and others (2005), The New York Times (2005), Carnegie Mellon (2011), Intel (2015); data/calc/ai_code_evidence.csv, grades A to E.", first=150)

# 5 who gains, who loses
Z.grid("svg/ai-winners.svg", "Who gains when code gets cheap", "Our reading, December 2026", "Grid of seven groups with what helps, what hurts and our reading. Labs with traffic: gain. Makers of chips with weak software: gain. Free engines: gain. NVIDIA: open. Hosts: open. Sellers of speed alone: lose. Kernel engineers: open.",
       ["What helps", "What hurts", "Our reading"], [
           ("Labs with traffic", "", [("own writer, own chips", "best writers not for sale", N), ("rivals have one, too", "", N), ("gain", "", G)]),
           ("Chips with weak software", "AMD and others", [("127 programs moved", "in six months", N), ("few test machines", "under a tenth of NVIDIA's", N), ("gain", "", G)]),
           ("Free engines", "vLLM, SGLang", [("AI named in 46% and 18%", "of changes, late December", N), ("people must read it all", "", N), ("gain", "", G)]),
           ("NVIDIA", "", [("uses agents itself", "and writes SGLang's fast path", N), ("its wall gets lower", "", N), ("open", "", Y)]),
           ("Hosts of open models", "", [("scarce chips, operation", "", N), ("engines catch up", "3 leads gone in 18 to 73 days", N), ("open", "", Y)]),
           ("Sellers of speed alone", "", [("correctness as a product", "", N), ("5 of 7 host models now", "firms in our table", N), ("lose", "", B)]),
           ("Kernel engineers", "", [("more job ads than in 2025", "US, January to August", N), ("juniors: no figures", "", N), ("open", "", Y)])],
       "Source: this repo's judgment; facts from data/calc/ai_code_evidence.csv, engine_leads.csv and kernel_jobs.csv, 2026, grades A to E.", first=200, rowh=44)
