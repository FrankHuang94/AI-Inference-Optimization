"""Pictures for the Fireworks AI deep dive. Data: milestones, funding, revenue, prices, benchmarks; ranks in data/calc/seller_ranks.csv."""
import datetime as D
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import company_kit as Q
from story_kit import near_misses
from timeline import column_timeline

ME = "fireworks_ai"
N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def timeline():
    column_timeline("svg/fireworks-timeline.svg", "Four years of growth, then two break-ins found in one month", "Blue: product. Orange: money. Violet: purchase or partner. Green: adoption. Red: something went wrong.",
                    "Timeline of Fireworks AI from September 2022 to December 2026.",
                    [("fw8-ms-founded22", "Founded by seven people from Meta and Google", C.INK2), ("fw8-ms-platform23", "First product: an interface that runs and tunes open models", N), ("c21-ms-fireattention24", "FireAttention, its own closed kernels", N),
                     ("fund_fireworks_ai_2024-07-11_01", "Series B, $52M at $552M", M), ("fw8-ms-fireoptimizer24", "A guesser trained on each customer's text", N), ("fw8-ms-amd24", "Kernels for AMD's MI300", N), ("fw8-ms-rft25", "Training by reward, as a service", N),
                     ("fund_fireworks_ai_2025-10-28_02", "Series C, $250M at $4B", M), ("fw8-ms-hathora26", "Buys Hathora, a placer of game servers, and opens inside Microsoft's cloud", X), ("fw8-ms-composer26", "Cursor writes that Fireworks runs the inference for its training", G),
                     ("fund_fireworks_ai_2026-07-16_03", "Series D, $1.5B at $17.5B", M), ("fw8-ms-nexus26", "Nexus, a router for coding tools", N), ("fw8-ms-breach1-26", "First break-in found", B), ("fw8-ms-breach2-26", "Second break-in begins", B), ("fw8-ms-notion26", "Notion disconnects", B),
                     ("fw8-ms-cursor-leaves26", "Cursor: all traffic moved away", B), ("fw8-ms-ultrafast26", "Ultra-fast mode opens to all", N), ("fw8-ms-owngpus26", "Job post: will own GPUs from January 2027", N)],
                    "Source: data/milestones.csv and data/funding.csv; company posts, law firm, customers' posts, 2022 to 2026.")


def value():
    Q.rounds("charts/fireworks-value.svg", ME, "From $552 million to $17.5 billion in two years", "Value by round, after the new money, billions of US dollars. For Series B the basis is not stated.",
             "Source: data/funding.csv. Series C and D: the company's law firm calls both values post-money (D). Series A: press, amount only (E).", "Series A in 2022 brought 25 million dollars, value not published. Series B: 552 million in July 2024. Series C: 4 billion in October 2025. Series D: 17.5 billion in July 2026.")


