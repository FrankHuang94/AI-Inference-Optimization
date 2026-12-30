"""Pictures for case 2.19.6, coding-agent traffic. Numbers come from scripts/calc/agent_traffic.py."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "calc"), str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import card_charts as CC
import agent_traffic as T
from svgkit import SVG

SRC = "Source: TraceLab v0.0.2, University of Washington, July 2026, our count, grade A"


def loop():
    s = SVG(960, 372, "How a coding agent uses the cache", "The agent's program on a laptop sends the whole history with every call. The seller keeps notes on it for a limited time. If the next call comes soon, only the new part is read. If the person takes a long break, everything is read again.")
    s.heading("Every call sends the whole history. A clock decides what it costs", "One session of a coding agent. Middle values of 665,000 calls")
    s.box(28, 104, 196, 92, "Agent on a laptop", "runs a tool, adds the result, calls again", C.INK, size=14, body_size=12.5); s.box(28, 232, 196, 70, "Person", "reads, thinks, has coffee", C.INK, size=14, body_size=12.5)
    s.box(420, 104, 220, 92, "The seller's model", "132,000 tokens in, of which 1,045 are new; 249 out", C.COMPUTE, size=14, body_size=12.5); s.box(712, 104, 220, 92, "Stored notes", "thrown away after a while, often 5 or 30 minutes", C.MEMORY, size=14, body_size=12.5)
    s.line(226, 134, 417, 134, arrow=True); s.line(417, 168, 226, 168, arrow=True); s.line(642, 150, 709, 150, C.MEMORY, 2.4, arrow=True); s.line(126, 230, 126, 199, arrow=True)
    s.text(322, 124, "whole history", 12.5, C.INK2, anchor="middle"); s.text(322, 186, "a few words", 12.5, C.INK2, anchor="middle")
    s.box(420, 232, 246, 70, "A tool answers", "next call after 1.1 seconds: the notes are there", C.GOOD, size=13.5, body_size=12.5); s.box(686, 232, 246, 70, "A person returns", "after 2 minutes, or after 20: the notes may be gone", C.BAD, size=13.5, body_size=12.5)
    s.source(SRC + ".")
    s.save("svg/traffic-loop.svg")


def rates():
    r = T.J["tracelab"]["rates"]; it = [("The middle call", "median_call"), ("All tokens, calls started by a tool", "tool_started"), ("All tokens", "token_weighted"), ("The average call", "mean_call"), ("The middle session", "median_session"), ("The average session", "mean_session"), ("All tokens, calls started by a person", "person_started")]
    CC.hbars("charts/traffic-rates.svg", "One data set, and hit rates from 83% to 99%", "Share of the input found in the cache, by what is averaged", [(n, 100 * r[k], C.MEMORY if k != "token_weighted" else C.GOOD) for n, k in it], SRC + ": 8,041 sessions of 52 people.", fmt="{:.0f}%", left=.36, xmax=112)


def pauses():
    J, n = T.J, T.I - T.P; b = [("First call", J["pauses"][:1]), ("Up to 1 minute", J["pauses"][1:3]), ("1 to 5 minutes", J["pauses"][3:4]), ("Over 5 minutes", J["pauses"][4:])]
    fig, ax = K.figure("A few long pauses cause most of the new reading", "Share of all calls and share of all newly read tokens, by the pause before the call", h=4.2, left=.05, bottom=.15, right=.97, top=.74); say = []
    for i, (t, q) in enumerate(b):
        u, v = 100 * sum(x["calls"] for x in q) / T.ALL["calls"], 100 * sum(x["I"] - x["P"] for x in q) / n
        ax.bar(i - .19, u, width=.34, color=C.WAIT); ax.bar(i + .19, v, width=.34, color=C.BAD if i == 3 else C.COMPUTE); ax.text(i - .19, u + 1.6, f"{u:.0f}%", ha="center"); ax.text(i + .19, v + 1.6, f"{v:.0f}%", ha="center", fontweight="bold"); say.append(f"{t}: {u:.1f}% of calls, {v:.1f}% of new tokens")
    ax.set_xticks(range(4), [q[0] for q in b]); ax.set_ylim(0, 102); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.WAIT, "calls"), (C.COMPUTE, "newly read tokens"))], loc="upper left", bbox_to_anchor=(.02, .85), ncols=2, fontsize=10)
    K.save(fig, "charts/traffic-pauses.svg", SRC + ".", "Calls and new tokens by pause", "; ".join(say))


def cliff():
    fig, ax = K.figure("One seller's clock is visible from outside", "Share of calls that lose more than half of their notes, by the pause before the call", h=4.3, left=.08, bottom=.17, right=.95, top=.80); say = []
    for a, c, n, dy in (("claude", C.BAD, "Claude Code", 6), ("codex", C.COMPUTE, "Codex", 4)):
        q = [x for x in T.J["cliff"] if x["agent"] == a and x["minute"] <= 8]; x = [z["minute"] + .5 for z in q]; y = [100 * z["lost"] for z in q]; ax.plot(x, y, "-o", color=c, lw=2.5, ms=7); ax.text(x[-1] + .1, y[-1], n, va="center", fontsize=11, color=C.INK2); say.append(f"{n}: " + ", ".join(f"{v:.0f}% at {u:.1f} minutes" for u, v in zip(x, y)))
    ax.axvline(5, color=C.INK2, lw=1.4, ls=(0, (5, 4))); ax.text(4.93, 44, "5 minutes: Anthropic's\nshorter lifetime", ha="right", fontsize=10.3, color=C.INK2)
    ax.set_xlabel("minutes since the last call"); ax.set_xlim(2, 9.8); ax.set_ylim(0, 55); ax.set_yticks((0, 20, 40), ("0", "20%", "40%"))
    K.save(fig, "charts/traffic-cliff.svg", SRC + ". Each point covers one minute.", "Calls that lost their notes", "; ".join(say))


def bills():
    k = ("1 minute", "5 minutes", "observed", "30 minutes", "1 hour", "never expires"); it = [("No cache", T.NONE, C.WAIT)] + [(T.NAMES[q], T.policy(q), C.GOOD if q == "observed" else C.MONEY) for q in k]
    CC.hbars("charts/traffic-bills.svg", "What the lifetime of the notes is worth", "Dollars for all 8,041 sessions, as if every call used a model at $2.00. By how long the notes live", it, "Source: scripts/calc/agent_traffic.py, a replay of TraceLab v0.0.2. $2.00 for a million new tokens, $0.10 cached, $2.50 to store ($4.00 for an hour), $10.00 written.", fmt=r"\${:,.0f}", left=.27)


def parts():
    S = [("Models in the trace: a tenth", None), ("Newer models: a twentieth", .05), ("Claude Fable 5.2: a fortieth", .025)]; fig, ax = K.figure("Cheaper reuse made the misses the expensive part", "What the bill is made of, by the price of a cached token against a new one", h=3.8, left=.29, bottom=.12, right=.96, top=.73); say = []
    for i, (n, c) in enumerate(S[::-1]):
        b = T.bill(T.J["policy"]["observed"], T.NEW * c) if c else T.own_prices()[1]; t = sum(b); u = 0
        for v, col, tc in zip(b, (C.COMPUTE, C.MEMORY, C.MONEY), ("white", C.INK, C.INK)):
            ax.barh(i, 100 * v / t, left=u, height=.56, color=col); ax.text(u + 50 * v / t, i, f"{100 * v / t:.0f}%", ha="center", va="center", color=tc, fontweight="bold"); u += 100 * v / t
        say.append(f"{n}: new {b[0] / t:.0%}, cached {b[1] / t:.0%}, written {b[2] / t:.0%}")
    ax.set_yticks(range(3), [q[0] for q in S[::-1]]); ax.set_xticks([]); ax.grid(False); ax.set_xlim(0, 100); ax.spines["bottom"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.COMPUTE, "new text"), (C.MEMORY, "cached text"), (C.MONEY, "written text"))], loc="upper left", bbox_to_anchor=(.02, .825), ncols=3, fontsize=10)
    K.save(fig, "charts/traffic-parts.svg", "Source: scripts/calc/agent_traffic.py, December 2026: TraceLab's token counts at list prices. The first bar uses the price of each model that was really used.", "Parts of the bill", "; ".join(say[::-1]))


if __name__ == "__main__":
    loop(); rates(); pauses(); cliff(); bills(); parts()
