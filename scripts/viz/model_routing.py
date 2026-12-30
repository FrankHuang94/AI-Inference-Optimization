"""Pictures for card 2.12, model routing, cascades and smaller models."""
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
import importlib.util
_s = importlib.util.spec_from_file_location("routing_sums", K.ROOT / "scripts/calc/model_routing.py"); T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T)      # same file name as this script


def before_after():
    s = SVG(960, 400, "One model for everything, a router, and a cascade",
            "Before: all ten questions go to the large model. Router: a small judge reads each question and sends seven to a small model and three to the large one. Cascade: all ten go to the small model first, and three answers that look weak are done again by the large one.")
    s.heading("Three ways to answer ten questions", "Dots are questions. Orange bars: relative cost, with a small model at a tenth of the price")
    cols = [("Before: large model for all", [("large", 10)], 100, "10 large"), ("Router: choose before answering", [("small", 7), ("large", 3)], 37, "3 large + 7 small"), ("Cascade: try small, then check", [("small", 10), ("large", 3)], 40, "3 large + 10 small")]
    for i, (t, ms, cost, sum_) in enumerate(cols):
        x = 28 + i * 308; w = 288; s.rect(x, 80, w, 262, C.PANEL); s.text(x + w / 2, 104, t, 14, bold=True, anchor="middle")
        for k, (m, n) in enumerate(ms):
            y = 122 + k * 74 if len(ms) > 1 else 152
            big = m == "large"; s.rect(x + 20, y, w - 40, 58, C.COMPUTE if big else C.TINT[C.COMPUTE], C.COMPUTE, 1.4, 8); s.text(x + 34, y + 24, f"{m} model", 13, "#ffffff" if big else C.INK, True)
            for d in range(n):
                s.circle(x + 40 + d * 21, y + 41, 6, "#ffffff" if big else C.COMPUTE)
            if i == 2 and k == 1:
                s.text(x + w - 34, y + 24, "3 weak answers again", 12, "#ffffff", anchor="end")
        s.rect(x + 20, 286, (w - 40) * cost / 100, 20, C.MONEY, r=4)
        s.text(x + 20, 328, f"cost {cost}: {sum_}", 13, bold=True)
    s.text(28, 366, "The judge itself costs a little, and it can be wrong. Neither is drawn here.", 12.5, C.INK2)
    s.source("Source: schematic and sum, this repo: a small model at one tenth of the price of the large one, equal text lengths.")
    s.save("svg/mroute-before-after.svg")


def animation():
    s = SVG(960, 392, "A cascade answers with the small model and passes on what it is unsure about",
            "Four questions arrive one by one. The small model answers each. A check accepts three answers. One is judged weak and goes to the large model. The meter shows the money spent against always using the large model.")
    s.heading("Try the small model, check, and pay for the large one only when needed", "Cost: small model 1, large model 10. The check is free here, which real checks are not")
    Q = [("Translate a menu", True), ("Sum up an email", True), ("Prove a theorem", False), ("Fix a typo", True)]
    F = []
    for k, (q, ok) in enumerate(Q):
        F += [(k, 1), (k, 2)] + ([] if ok else [(k, 3)])

    def draw(i):
        k, st = F[i]; q, ok = Q[k]
        s.box(28, 150, 170, 60, q, f"question {k + 1} of 4", C.INK, size=13.5, body_size=12)
        s.box(250, 150, 150, 60, "Small model", "cost 1", C.COMPUTE, size=14); s.line(200, 180, 247, 180, arrow=True)
        c = C.WAIT if st == 1 else C.GOOD if ok else C.BAD
        s.box(452, 150, 150, 60, "Check", "" if st == 1 else "✓ good enough" if ok else "✕ not sure", c, size=14); s.line(402, 180, 449, 180, arrow=True)
        s.box(700, 90, 200, 56, "Large model", "cost 10", C.COMPUTE, size=14, fill=C.COMPUTE if False else (C.TINT[C.COMPUTE] if st == 3 else "#ffffff"), dash="" if st == 3 else "5 4")
        s.box(700, 214, 200, 56, "Answer to the user", "", C.GOOD, size=14, fill=C.TINT[C.GOOD] if st > 1 and (ok or st == 3) else "#ffffff", dash="" if st > 1 and (ok or st == 3) else "5 4")
        if st >= 2 and ok:
            s.path("M604,180 C650,180 650,242 697,242", C.GOOD, 2.4, arrow=True)
        if st == 3:
            s.path("M604,180 C650,180 650,118 697,118", C.BAD, 2.4, arrow=True); s.line(800, 148, 800, 211, C.GOOD, 2.4, arrow=True)
        spent = sum(1 + (0 if a else 10) for _, a in Q[:k]) + 1 + (10 if st == 3 else 0); full = 10 * (k + 1)
        s.text(28, 306, f"spent {spent}", 13, bold=True); s.rect(110, 293, spent * 17, 18, C.MONEY, r=4)
        s.text(28, 336, f"all large {full}", 13); s.rect(110, 323, full * 17, 18, C.TINT[C.MONEY], C.MONEY, 1.2, 4)
    s.frames(draw, len(F), 1.3)
    s.source("Source: schematic of a cascade after FrugalGPT (arXiv 2305.05176, May 2023). Questions and prices are illustrative.")
    s.save("anim/mroute-cascade.svg")