def revenue():
    r = [q for q in K.rows("revenue.csv") if q["company_id"] == ME and q["figure_usd_m"]]
    when = {"fw8-rev-2024": "2024-12-31", "fw8-rev-202507": "2025-07-29", "fw8-rev-2025": "2025-12-31", "fw8-rev-202605": "2026-05-20", "fw8-rev-202609": "2026-09-15"}
    fig, ax = K.figure("No revenue figure since Notion and Cursor left", "Yearly run rate, millions of US dollars. Filled: said by the company. Hollow: press or estimate, grade E.", h=4.7, bottom=.16)
    day = lambda s: D.date.fromisoformat(s if len(s) == 10 else s + "-15"); pts = []
    for q in r:
        d = day(when.get(q["revenue_id"], q["as_of"])); v = float(q["figure_usd_m"]); own = q["evidence"] == "D"
        ax.scatter([d], [v], s=110 if own else 80, facecolor=C.MONEY if own else C.SURFACE, edgecolor=C.MONEY, linewidths=2, zorder=4)
        lab = {"above": "above ", "about": "about "}.get(q["qualifier"], ""); t = f"{lab}\\${v:,.0f}M" if v < 1000 else f"{lab}\\${v / 1000:g}B"
        left = q["revenue_id"] in ("fw8-rev-202507", "fw8-rev-202605", "rev_fireworks_ai_2026-07-16_02", "fw8-rev-202609")
        low = q["revenue_id"] == "fw8-rev-2025"
        ax.annotate(t, (d, v), xytext=(-10 if left else 0, 8 if left else -11 if low else 11), textcoords="offset points", ha="right" if left else "center", va="center" if left else "top" if low else "bottom", fontsize=10, fontweight="bold" if own else "normal"); pts.append((d, v))
    ax.axvspan(D.date(2026, 10, 6), D.date(2026, 11, 13), color=C.TINT[C.BAD], zorder=1); ax.text(D.date(2026, 11, 20), 1290, "✕ break-ins;\nNotion and\nCursor leave", fontsize=9.5, color=C.INK, va="top")
    ax.set_xlim(D.date(2024, 9, 1), D.date(2027, 3, 1)); ax.set_ylim(0, 1700); ax.set_yticks(range(0, 1501, 500), ["0", "\\$500M", "\\$1.0B", "\\$1.5B"])
    ax.set_xticks([D.date(2025, 1, 1), D.date(2025, 7, 1), D.date(2026, 1, 1), D.date(2026, 7, 1), D.date(2027, 1, 1)], ["Jan 2025", "Jul 2025", "Jan 2026", "Jul 2026", "Jan 2027"]); ax.grid(axis="x", visible=False)
    K.save(fig, "charts/fireworks-revenue.svg", "Source: data/revenue.csv. Company: posts of October 2025 and July 2026. Hollow: The Information (relayed), a relayed post by the chief executive, and estimates by Sacra.",
           "Fireworks AI: public revenue figures", "; ".join(f"{d}: {v:g} million" for d, v in sorted(pts)) + ". Shaded: 6 October to 13 November 2026, break-ins and two customers leaving.")


def doors():
    Q.doors("svg/fireworks-doors.svg", "Four ways to buy, from shared chips to a router", "List prices of 30 December 2026",
            [("Serverless", "Open models on shared chips, in several classes of speed and price", "Pay per million tokens", "DeepSeek V4.1 Flash 1214: $0.15 in, $0.60 out"),
             ("Dedicated chips", "Your own model on GPUs that nobody else uses", "Pay per GPU-second", "H100 at $8 an hour, B300 at $15"),
             ("Training", "Tuning a model on your data, alone or with its researchers", "Pay per token or GPU-hour", "From $8 a GPU-hour; joint work by contract"),
             ("Nexus", "A router inside coding tools that picks a model for each step", "Pay per month", "$8 to $200, or $10 a seat for teams")],
            "Source: Fireworks AI price page and documentation, opened 30 December 2026.")


def tiers():
    p = {r["price_id"]: r for r in K.rows("prices.csv")}
    t = [("Ultra-fast", "w-pr-fw-03", "three to six times the speed"), ("Priority", "fw8-pr-21", "served first at peak"), ("Standard", "fw-price-07", ""), ("Flex, or Spot", "fw8-pr-22", "slower, or may be refused"), ("Flex Spot", "fw8-pr-23", "both")]
    fig, ax = K.figure("One model, a sixteenfold range of prices", "US dollars per million output tokens, DeepSeek V4.1 Flash 1017 at Fireworks AI, 30 December 2026", h=3.9, left=.17, bottom=.12)
    for i, (n, k, what) in enumerate(reversed(t)):
        v = float(p[k]["output_usd_per_mtok"]); ax.barh(i, v, height=.55, color=C.MONEY); ax.text(v + .06, i, f"\\${v:.2f}" + (f"   {what}" if what else ""), va="center", fontweight="bold" if not what else "normal", fontsize=10.5)
    ax.set_yticks(range(len(t)), [q[0] for q in reversed(t)], fontweight="bold"); ax.set_xlim(0, 7.8); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/fireworks-tiers.svg", "Source: Fireworks AI documentation, price table; data/prices.csv. The words on speed are the company's.", "Five prices for one model", "Ultra-fast 4.80 dollars, Priority 1.50, Standard 1.20, Flex or Spot 0.60, Flex Spot 0.30 for a million output tokens.")


