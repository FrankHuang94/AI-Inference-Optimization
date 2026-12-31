"""Pictures for comparison 4.5.4 (private against open engines). Data: data/calc/engine_comparisons.csv, tilert_vs_open.csv, engine_leads.csv, profile_facts.csv (musmith); rules in scripts/calc/private_vs_open.py."""
import re
import sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parents[1] / "calc"))
import palette as C
import chartkit as K
import mini_kit as Z
import private_vs_open as E

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD
COL = {"seller": (M, "seller, maker or user alone"), "public": (C.WAIT, "its own run beside public ones"), "audited": (N, "audited contest"), "neutral": (G, "neutral site")}


def forty():
    q = E.rows(); n = len(q); fig, ax = K.figure(f"Only {sum(E.side(r) in ('audited', 'neutral') for r in q)} of {n} comparisons had a judge", "Private engine · open engine, by date. The open one = 1. Lines run from the lowest to the highest claim", h=9.4, left=.335, right=.965, top=.885, bottom=.075); seen = set()
    open_name = lambda t: "best public" if t.startswith("best") else "not named" if "not named" in t else t.replace(" and ", ", ")
    short = lambda r: re.split(r", engine|, engines| with | \(", r["private_side"])[0].replace(" FireAttention", "").replace("muSmith", "µSmith").replace(" Mooncake platform", "").replace(" Tulip and ROSE", "").replace(" LLMBoost", "") + " · " + open_name(r["open_engine"])
    for i, r in enumerate(q):
        y = n - 1 - i; v = [float(r[k]) for k in ("low", "middle", "high") if r[k]]; s = E.side(r); c = COL[s][0]; seen.add(s)
        ax.plot([min(v), max(v)], [y, y], color=c, lw=3.4, alpha=.55, solid_capstyle="round", zorder=2); ax.scatter([max(v)], [y], s=46, color=c, edgecolors="white", linewidths=.9, zorder=3)
        ax.text(max(v) * 1.07, y, f"{max(v):g}", va="center", fontsize=8.6, color=C.INK2)
    ax.axvline(1, color=C.INK2, lw=1.4, ls=(0, (6, 4))); ax.set_xscale("log"); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.set_xticks([1, 2, 4, 8, 16], ["equal", "2x", "4x", "8x", "16x"]); ax.set_xlim(.85, 22)
    ax.set_yticks(range(n), [f"{short(r)}, {r['date'][:4]}" for r in q[::-1]], fontsize=9); ax.set_ylim(-.8, n - .2); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0)
    fig.legend(handles=[K.plt.Line2D([], [], marker="o", color=COL[k][0], ls="", ms=8, label=COL[k][1]) for k in COL if k in seen], loc="upper left", bbox_to_anchor=(.02, .935), ncols=4, fontsize=10, handletextpad=.2)
    K.save(fig, "charts/eng-forty.svg", "Source: published comparisons, 30 October 2023 to 29 December 2026, by one rule, data/calc/engine_comparisons.csv, grades A to D. Different kinds of gains.", "Claimed gains of private engines over open ones, by tester", "; ".join(f"{k}: {sum(E.side(r) == k for r in q)}" for k in COL))


def tilert():
    q = [r for r in E.rows("tilert_vs_open.csv") if r["like_runs"] == "yes"]; x = [float(r["tokens_s_user_p90"]) for r in q]; y = [float(r["tilert_to_sglang"]) for r in q]
    fig, ax = K.figure("At normal speeds level, at high ones up to 2.4 times the work", "Work of each chip with TileRT, SGLang = 1, read at the same speed for each user", h=3.7, left=.07, right=.96, top=.79, bottom=.21)
    ax.plot(x, y, color=N, lw=2.6, marker="o", ms=8, mec="white"); ax.axhline(1, color=C.INK2, lw=1.4, ls=(0, (6, 4)))
    for a, b in zip(x, y):
        ax.annotate(f"{b:.2f}", (a, b), xytext=(0, 9), textcoords="offset points", ha="center", fontsize=10.5, fontweight="bold")
    ax.set_ylim(.8, 2.8); ax.set_yticks([1, 1.5, 2, 2.5], ["equal", "1.5x", "2x", "2.5x"]); ax.set_xticks([250, 300, 350, 400, 450]); ax.set_xlim(215, 460); ax.set_xlabel("tokens a second for each user (nine of ten users get at least this)", fontsize=10)
    K.save(fig, "charts/eng-tilert.svg", "Source: InferenceX, 22 and 23 December 2026, DeepSeek V4.1 Flash on NVIDIA GB300 racks, 4 bits, coding sessions, both sides at equal speed by the site's calculator, grade B. TileRT ran on the writing chips only; its reading chips ran vLLM.", "TileRT against SGLang by speed", "; ".join(f"{a:.0f} tokens a second: {b:.2f}" for a, b in zip(x, y)))


def leads():
    q = sorted(E.rows("engine_leads.csv"), key=lambda r: int(r["days"])); lab = {"µSmith": "µSmith, one user", "DeepSeek": "DeepSeek's private system", "TileRT: GLM": "TileRT on AMD, one user", "Fireworks": "Fireworks' 8-bit engine", "Moonshot": "Moonshot's split with a store", "Orca": "Orca, joining at every step", "TileRT: the": "TileRT, a step as one program"}
    items = [(next(v for k, v in lab.items() if r["lead"].startswith(k)), int(r["days"]), N if r["kind"] == "result" else C.WAIT, f"{r['days']} days, {r['caught_by']}") for r in q]
    Z.bars("charts/eng-leads.svg", "Three leads were matched within 73 days", "Days until an open engine did about the same (blue) or got the same feature (gray)", items, "Source: papers, posts, release dates and InferenceX, 2022 to 2026, data/calc/engine_leads.csv, grades A to C. Orca: by the month of its paper.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.3, xmax=430)


def cost():
    q = {r["label"]: r for r in Z.facts("musmith", "cost")}; lo, hi, small = (q[k] for k in ("cheapest of six models on GB300", "dearest of six models on GB300", "one small model on an A100")); h = float(hi["value"])
    Z.flow("svg/eng-cost.svg", "An engine for one model on one chip, written by agents", "What the authors of µSmith report for building it", f"Claude Code writes, measures and corrects. {float(lo['value']):,.0f} to {h:,.0f} chip hours, 4 to 22 days for each model.",
           [("Agents write", "Claude Code with Claude Opus 5.5", X), ("The chips test", f"{float(lo['value']):,.0f} to {h:,.0f} chip hours for each of six models", N), ("Time", "4 to 22 days for each model", C.WAIT), ("Price of the chips", f"${5 * h / 1000:,.0f}K to ${8 * h / 1000:,.0f}K at most, at $5 to $8 an hour (our assumption)", M)],
           "Source: µSmith, arXiv 2612.02898, 1 December 2026, NVIDIA and University of Toronto, grade C.", "Not given: what the agents themselves cost. No code is public. Another engine is needed for the next model and the next chip.")


if __name__ == "__main__":
    forty(); tilert(); leads(); cost()