def timeline():
    P, E, X, O = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/mroute-timeline.svg", "An old idea with new prices, and several retreats", "Blue: paper. Green: software. Orange: product. Red: withdrawn or removed.",
                    "Timeline of cascades and model routers from 2001 to December 2026.",
                    [("c212-ms-vj01", "Face finder: cheap tests first", P), ("c212-ms-cascadebert20", "CascadeBERT: whole models in a row", P), ("c212-ms-frugalgpt23", "FrugalGPT: check, then pay for more", P), ("c212-ms-shnitzer23", "First router between language models", P), ("c212-ms-routellm24", "RouteLLM, with open code", P),
                     ("c212-ms-bedrock24", "Amazon previews a router", O), ("c212-ms-gpt5", "GPT-5 ships with a router, on for all", O), ("c212-ms-gpt5free", "OpenAI removes it for free users", X), ("c212-ms-vsr01", "vLLM Semantic Router 0.1", E), ("c212-ms-lrb26", "Test of ten routers: simple ones hold", P),
                     ("c212-ms-nvdep26", "NVIDIA retires its router blueprint", X), ("c212-ms-gpt5paid", "OpenAI removes it for paying users", X), ("c212-ms-openswe26", "LangChain's live test: 42% cheaper", O), ("c212-ms-vsrdrop26", "vLLM's router deletes learned selectors", X), ("c212-ms-vsr05", "It now prices the lost cache", E), ],
                    "Source: data/milestones.csv: papers, release notes and tagged code, 2001 to 2026.")


def family():
    tree("svg/mroute-family-tree.svg", "Three moments at which to choose a model", "Each row is one moment. The last box says where it stands in December 2026",
         "Three branches. Before the answer: in many products, though learned routers are being removed from open tools. After the answer: common where answers can be checked. Within a session: new.",
         [("Before the answer", [("Sept 2023", "MIT's router"), ("April 2024", "Hybrid LLM"), ("June 2024", "RouteLLM"), ("Autumn 2026", "Decision models")], "wait", "in products; learned ones leave open tools"),
          ("After the answer", [("2001", "Face finder"), ("Dec 2020", "CascadeBERT"), ("May 2023", "FrugalGPT"), ("Oct 2023", "AutoMix")], "good", "common where answers can be checked"),
          ("Within a session", [("June 2026", "Hold the session"), ("Nov 2026", "Warm up the other model"), ("Dec 2026", "Price the lost cache")], "new", "new; changes monthly")],
         "Source: papers, tagged code and price pages in data/milestones.csv and data/framework_features.csv, rows c212.")


