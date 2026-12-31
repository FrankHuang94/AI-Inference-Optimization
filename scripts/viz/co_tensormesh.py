"""Pictures for the Tensormesh deep dive. Data: milestones, prices; data/calc/tensormesh_swarm_limits.csv, cache_backends.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import company_kit as Q
from timeline import column_timeline

ME = "tensormesh"
N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def timeline():
    column_timeline("svg/tensormesh-timeline.svg", "Two years of research, three products in eleven months", "Gray: research and free code. Blue: product. Orange: money. Violet: partner. Red: trouble.",
                    "Timeline from October 2023 to December 2026.",
                    [("c25-ms-cachegen23", "CacheGen: shrink a model's notes and send them", C.INK2), ("c23-ms-09", "CacheBlend: reuse text from the middle of a prompt", C.INK2), ("c25-ms-lmcache24", "First code of LMCache", C.INK2), ("f36-ms-tm-stealth25", "The company appears, with $4.5M", M),
                     ("tm8-ms-saas-beta25", "Product 1: a website that starts models on rented chips", N), ("tm8-ms-beta22", "Product 2: tokens, with cached text free", N), ("f36-ms-tm-saas26", "$20M; the token service leaves its test phase", M), ("f36-ms-tm-platform26", "Product 3: software for the customer's own machines", N),
                     ("f36-ms-lm-cve26", "A severe hole in LMCache becomes public", B), ("tm8-ms-valkey26", "A test with coding agents, raw records included", N), ("tm8-ms-redhat26", "Red Hat certifies the software", X), ("tm8-ms-gmi26", "GMI Cloud builds it in; Samsung invests", X)],
                    "Source: data/milestones.csv; papers, code and company posts, 2023 to 2026.")


def doors():
    Q.doors("svg/tensormesh-doors.svg", "What it sells now is software, not tokens", "December 2026",
            [("Platform", "Software for the customer's own machines, built around LMCache", "By quote", "The unit of the price is not public"), ("LMCache", "The free core", "Nothing", "Apache 2.0, anyone may use it"),
             ("Inside a cloud", "Part of a service that GMI Cloud sells", "Paid to GMI", "Since 10 December 2026"), ("Demonstrator", "What is left of the token service", "Pay per token, cached text free", "gpt-oss-120b: $0.15 in, $0 cached, $0.60 out")],
            "Source: tensormesh.ai, its manual and its public price list, opened 30 December 2026.")


def stack():
    Q.stack("svg/tensormesh-stack.svg", "A paid shell around a free core", "Parts named in the manual of version 1.1", "Runs beside the customer's model servers",
            [("Private", "sold", C.COMPUTE, [("Operator and console", "installs, watches, sets limits"), ("CacheBlend", "the method that finds text again anywhere; its part inside the engine"), ("Routing add-on", "for llm-d")]),
             ("Open, led by it", "free", C.MEMORY, [("LMCache", "stores a model's notes and finds them again: chip, memory, drive, neighbor")]),
             ("Open, by others", "free", C.INK2, [("vLLM", "first choice"), ("SGLang", "since version 1.1"), ("Dynamo, llm-d", "send requests where notes lie")]),
             ("The customer's", "", C.INK, [("Chips, memory, drives, network", "tested on NVIDIA; for AMD the customer tests")])],
            "Source: Tensormesh manual, version 1.1.0, December 2026.",
            "Private: operator, console, CacheBlend, routing add-on. Open and led by Tensormesh: LMCache. Open by others: vLLM, SGLang, Dynamo, llm-d. The customer's: chips, memory, drives, network.")


def limits():
    q = {r["limit_s"]: r for r in Q.calc("tensormesh_swarm_limits.csv")}; k = ["0.5", "2", "5", "10", "all"]; lab = ["half a second", "2 seconds", "5 seconds", "10 seconds", "whenever"]
    fig, ax = K.figure("4.5 times for the impatient. For the patient the test hits its ceiling", "Answers that start in time over a fast network, new method against plain prefix caching, by the wait that users accept", h=4.7, bottom=.2)
    full = float(q["all"]["D-rdma"])
    for i, (a, t) in enumerate(zip(k, lab)):
        v = float(q[a]["D_over_C_fast_network"]); cap = float(q[a]["D-rdma"]) > .98 * full; ax.bar(i, v, width=.52, color=C.TINT[N] if cap else N, edgecolor=N, lw=1.3); ax.text(i, v + .1, ("at least " if cap else "") + (f"{v:.1f} times" if a != "all" else f"{v:.2f} times"), ha="center", fontweight="bold", fontsize=11.5)
    ax.axhline(1, color=C.INK, lw=1.3)
    ax.set_xticks(range(5), [t + ("\n(limit in the post)" if a == "2" else "") for a, t in zip(k, lab)], fontsize=11); ax.set_ylim(0, 5.3); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/tensormesh-limits.svg", "Source: Momento and Tensormesh, 23 November 2026, raw records counted again by us (data/calc/tensormesh_swarm_limits.csv), grade C. 900 recorded requests of 300 coding agents, replayed at ten times the real speed; Qwen3-Coder-30B on four RTX PRO 6000. Pale: the new method had answered all that the schedule sent, so the test cannot show more. Line at 1: no gain.",
           "Gain from CacheBlend by allowed waiting time", "; ".join(f"{t}: {float(q[a]['D_over_C_fast_network']):.2f} times" for a, t in zip(k, lab)))


def move():
    b = {r["benchmark_id"]: r for r in K.rows("benchmarks.csv")}; without = lambda i: float(b[i]["baseline"].split("(")[1].split(" s")[0]); w = [("Switches server at every turn", "tm8-bm-unsw-alternate"), ("Stays on one server", "tm8-bm-unsw-stay")]
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.2), sharey=True); fig.subplots_adjust(top=.70, bottom=.17, left=.04, right=.98, wspace=.12); alt = []
    fig.text(.03, .94, "A shared store helps the user who moves, not the one who stays", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, .87, "Seconds for a talk of six turns that begins with 128,000 tokens; two servers with one GPU each. Less is better.", fontsize=10.5, color=C.INK2, va="center")
    for ax, (t, i) in zip(axs, w):
        v = [without(i), float(b[i]["throughput"])]; alt.append(f"{t}: {v[0]:.1f} seconds without, {v[1]:.1f} with the store")
        for x, (y, c) in enumerate(zip(v, (C.WAIT, C.MEMORY))):
            ax.bar(x, y, width=.5, color=c); ax.text(x, y + 2, f"{y:.1f} s", ha="center", fontweight="bold", fontsize=12)
        ax.set_title(t, fontsize=11.5, loc="left", fontweight="bold", pad=10); ax.set_xticks([0, 1], ["without", "with a shared store"], fontsize=10.5); ax.set_ylim(0, 86); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/tensormesh-move.svg", "Source: Frank Li, UNSW Sydney, 14 September 2026 (arXiv 2609.15021), grade B. Qwen3.8-27B, vLLM 0.28.0, LMCache 0.5.4 after two repairs.", "Shared store with and without a change of server", "; ".join(alt))


def gift():
    P = {r["price_id"]: r for r in K.rows("prices.csv")}; share = lambda i: float(P[i]["cached_input_usd_per_mtok"]) / float(P[i]["input_usd_per_mtok"]); day = "2026-12-30"
    new, cached, out = 5000, 45000, 500; p, o = .15, .60; base = (new * p + out * o) / 1e6; dec = sorted(float(r["cached_input_usd_per_mtok"]) / float(r["input_usd_per_mtok"]) for r in P.values() if r["as_of"] >= "2026-12" and r["cached_input_usd_per_mtok"] and float(r["input_usd_per_mtok"] or 0) > 0); mid = dec[len(dec) // 2]
    q = [r for r in Q.calc("fixed_model_gpt_oss_120b.csv") if r[day + " input"]]; none = sum(not r[day + " cached"] or float(r[day + " cached"]) >= float(r[day + " input"]) for r in q); apr = share("c22-pr-v4f")
    t = [("free\n(Tensormesh)", 0, C.MEMORY), ("2%: DeepSeek,\n27 April and today", .02, C.WAIT), (f"{mid:.0%}: middle of\n{len(dec)} prices, Dec.", mid, C.WAIT), (f"{apr:.0%}: DeepSeek,\n24 to 26 April", apr, C.WAIT), (f"100%: {none} of {len(q)} sellers\nof this very model", 1, C.WAIT)]
    fig, ax = K.figure("How much the gift is worth depends on the rival", "Cost of the same call if cached text costs a share of the price of new text. Free = 1.", h=4.5, bottom=.21)
    for i, (n, s, c) in enumerate(t):
        v = (base + cached * p * s / 1e6) / base; ax.bar(i, v, width=.52, color=c); ax.text(i, v + .1, f"{v:.2f}" if s else "1", ha="center", fontweight="bold", fontsize=12)
    ax.set_xticks(range(5), [q[0] for q in t], fontsize=10); ax.set_ylim(0, 8.4); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/tensormesh-gift.svg", "Source: our calculation with Tensormesh's prices for gpt-oss-120b: 50,000 tokens in, 90% of them cached, 500 out. Shares: data/prices.csv (DeepSeek V4 Flash, 24 April 2026; V4.1 Flash 1214 and all other prices, December 2026) and data/calc/fixed_model_gpt_oss_120b.csv.", "Relative cost of one call by price of cached text", "; ".join(f"{n.split(chr(10))[0]}: {(base + cached * p * s / 1e6) / base:.2f}" for n, s, _ in t))


def runs():
    t = [("What the engine already has", 457), ("Mooncake", 128), ("others", 60), ("LMCache", 13)]
    fig, ax = K.figure("Public tests mostly use what the engine already has", "658 benchmark results that keep notes outside the chip, by the store they used", h=3.5, left=.27, bottom=.15)
    for i, (n, v) in enumerate(reversed(t)):
        ax.barh(i, v, height=.56, color=C.MEMORY if n == "LMCache" else C.WAIT); ax.text(v + 6, i, str(v), va="center", fontweight="bold")
    ax.set_yticks(range(4), [q[0] for q in reversed(t)]); ax.set_xlim(0, 510); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/tensormesh-runs.svg", "Source: InferenceX, read 30 December 2026, our count (page 3.6). Many of the results come from chip makers.", "Stores used in 658 public benchmark results", "Built into the engine 457, Mooncake 128, others 60, LMCache 13.")


def advantage():
    Q.advantage("charts/tensormesh-advantage.svg", ME, "Tensormesh", "Strong authors, small purse")


if __name__ == "__main__":
    timeline(); doors(); stack(); limits(); move(); gift(); runs(); advantage()