def stack():
    Q.stack("svg/fireworks-stack.svg", "The engine is its own; the chips belong to others", "Only parts that Fireworks or a supplier has documented", "Customers: GitHub, GitLab, Harvey, Vercel and others",
            [("Private", "own code", C.COMPUTE, [("FireAttention", "serving engine and kernels, for NVIDIA and AMD"), ("FireOptimizer", "picks number format, layout and guesser"), ("Ultra-loop", "AI agents that propose and test engine changes"), ("Virtual Cloud, Nexus", "places work over clouds; picks a model")]),
             ("Open source", "anyone can use it", C.INK2, [("PyTorch", "in a build of its own"), ("FlashAttention-4", "base of the one kernel that it opened"), ("Cookbook, Eval Protocol", "recipes and tests, its own projects")]),
             ("Rented", "paid to others", C.MONEY, [("More than 20 suppliers", "press, July 2026"), ("IREN, Era4", "contracts over several years"), ("AWS, Oracle, Microsoft", "named partners"), ("TensorWave", "AMD chips only")])],
            "Source: Fireworks AI posts and documentation, 2024 to 2026; IREN filings, November 2025 and July 2026; CNBC, 16 July 2026.",
            "Private: FireAttention engine, FireOptimizer, Ultra-loop, Virtual Cloud and Nexus. Open source: PyTorch, FlashAttention-4, its cookbook and Eval Protocol. Rented: more than 20 suppliers, among them IREN, Era4, AWS, Oracle, Microsoft and TensorWave.")


def ranks():
    Q.ranks("charts/fireworks-ranks.svg", ME, "Fireworks AI", "Paying more buys speed; standard tiers are mostly cheap and slow", "Fireworks' place among all measured offers of each model, 30 December 2026. Left is best.")


def breakins():
    near_misses("svg/fireworks-breakins.svg", "Two break-ins, and what the customers did", "All dates 2026. Each line is told by the party that it names.",
                "Table of seven events from August to November 2026: two break-ins at Fireworks, a first bulletin that later ones widened, stolen data used against Cursor, Notion and Cursor leaving, and lawsuits against Uber and Fireworks.",
                [("3 Aug to 7 Oct", "First break-in", "Stolen internal credentials and a hole in one service. Secrets, model files and data sets of a small number of customers. At Uber, a customer, data of 149,346 people", "Fireworks, bulletin of 17 November; Uber's report to Oregon (The Register)"),
                 ("9 Oct", "First bulletin", "No sign that models, data sets or personal data were touched", "Fireworks, first bulletin. Two later ones widened it"),
                 ("23 to 30 Oct", "Second break-in", "Through a hacked cloud provider. Billing data of all accounts; data sets, models or secrets of a small number", "Fireworks, bulletin of 17 November"),
                 ("To 29 Oct", "Cursor", "A key that it had given to Fireworks opens stored data (day not given). With another stolen credential the attacker plants a false copy of Anthropic's Claude Code plug-in in Cursor's store. Anthropic's product was not at fault", "Cursor, 13 November"),
                 ("3 Nov", "Notion", "Cuts the connection, deletes its data the next day. Under 1% of its workspaces were touched", "Notion's advisory"),
                 ("13 Nov", "Cursor", "Has moved all its traffic away from Fireworks", "Cursor, 13 November"),
                 ("17 Nov", "A driver of Uber", "Sues Uber and Fireworks for all whose data was stolen. We found no ruling", "Complaint, federal court in San Francisco")],
                "Source: Fireworks AI security bulletins, Cursor and Notion, October and November 2026; The Register and court file 3:26-cv-13917, 17 November 2026.", heads=("When", "Who", "What happened", "Who says so"), cols=(118, 150, 350, 286), last=False)