def insight():
    b = lambda k: K.bench("c212-bm-need-" + k)
    fig, ax = K.figure("Few questions need the dearest model. Given money, routers use it for most", "Share of questions, in hindsight and as routed. RouterBench, 14,599 questions", h=3.5, left=.3, bottom=.12, right=.95, top=.72)
    ax.barh(1, b("need"), height=.5, color=C.GOOD); ax.text(b("need") + 1.5, 1, f"{b('need')}%", va="center", fontweight="bold")
    ax.barh(0, b("high") - b("low"), left=b("low"), height=.5, color=C.BAD); ax.text(b("low") - 1.5, 0, f"{b('low'):.0f}% to {b('high'):.0f}%", va="center", ha="right", fontweight="bold")
    ax.set_yticks([0, 1], ["Sent to it by five routers\nwith a large budget", "Only the dearest\nmodel was right"]); ax.set_xlim(0, 104); ax.set_xticks([]); ax.grid(False); ax.set_ylim(-.6, 1.5); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/mroute-insight.svg", "Source: When LLM Routers Overpay (arXiv 2602.03478), figure 1, February 2026, grade B. The authors propose a rival method.", "Questions that need the dearest model", f"needed: {b('need')}%; sent: {b('low')}% to {b('high')}%")


def breakeven():
    import numpy as np
    big, small = T.one(T.OPUS), T.one(T.HAIKU); chk = T.checker(T.OPUS); x = np.linspace(0, 1, 50)
    fig, ax = K.figure("The small model is nearly free. The checker is not", "Dollars for 1,000 requests, against the share of answers that are passed on to the large model", h=4.5, left=.09, bottom=.18, right=.78)
    ax.plot(x * 100, [T.cascade(T.OPUS, T.HAIKU, v) for v in x], color=C.MONEY); ax.plot(x * 100, [T.cascade(T.OPUS, T.HAIKU, v, chk) for v in x], color=C.MONEY, ls=(0, (5, 2))); ax.axhline(big, color=C.INK2, lw=1.4, ls=(0, (6, 4)))
    ax.text(101, T.cascade(T.OPUS, T.HAIKU, 1) + .9, "free check", va="center", fontsize=10.5); ax.text(101, T.cascade(T.OPUS, T.HAIKU, 1, chk), "the large\nmodel checks", va="center", fontsize=10.5); ax.text(2, big + .35, f"always the large model: ${big:.0f}".replace("$", r"\$"), fontsize=10.5)
    for c in (0, chk):
        e = T.break_even(T.OPUS, T.HAIKU, c) * 100; ax.scatter([e], [big], s=80, color=C.BAD, zorder=4, edgecolor="white", lw=1.4); ax.text(e - 1.5, big + (.6 if c == 0 else -1.6), f"{e:.0f}%", ha="right" if c == 0 else "center", fontweight="bold")
    ax.set_xlim(0, 100); ax.set_ylim(0, 19.5); ax.set_yticks([0, 5, 10, 15], ["0", r"\$5", r"\$10", r"\$15"]); ax.set_xticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"]); ax.set_xlabel("Answers passed on")
    K.save(fig, "charts/mroute-breakeven.svg", "Source: scripts/calc/model_routing.py; list prices of 29 December 2026 for Claude Opus 5.6 and Haiku 5.5; 1,000 tokens in, 400 out.", "Cost of a cascade", f"always large {big:.2f} dollars; break-even at {T.break_even(T.OPUS, T.HAIKU):.0%} with a free check and {T.break_even(T.OPUS, T.HAIKU, chk):.0%} if the large model checks")


def session():
    z = T.plans(); it = [("Large model throughout", "large", C.WAIT), ("Hand over to small after step 6", "hand over", C.MONEY), ("Swap at every step, both caches kept", "swap", C.MONEY), ("One small step, large cache lost", "one step, cache lost", C.BAD), ("Swap at every step, caches lost", "swap, cache lost", C.BAD)]
    CC.hbars("charts/mroute-session.svg", "In an agent session, coming back is what costs", "Dollars for one session of 26 steps, growing from 20,000 to 65,000 tokens", [(n, z[k], c) for n, k, c in it], "Source: scripts/calc/model_routing.py, a model with list prices of 29 December 2026 (Claude Opus 5.6 and Haiku 5.5). It assumes that the small model never fails.", fmt=r"\${:.2f}", left=.35)


