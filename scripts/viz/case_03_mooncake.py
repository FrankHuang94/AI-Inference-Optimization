"""Pictures for case 2.19.3, Moonshot's Mooncake. Numbers come from scripts/calc/mooncake_trace.py and data/."""
import json
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "calc"), str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import card_charts as CC
import mooncake_trace as T
from svgkit import SVG

R = json.loads(T.OUT.read_text())


def design():
    s = SVG(960, 420, "Mooncake: one store of notes, and two groups of servers around it", "Requests reach the Conductor. It chooses a server that reads and a server that writes. Every server gives its ordinary memory to one shared store of notes. Reading servers fetch old notes from it and add new ones; writing servers take the finished notes.")
    s.heading("The store is in the middle, and the chips stand around it", "Kimi's serving system as described in 2024 and 2025, simplified")
    s.box(28, 104, 150, 86, "Conductor", "picks the smallest sum of fetching, waiting and reading", C.INK, size=14, body_size=12); s.text(28, 88, "requests", 12.5, C.INK2)
    s.box(258, 92, 268, 110, "Servers that read", "eight chips each; take a prompt, fetch its old notes, read only what is new", C.COMPUTE, size=15, body_size=12.5)
    s.box(664, 92, 268, 110, "Servers that write", "eight chips each; take the finished notes and write the answer", C.MEMORY, size=15, body_size=12.5)
    s.rect(258, 258, 674, 96, C.TINT[C.NETWORK], C.NETWORK, 1.8); s.text(595, 284, "One shared store of notes", 16, bold=True, anchor="middle"); s.text(595, 304, "built from the ordinary memory of every server, 1 TB each, later with drives", 12.5, C.INK2, anchor="middle")
    for i in range(16):
        s.rect(278 + i * 40.2, 318, 34, 22, C.SURFACE, C.NETWORK, 1.1, 4)
    s.line(180, 147, 255, 147, arrow=True); s.line(340, 256, 340, 205, C.NETWORK, 2.4, arrow=True); s.line(444, 204, 444, 255, C.NETWORK, 2.4, arrow=True); s.line(798, 256, 798, 205, C.NETWORK, 2.4, arrow=True)
    s.text(330, 236, "old notes", 12.5, C.INK2, anchor="end"); s.text(454, 236, "new notes", 12.5, C.INK2); s.text(808, 236, "finished notes", 12.5, C.INK2); s.path("M103,192 L103,306 L255,306", C.INK2, 1.5, "5 4", True); s.text(28, 336, "looks up who holds what", 12.5, C.INK2)
    s.source("Source: Mooncake papers, June 2024 (arXiv 2407.00079) and February 2025 (FAST).")
    s.save("svg/moon-design.svg")


def simulated():
    fig, ax = K.figure("The famous 525% is one of four results, and the best one", "More requests inside the time limits, by length of prompt. Simulated prompts, model with random weights", h=4.0, left=.05, bottom=.17, right=.97, top=.78); say = []
    for i, (n, (m, v, f)) in enumerate(T.SIMULATED.items()):
        g = 100 * (m / v - 1); ax.bar(i, g, width=.58, color=C.COMPUTE); ax.text(i, g + 12, f"+{g:.0f}%", ha="center", fontweight="bold"); say.append(f"{n},000 tokens: +{g:.0f}%")
    ax.set_xticks(range(4), [f"{n},000 tokens" for n in T.SIMULATED]); ax.set_ylim(0, 620); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    ax.text(.42, 430, "Highest speed that was tested and passed: 1.25 against 0.2 requests a second.\nThe old engine failed at the next step, 0.5. So the true gain may be as low as 150%.", fontsize=10.3, color=C.INK2, va="top")
    K.save(fig, "charts/moon-simulated.svg", "Source: Mooncake paper, version of June 2024, figure 10, grade C; four servers of eight A800. scripts/calc/mooncake_trace.py.", "Gain by length of prompt", "; ".join(say))