def faros():
    r = {q["benchmark_id"]: q for q in K.rows("benchmarks.csv")}["fw8-bm-faros-pilot"]
    new = float(r["throughput"]); old = 1572.52 / 10756; mix = .87 * new + .13 * old
    fig, (a, b) = K.plt.subplots(1, 2, figsize=(9.6, 4.3), gridspec_kw=dict(width_ratios=[1.1, 1])); fig.subplots_adjust(top=.7, bottom=.2, left=.04, right=.97, wspace=.5)
    fig.text(.03, 1 - .32 / 4.3, "A fifth of the cost, about what the price lists predict", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 4.3, "Faros AI sends its Claude Code requests to GLM 5.2 on Fireworks for five days, July 2026", fontsize=10.5, color=C.INK2, va="center")
    a.set_title("US cents for each request", loc="left", fontsize=11.5, fontweight="bold")
    for i, (v, c, t) in enumerate([(old, C.INK2, "Claude Opus 4.8"), (new, C.MONEY, "GLM 5.2 on\nFireworks"), (mix, C.TINT[C.MONEY], "with 13% sent back\nto Opus (model)")]):
        a.bar(i, v * 100, width=.56, color=c, edgecolor=C.MONEY if i == 2 else "none", lw=1.4); a.text(i, v * 100 + .35, f"{v * 100:.1f}", ha="center", fontweight="bold")
    a.set_xticks(range(3), ["Claude Opus 4.8", "GLM 5.2 on\nFireworks", "with 13% sent back\nto Opus (model)"], fontsize=10); a.set_ylim(0, 17); a.set_yticks([]); a.grid(False); a.spines["left"].set_visible(False)
    b.set_title("How many times dearer Opus is", loc="left", fontsize=11.5, fontweight="bold")
    p = {q["price_id"]: q for q in K.rows("prices.csv")}; o, g = p["e06-pr-opus48"], p["fw8-pr-05"]
    rows = [("list price, input", float(o["input_usd_per_mtok"]) / float(g["input_usd_per_mtok"])), ("list price, cached", float(o["cached_input_usd_per_mtok"]) / float(g["cached_input_usd_per_mtok"])), ("list price, output", float(o["output_usd_per_mtok"]) / float(g["output_usd_per_mtok"])), ("measured, a request", old / new)]
    for i, (t, v) in enumerate(reversed(rows)):
        b.barh(i, v, height=.5, color=C.MONEY if i == 0 else C.WAIT); b.text(v + .1, i, f"{v:.1f}×", va="center", fontweight="bold")
    b.set_yticks(range(4), [q[0] for q in reversed(rows)], fontsize=10); b.set_xlim(0, 7); b.set_xticks([]); b.grid(False); b.spines["bottom"].set_visible(False)
    K.save(fig, "charts/fireworks-faros.svg", "Source: Faros AI, 11 August 2026, grade C; list prices of July 2026 in data/prices.csv. The two costs come from different meters, weeks, people and tasks. The third bar is our arithmetic.",
           "Faros AI: cost of a coding request on two models", f"Opus 4.8 {old * 100:.1f} cents a request, GLM 5.2 on Fireworks {new * 100:.1f}, with 13 percent of requests sent back to Opus about {mix * 100:.1f}. Price ratios: " + ", ".join(f"{t} {v:.1f}" for t, v in rows))


def advantage():
    Q.advantage("charts/fireworks-advantage.svg", ME, "Fireworks AI", "Talent and choice of chips stand out; little is hard to copy")


if __name__ == "__main__":
    timeline(); value(); revenue(); doors(); tiers(); stack(); ranks(); breakins(); faros(); advantage()
