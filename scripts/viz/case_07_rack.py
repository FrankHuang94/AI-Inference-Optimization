"""Pictures for case 2.19.7, the steps behind the rack-scale results. Numbers come from scripts/calc/rack_ladder.py and data/."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "calc"), str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import card_charts as CC
import rack_ladder as T
from svgkit import SVG

IX = "InferenceX, January to March 2026"


def layout():
    s = SVG(960, 372, "What changes when a model moves from a server to a rack", "Left: a server with 8 chips, all doing both jobs. Right: a rack with 72 chips on one fast network, with a small group that reads and a large group that writes. Five things change at once: chip, split, spread experts, number format, and code.")
    s.heading("Moving to a rack changes five things at once", "A server with eight chips, and a rack with 72 chips on one fast network")
    s.rect(28, 92, 250, 190, C.PANEL, C.INK3, 1.4); s.text(44, 116, "Server", 14, bold=True); s.text(44, 134, "every chip reads and writes", 12, C.INK2)
    for i in range(8):
        s.rect(52 + (i % 4) * 52, 150 + (i // 4) * 56, 42, 42, C.TINT[C.COMPUTE], C.COMPUTE, 1.3, 5)
    s.rect(350, 92, 582, 190, C.PANEL, C.INK3, 1.4); s.text(366, 116, "Rack", 14, bold=True)
    s.text(366, 134, "a few chips read", 12, C.INK2); s.text(592, 134, "many chips write, and share the experts", 12, C.INK2)
    for i in range(24):
        s.rect(366 + (i % 6) * 34, 150 + (i // 6) * 28, 28, 22, C.TINT[C.COMPUTE], C.COMPUTE, 1.1, 4)
    for i in range(48):
        s.rect(592 + (i % 12) * 27, 150 + (i // 12) * 28, 22, 22, C.TINT[C.MEMORY], C.MEMORY, 1.1, 4)
    s.line(366, 270, 912, 270, C.NETWORK, 4); s.line(280, 187, 347, 187, arrow=True)
    for i, t in enumerate(("1. a faster chip", "2. reading split from writing", "3. experts spread over many chips", "4. smaller numbers", "5. new code")):
        s.text((28, 176, 400, 660, 822)[i], 316, t, 13, bold=True)
    s.text(28, 336, "A headline such as \"25 times\" contains all five. Only a ladder of single steps shows what each one gave.", 12.5, C.INK2)
    s.source("Source: schematic, this repo, after posts by SGLang and vLLM, 2025 and 2026. The groups differ from test to test.")
    s.save("svg/rack-layout.svg")


def path():
    names = ("H100, every layer cut\nover 16 chips", "H100, split, experts\nover 72 chips", "GB200 rack,\nsame users", "Twice the\nusers", "Three months\nof code", "4-bit experts,\n8-bit cache"); v = [q[1] for q in T.PATH]
    fig, ax = K.figure("SGLang's own ladder: the largest step came before the rack", "Written tokens a second for each writing chip, DeepSeek R1. In brackets: users for each chip. Inside: the step", h=4.8, left=.05, bottom=.19, right=.97, top=.80)
    for i, (n, x) in enumerate(zip(names, v)):
        u = T.PATH[i][2]; ax.bar(i, x, width=.66, color=C.WAIT if i < 2 else C.COMPUTE); ax.text(i, x + 280, f"{x:,}" + (f"\n({u:,})" if u else "\n(not told)"), ha="center", fontweight="bold", fontsize=10)
        if i:
            ax.text(i, 900, f"{x / v[i - 1]:.2f}×", ha="center", fontsize=11, fontweight="bold", color="white" if i > 1 else C.INK)
    ax.set_xticks(range(6), names, fontsize=9.3); ax.set_ylim(0, 15800); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/rack-path.svg", "Source: SGLang posts of 5 May, 16 June and 25 September 2025, grade D: engine version not stated. 2,000 tokens in, 100 out. Third bar read from a chart.", "Written tokens a second for each writing chip", "; ".join(f"{n.replace(chr(10), ' ')}: {x:,}" for n, x in zip(names, v)))


def ladder():
    v = T.READ[45]; names = ("H200 server", "B200 server", "GB200 rack,\nsplit, experts\nspread", "The same,\n4 bits", "GB300 rack,\n4 bits")
    fig, ax = K.figure("In an outside test, rack and spread experts together were the largest step", "All tokens a second for each chip at 45 tokens a second for each user. DeepSeek R1, SGLang, 1,024 in and out", h=4.6, left=.05, bottom=.2, right=.97, top=.80)
    for i, (n, x) in enumerate(zip(names, v)):
        ax.bar(i, x, width=.62, color=C.GOOD if i == 2 else C.COMPUTE if i else C.WAIT); ax.text(i, x + 150, f"{x:,}", ha="center", fontweight="bold")
        if i:
            ax.text(i - .5, 620, f"{x / v[i - 1]:.1f}×" if i > 1 else f"{x / v[i - 1]:.1f}×", ha="center", fontsize=10.5, bbox=dict(boxstyle="round,pad=.25", fc="white", ec=C.GRID), zorder=5)
    ax.set_xticks(range(5), names, fontsize=9.8); ax.set_ylim(0, 8000); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/rack-ladder.svg", f"Source: {IX}, grades A and B, no speculation. Rows e07-bm-ix-step in data/benchmarks.csv. Splitting alone gave 1.01 times.", "Tokens a second for each chip", "; ".join(f"{n.replace(chr(10), ' ')}: {x:,}" for n, x in zip(names, v)))


def speeds():
    fig, ax = K.figure("How much the rack gives depends on the speed that was promised", "Rack against the best server setup with the same generation of chip, 8 bits, no guessing", h=4.0, left=.07, bottom=.17, right=.97, top=.78); say = []
    for i, s in enumerate(T.SPEEDS):
        a, b = T.rack_step(s), T.rack_step(s, True); ax.bar(i, a, width=.6, color=C.GOOD if a > 1 else C.BAD); ax.text(i, max(a, b, 1) + .22, f"{a:.1f}×" if abs(a - b) < .5 else f"{a:.1f}× to {b:.1f}×", ha="center", fontweight="bold"); say.append(f"{s} tokens/s: {a:.2f}")
        if abs(a - b) > .5:
            ax.plot([i - .3, i + .3], [b, b], color=C.INK, lw=1.6)
    ax.axhline(1, color=C.INK2, lw=1.4); ax.set_xticks(range(5), [f"{s} tokens/s" for s in T.SPEEDS]); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.set_ylim(0, 9.2)
    K.save(fig, "charts/rack-speeds.svg", f"Source: {IX}, grade B; the site's own reading between its points. Black mark: a straight line between the same points.", "Gain of the rack by speed for each user", "; ".join(say))


def credit():
    CC.hbars("charts/rack-credit.svg", "And on the engine, and on what the server was already doing", "Gain of the rack at 45 tokens a second for each user", [(n, b / a, c) for (n, a, b), c in zip(T.CREDIT, (C.GOOD, C.GOOD, C.COMPUTE, C.COMPUTE))], f"Source: {IX}, grade B. Green: SGLang. Blue: TensorRT-LLM on both sides.", fmt="{:.1f}×", left=.42, h=3.6)


def curves():
    R = lambda c: sorted((float(r["speed_per_user_tps"]), float(r["total_tps_per_gpu"]), int(r["concurrency"])) for r in T.C if r["curve_id"] == c)
    fig, ax = K.figure("The same two tests say 1.3 times, or 3.2 times", "vLLM on a GB200 rack, DeepSeek V4 Pro. Version 0.20.0 of April against 0.25.1 of July 2026, same layouts", h=5.0, left=.1, bottom=.17, right=.96, top=.80)
    for c, col, n in (("e07-cv-v4-gb200-v020", C.WAIT, "0.20.0"), ("e07-cv-v4-gb200-v025", C.COMPUTE, "0.25.1")):
        q = [p for p in R(c) if p[0] < 50]; ax.plot([p[0] for p in q], [p[1] for p in q], "-o", color=col, lw=2.2, ms=7); ax.text(q[-1][0] + .5, q[-1][1] + 160, n, color=C.INK2, fontsize=11)
    ax.annotate("", (32.6, 4056), (24.3, 3148), arrowprops=dict(arrowstyle="->", color=C.INK, lw=1.8)); ax.text(24.2, 2450, "256 users:\n1.3× the output", ha="right", fontsize=10.5, fontweight="bold")
    ax.annotate("", (30, 5700), (30, 1870), arrowprops=dict(arrowstyle="->", color=C.GOOD, lw=2)); ax.text(33.4, 5300, "30 tokens/s each:\n3.2× the output", fontsize=10.5, fontweight="bold")
    ax.set_xlabel("tokens a second for each user"); ax.set_ylabel("tokens a second for each chip"); ax.set_xlim(13, 47); ax.set_ylim(0, 10300); ax.yaxis.set_major_formatter(lambda q, _: f"{q:,.0f}")
    K.save(fig, "charts/rack-curves.svg", "Source: InferenceX, 30 April and 30 July 2026, grade A. 8,192 tokens in, 1,024 out, 4 bits, no speculation. The one-user points lie outside the picture.", "Output against speed for two versions of vLLM", "At 256 users 3,148 against 4,056. At 30 tokens a second for each user about 1,837 against 5,820.")


if __name__ == "__main__":
    layout(); path(); ladder(); speeds(); credit(); curves()