def limits():
    fig, ax = K.figure("The famous 498% belongs to the strictest limit", "Share of chat requests that kept the pace, by the time allowed for each token. One replay at one speed", h=4.2, left=.05, bottom=.15, right=.97, top=.74); say = []
    for i, (n, (m, v)) in enumerate(T.IN_TIME.items()):
        ax.bar(i - .19, v, width=.34, color=C.WAIT); ax.bar(i + .19, m, width=.34, color=C.GOOD); ax.text(i - .19, v + 2, f"{v:.0f}%", ha="center"); ax.text(i + .19, m + 2, f"{m:.0f}%", ha="center", fontweight="bold"); say.append(f"{n} ms: {v}% and {m}%")
    ax.set_xticks(range(4), [f"{n} ms" for n in T.IN_TIME]); ax.set_ylim(0, 114); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.WAIT, "vLLM 0.5.1"), (C.GOOD, "Mooncake"))], loc="upper left", bbox_to_anchor=(.02, .85), ncols=2, fontsize=10)
    K.save(fig, "charts/moon-limits.svg", "Source: Mooncake, FAST 2025, figure 1, grade C: 16 servers on each side, real arrival times, model with random weights.", "Share of requests inside the limit", "; ".join(say))


def pool():
    a, b = R["chat"]["reuse"], R["tools"]["reuse"]; k = str(T.ONE_SERVER); fig, ax = K.figure("A shared store pays for chats, much less for tools", "Share of the input found in the store. Our recount of the published traces", h=3.9, left=.05, bottom=.16, right=.97, top=.73)
    for i, (n, q) in enumerate((("Chats", a), ("Tools and agents", b))):
        for d, v, c in ((-.19, q[k], C.WAIT), (.19, q["50000000"], C.MEMORY)):
            ax.bar(i + d, 100 * v, width=.34, color=c); ax.text(i + d, 100 * v + 1.3, f"{100 * v:.0f}%", ha="center", fontweight="bold")
    ax.set_xticks((0, 1), ("Chats", "Tools and agents")); ax.set_ylim(0, 68); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.set_xlim(-.6, 1.6)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.WAIT, "memory of one server, 3 million tokens"), (C.MEMORY, "store across servers, 50 million tokens"))], loc="upper left", bbox_to_anchor=(.02, .825), ncols=2, fontsize=10)
    K.save(fig, "charts/moon-pool.svg", "Source: traces published by Moonshot, one hour of 2024; scripts/calc/mooncake_trace.py, December 2026.", "Share of input reused", f"chats {100 * a[k]:.0f}% and {100 * a['50000000']:.0f}%; tools {100 * b[k]:.0f}% and {100 * b['50000000']:.0f}%")


def traffic():
    t = R["chat"]["traffic"]; x = list(range(len(t))); y = [100 * v for v in t.values()]
    fig, ax = K.figure("Faster servers made the cache worse", "Share of the input found in the same store as each server handles more requests. Our model with the chat trace", h=4.0, left=.08, bottom=.19, right=.95, top=.80)
    ax.plot(x, y, "-o", color=C.MEMORY, lw=2.6, ms=8)
    for a, b in zip(x, y):
        ax.text(a, b + 2.4, f"{b:.0f}%", ha="center", fontweight="bold")
    ax.set_xticks(x, [f"{k}× traffic" for k in t]); ax.set_ylim(0, 48); ax.set_yticks((0, 20, 40), ("0", "20%", "40%")); ax.text(4.1, 30, "In live service Moonshot saw\nthe share fall from 50% at best\nto below 20% at busy hours", ha="right", fontsize=10.5, color=C.INK2)
    K.save(fig, "charts/moon-traffic.svg", "Source: scripts/calc/mooncake_trace.py, December 2026, a model. Live figures: Mooncake, ACM journal version, October 2025, section 5.2.", "Reuse against traffic", "; ".join(f"{k} times the traffic: {v:.0f}%" for k, v in zip(t, y)))


def reread():
    CC.hbars("charts/moon-reread.svg", "Fetching old notes beats reading again, above all for long texts", "Seconds until a prompt has been read. 95% of it was seen before", [("8,000 tokens, read again", T.READ_AGAIN[8][0], C.WAIT), ("8,000 tokens, from the store", T.READ_AGAIN[8][1], C.GOOD), ("128,000 tokens, read again", T.READ_AGAIN[128][0], C.WAIT), ("128,000 tokens, from the store", T.READ_AGAIN[128][1], C.GOOD)],
             "Source: Mooncake, FAST 2025, figure 14, grade C: one server of eight A800, 70B shape.", fmt="{:.2f} s", left=.30)


if __name__ == "__main__":
    design(); simulated(); limits(); pool(); traffic(); reread()