def coin():
    b = lambda k: K.bench("c212-bm-rl-" + k); it = [("GPT-4 for everything (score 9.3)", b("all"), C.WAIT), ("A coin toss (score 8.8)", b("coin"), C.MONEY), ("The best router (score 8.8)", b("router"), C.GOOD)]
    CC.hbars("charts/mroute-coin.svg", "Half of the famous saving comes from a coin", "Dollars for a million tokens. GPT-4 and Mixtral, prices of 2024", it, "Source: RouteLLM (arXiv 2406.18665), tables 1 and 6 and section 5.4, June 2024, grade B; our sum. Scores on MT Bench, out of 10.", fmt=r"\${:.2f}", left=.33, h=3.3)


def cache():
    W = {r["workload_id"]: float(r["value"]) for r in K.rows("workloads.csv") if r["workload_id"] in ("wl-043", "wl-044", "wl-045")}
    CC.hbars("charts/mroute-cache.svg", "Change the model, and the cache starts from zero", "Share of the prompt found in the cache. GitHub Copilot, one week of June 2026", [("Average call within a session", W["wl-043"], C.MEMORY), ("First call after a pause, same model", W["wl-044"], C.MEMORY), ("First call after a pause, other model", W["wl-045"], C.BAD)], "Source: Microsoft Research, August 2026, grade B: 13.5 million sessions. Rows wl-043 to wl-045 in data/workloads.csv.", fmt="{:.0f}%", left=.32, h=2.9)


def case():
    b = lambda k: K.bench("c212-bm-sw-" + k); it = [("Median thread", "median"), ("Average thread: the bill", "mean"), ("Dearest tenth of threads", "p90")]
    CC.hbars("charts/mroute-case.svg", "The headline says 64%. The bill says 42%", "How much less a routed thread cost. LangChain's coding agent, live test over seven days", [(n, b(k), C.MONEY if k == "mean" else C.WAIT) for n, k in it], "Source: LangChain, 1 October 2026, grade C: 973 threads, half of them routed. Baseline: the dearest model for every thread.", fmt="{:.0f}% less", left=.27, h=3.3)


def evidence():
    CC.evidence("charts/mroute-evidence.svg", "Large savings against always the best, small ones against a simple rule", "Cost against the stated baseline: right is cheaper. For vLLM's router: tasks solved. Letter is the evidence grade.",
                [("", [("c212-bm-frugal-coqa", "FrugalGPT, worst of its three tests, against GPT-3"), ("c212-bm-coderoute", "Best learned router for code, against Opus 4.8"), ("c212-bm-openswe", "LangChain live test, against the dearest model"), ("c212-bm-or-terminal", "OpenRouter Auto Code, against Claude Opus 5.5"), ("c212-bm-lrb-best", "Best of six routers, against GPT-5")]),
                 ("", [("c212-bm-routellm-ood", "RouteLLM on new questions, against a coin toss"), ("c212-bm-relay-field", "vLLM's router, against a random mix"), ("c212-bm-reroute", "Router under attack"), ("c212-bm-or-deepswe", "OpenRouter Auto Code, against GPT-6.1 Sol")])],
                "Source: data/benchmarks.csv, May 2023 to December 2026. Quality differs between rows; see the table on the page.", left=.45, log=True)


def adoption():
    CC.adoption("charts/mroute-adoption.svg", "A mass product switched it on after 27 months, and off again by month 40", "Months after FrugalGPT, 9 May 2023",
                [("c212-ms-frugalgpt23", "Paper"), ("c212-ms-routellm24", "Open router code"), ("c212-ms-bedrock24", "Amazon preview"), ("c212-ms-gpt5", "ChatGPT,\non for all"), ("c212-ms-gpt5free", "Removed for\nfree users"), ("c212-ms-gpt5paid", "Removed for\npaying users")], "Source: data/milestones.csv: papers and release notes, 2023 to 2026. A part of it returned in ChatGPT on 14 December 2026.")


if __name__ == "__main__":
    before_after(); animation(); timeline(); family(); insight(); breakeven(); session(); coin(); cache(); case(); evidence(); adoption()
