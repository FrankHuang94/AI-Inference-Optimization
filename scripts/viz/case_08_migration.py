"""Pictures for case 2.19.8, a grammar service that changed its engine. Numbers come from scripts/calc/engine_move.py and data/."""
import sys
from datetime import date
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "calc"), str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import engine_move as M
from story_kit import steps
from svgkit import SVG

SL = "Source: Superhuman and Databricks, slides of June 2026"


def switch():
    s = SVG(960, 350, "The gateway that made the move possible", "Requests from the app reach a gateway that the company owns. It sends each request to the old vLLM servers, whose answer goes to the user, and a copy to the new engine, whose answer is compared and thrown away.")
    s.heading("The company kept one thing for itself: the door", "How a new engine was tested with real requests, and without risk for users")
    s.box(28, 150, 130, 66, "App", "red underlines while people type", C.INK, size=14, body_size=12); s.box(236, 140, 170, 86, "Own gateway", "can send every request either way", C.INK, size=15, body_size=12.5)
    s.box(520, 84, 210, 78, "Old engine", "own vLLM servers", C.COMPUTE, size=14, body_size=12.5); s.box(520, 206, 210, 78, "New engine", "run by Databricks", C.COMPUTE, size=14, body_size=12.5)
    s.box(790, 84, 142, 78, "Answer", "goes to the user", C.GOOD, size=14, body_size=12.5); s.box(790, 206, 142, 78, "Compare", "then throw away", C.DRAFT, size=14, body_size=12.5)
    s.line(160, 183, 233, 183, arrow=True); s.line(408, 170, 517, 126, arrow=True); s.line(408, 198, 517, 242, C.DRAFT, 2, "6 4", arrow=True); s.line(732, 123, 787, 123, arrow=True); s.line(732, 245, 787, 245, C.DRAFT, 2, "6 4", arrow=True)
    s.text(462, 128, "request", 12.5, C.INK2, anchor="middle"); s.text(456, 246, "copy", 12.5, C.INK2, anchor="middle")
    s.text(28, 316, "When the new engine failed, the gateway sent the traffic back.", 12.5, C.INK2)
    s.source("Source: Superhuman, 16 September 2026, and the talk of June 2026, simplified.")
    s.save("svg/move-switch.svg")


def equal():
    g = [[M.SAME_NEW, M.CROSS[0]], [M.CROSS[1], M.SAME_OLD]]; n = ("New engine", "vLLM")
    s = SVG(960, 320, "Share of answers that are exactly equal", f"New engine against itself {g[0][0]}%, vLLM against itself {g[1][1]}%, one against the other {g[0][1]}% and {g[1][0]}%.")
    s.heading("First measure how often an engine disagrees with itself", "Share of answers that are equal to the letter. Same model in 8 bits, all randomness off")
    for i in range(2):
        s.text(436 + i * 210, 102, n[i], 13.5, bold=True, anchor="middle"); s.text(318, 150 + i * 82, n[i], 13.5, bold=True, anchor="end")
        for j in range(2):
            c = C.GOOD if i == j else C.DRAFT; s.rect(336 + j * 210, 112 + i * 82, 200, 72, C.TINT[c], c, 1.6); s.text(436 + j * 210, 155 + i * 82, f"{g[i][j]:.2f}%", 20, bold=True, anchor="middle")
    s.text(772, 140, "Green: against itself.", 12.5, C.INK2); s.text(772, 162, "Yellow: against the", 12.5, C.INK2); s.text(772, 179, "other engine.", 12.5, C.INK2)
    s.source(SL + ", slide 22, grade D: number of requests not stated.")
    s.save("svg/move-equal.svg")


def rollout():
    d = [(date(2025, 11, 17), 0), (date(2025, 11, 21), 10), (date(2025, 12, 1), 10), (date(2025, 12, 5), 20), (date(2025, 12, 13), 50), (date(2026, 1, 4), 50)]; x = [(q[0] - d[0][0]).days for q in d]
    fig, ax = K.figure("The plan: half of the traffic in four weeks, with two pauses", "Planned share of the grammar traffic on the new engine, from a project plan", h=4.0, left=.08, bottom=.16, right=.95, top=.80)
    ax.plot(x, [q[1] for q in d], color=C.COMPUTE, lw=2.6, marker="o", ms=7)
    for a, b, y, t in ((5, 13, 58, "pause over\nThanksgiving"), (33, 48, 28, "pause over\nthe holidays")):
        ax.axvspan(a, b, color=C.TINT[C.WAIT], zorder=0); ax.text((a + b) / 2, y, t, ha="center", fontsize=10, color=C.INK2)
    for a, v, t in ((4, 10, "10%"), (18, 20, "20%"), (26, 50, "50%")):
        ax.text(a, v + 3, t, ha="right", fontweight="bold")
    ax.text(47, 60, "reported in June 2026:\nover 80%", ha="right", fontsize=10.5, fontweight="bold")
    ax.set_xticks((0, 14, 28, 45), ("17 Nov 2025", "1 Dec", "15 Dec", "1 Jan 2026")); ax.set_ylim(0, 72); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/move-rollout.svg", SL + ", slides 32 (the plan) and 34, read by eye.", "Planned share of traffic on the new engine", "Plan: 10% by 21 November 2025, 20% by 5 December, 50% by mid December. Reported in June 2026: over 80%")


def sixty():
    v = [M.BEFORE, M.BEFORE * M.FP8, M.BEFORE * M.FP8 * M.FEEDING, M.AFTER]; n = ("Start", "8-bit numbers", "More processes\nfeed the chip", "Smaller\nchanges"); c = (C.WAIT, C.DRAFT, C.COMPUTE, C.COMPUTE)
    fig, ax = K.figure("The famous 60% is not a gain over the old engine", "Requests a second for each H100, on the new engine only", h=4.0, left=.05, bottom=.2, right=.97, top=.78)
    for i, x in enumerate(v):
        ax.bar(i, x, width=.6, color=c[i]); ax.text(i, x + 25, f"{x:,.0f}" + ("" if i == 0 else f"  ({x / v[i - 1]:.2f}×)"), ha="center", fontweight="bold")
    ax.text(1, 480, "already in use on\nthe old engine", ha="center", fontsize=10, color=C.INK)
    ax.set_xticks(range(4), n); ax.set_ylim(0, 1400); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/move-sixty.svg", "Source: Databricks and Superhuman, 8 May 2026, grade D: load, version and starting point not explained. Steps: scripts/calc/engine_move.py.", "Requests a second for each chip", "; ".join(f"{a.replace(chr(10), ' ')}: {b:,.0f}" for a, b in zip(n, v)))


def engines():
    steps("svg/move-engines.svg", "The engine changed three times. The door stayed", "What ran the grammar model, from the first system to October 2026", "Own framework, then own vLLM servers, then Databricks from November 2025, then also vLLM run by CoreWeave in October 2026.",
          [("Own framework", "before vLLM", C.WAIT), ("Own vLLM servers", "until late 2025; still used for special models", C.COMPUTE), ("Databricks' engine", "from November 2025; over 80% by June 2026", C.COMPUTE), ("vLLM at CoreWeave", "by October 2026: 100,000 requests a second", C.GOOD)],
          "Source: Superhuman, September 2026; talks of June and October 2026. How the traffic is shared today is not public.", h=236)


if __name__ == "__main__":
    switch(); equal(); rollout(); sixty(); engines()
