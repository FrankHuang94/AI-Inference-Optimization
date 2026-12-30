"""Page 3.16: six questions in order, what the tester reports and what users feel, a wrong ruler, testers that cannot keep up, small tests, an idle chip."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "calc"))
import wrong_ruler

import palette as C
import chartkit as K
import engine_kit as EK
from svgkit import SVG, wrap

LAB = json.loads((K.ROOT / "labs/load-test/results.json").read_text(encoding="utf-8"))
SIZES = json.loads((K.ROOT / "labs/load-test/sizes.json").read_text(encoding="utf-8"))
STEPS = [("Is the ruler right?", "Count words, requests and refusals on the server, too", "Several public mistakes sat here"), ("Is the load honest?", "Let requests come by chance, ready or not", "Half the servers may be missing"), ("What is the floor?", "Bytes to read divided by the speed of the memory", "Within 1.3 times of it: stop"),
         ("Where is the gap?", "Record a few steps. Is the chip waiting?", "If yes: look at the processor"), ("Which kernel is slow?", "Compare each large kernel with its own floor", "Only now is it about kernels"), ("Are the answers still good?", "Same questions before and after, in pairs", "Speed alone proves nothing")]


def order():
    s = SVG(960, 84 + 6 * 60 + 34, "Six questions in order", "; ".join(f"{a} {b}." for a, b, _ in STEPS)); s.heading("Look at the ruler first and at the kernels late", "Six questions, in this order")
    for i, (a, b, c) in enumerate(STEPS):
        y = 80 + i * 60
        if i:
            s.line(50, y - 11, 50, y + 3, C.WAIT, 2, arrow=True)
        s.circle(50, y + 24, 16, C.INK); s.text(50, y + 29, str(i + 1), 14, "#ffffff", True, "middle"); s.text(80, y + 29, a, 14, bold=True, maxw=220); s.rect(300, y, 392, 48, C.TINT[C.COMPUTE]); s.text(312, y + 29, b, 13, maxw=370); s.text(708, y + 29, c, 12.5, C.INK2, maxw=226)
    s.source("Source: our order, after Floor-First Triage (July 2026) and the cases on this page."); s.save("svg/measure-order.svg")


def felt():
    q = LAB["hidden"]; fig, ax = K.figure("The tester reports half a second. The user waits twelve", "First word for the slowest 1%, in seconds. The same run, two reports", h=4.1, left=.24, bottom=.12, top=.78, right=.93)
    keys = ["0.6", "0.8", "0.9"]
    for i, k in enumerate(keys[::-1]):
        a, b = q[k]["reported_slowest_1pct"], q[k]["slowest_1pct"]; ax.barh(i + .19, a, height=.34, color=C.INK3); ax.barh(i - .19, b, height=.34, color=C.BAD)
        ax.text(a + .15, i + .19, f"{a:.1f} s reported", va="center", fontsize=10.5); ax.text(b + .15, i - .19, f"{b:.1f} s felt", va="center", fontsize=11, fontweight="bold")
    ax.set_yticks(range(3), [f"{float(k):.0%} of what the\nserver can do" for k in keys[::-1]]); ax.set_xlim(0, 15); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/measure-felt.svg", "Source: labs/load-test, December 2026: the tiny engine's planner with 8 seats, 3,000 requests that come by chance, and a tester that keeps at most 8 under way.", "Reported and felt waits", "; ".join(f"at {float(k):.0%} load reported {q[k]['reported_slowest_1pct']} s, felt {q[k]['slowest_1pct']} s" for k in keys))


def ruler():
    r = wrong_ruler.recount(); a, b, true = r["published"], r["after_repair"], r["counted_right"]
    fig, ax = K.figure("The chip was never slow. The tester counted wrong", "Tokens a second for each chip, DeepSeek R1 on a B300 server, as published by InferenceX", h=3.6, left=.31, bottom=.13, top=.76, right=.88)
    for i, (n, v, c, t) in enumerate((("13 May 2026, published", a, C.BAD, "prompts five times too long"), ("The same run, counted right", true, C.INK3, "our recalculation"), ("17 May 2026, after the repair", b, C.GOOD, ""))[::-1]):
        ax.barh(i, v, height=.56, color=c); ax.text(v + 70, i, f"{v:,.0f}" + (f"  {t}" if t and v < 3000 else ""), va="center", fontweight="bold", fontsize=11.5)
        if t and v > 3000:
            ax.text(v / 2, i, t, va="center", ha="center", color="white", fontsize=10.5)
    ax.set_yticks(range(3), ["17 May 2026, after the repair", "The same run, counted right", "13 May 2026, as published"]); ax.set_xlim(0, 6100); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/measure-ruler.svg", "Source: InferenceX results 407835 and 409494 and their public server logs, May 2026; rows p316-bm-ix-ruler-… in data/benchmarks.csv. The engine went from SGLang 0.5.11 to 0.5.12 as well.", "A wrong ruler", f"Published {a:.0f}; recalculated with true lengths {true:.0f}; after the repair {b:.0f}")


def testers():
    q = [r for r in EK.calc("loadgen_limits.csv") if r["asked_rps"] == "1000"]; fig, ax = K.figure("The tester can be slower than the server", "Requests a second that three testers really sent when asked for 1,000. The server was a dummy that answers at once", h=3.1, left=.22, bottom=.13, top=.7, right=.92)
    for i, r in enumerate(q[::-1]):
        v = float(r["reached_rps"]); ax.barh(i, 1000, height=.5, color=C.PANEL); ax.barh(i, v, height=.5, color=C.COMPUTE if v > 900 else C.BAD); ax.text(v + 12, i, f"{v:,.0f}", va="center", fontweight="bold", fontsize=11)
    ax.set_yticks(range(len(q)), [r["tool"] for r in q[::-1]]); ax.set_xlim(0, 1090); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/measure-testers.svg", "Source: Google engineers, 22 May 2026, 144 processor cores, grade C; the authors work on Inference Perf. Versions of the testers not stated. Data: data/calc/loadgen_limits.csv.", "What the testers sent", "; ".join(f"{r['tool']}: {r['reached_rps']}" for r in q))


def small():
    fig, ax = K.figure("With 100 requests the slowest 1% is a lottery", "The same server at 80% load, tested again and again. Range of nine runs in ten, in seconds", h=3.3, left=.2, bottom=.17, top=.74, right=.95)
    for i, (n, (a, b, c)) in enumerate(list(SIZES.items())[::-1]):
        ax.plot([a, c], [i, i], color=C.TINT[C.COMPUTE], lw=15, solid_capstyle="round", zorder=1); ax.plot(b, i, "o", ms=12, color=C.COMPUTE, zorder=3); ax.text(a - .25, i, f"{a:.1f}", ha="right", va="center"); ax.text(c + .25, i, f"{c:.1f}", va="center"); ax.text(b, i + .28, f"{b:.1f}", ha="center", fontweight="bold")
    ax.set_yticks(range(3), [f"{int(n):,} requests" for n in list(SIZES)[::-1]]); ax.set_xlim(0, 9.4); ax.set_ylim(-.6, 2.7); ax.set_xticks([0, 2, 4, 6, 8], ["0", "2 s", "4 s", "6 s", "8 s"]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/measure-small.svg", "Source: labs/load-test, December 2026: 200 repeats with 100 and 300 requests, 60 with 1,000. Dot: the middle run.", "Spread by size of the test", "; ".join(f"{n} requests: {a} to {c} s, middle {b}" for n, (a, b, c) in SIZES.items()))


def idle():
    s = SVG(960, 320, "Fifty-five percent idle, three percent gained", "Before: in 25 seconds the four chips wait 13.8 seconds because the planner creates objects before it sends the order. After: the order goes out first and the objects are made in the background. Reading speed rises by 3.3%."); s.heading("55% idle, and the repair brought 3.3%", "Alibaba's reading servers for GLM-5.2. Order of events drawn after the paper, lengths not to scale")
    for y, t, plan, chip in ((92, "Before", [("make objects", 150, C.BAD), ("send", 60, C.INK2)], [(None, 210), ("chip reads", 170)]), (196, "After", [("send", 60, C.INK2), ("make objects, in the background", 210, C.WAIT)], [(None, 60), ("chip reads", 170)])):
        s.text(28, y + 40, t, 14.5, bold=True)
        for j, (lab, yy) in enumerate((("planner", y), ("chip", y + 38))):
            s.text(110, yy + 20, lab, 12.5, C.INK2); x = 190; k = 0
            while x < 920:
                for n, w in ([(a, b) for a, b, _ in plan] if j == 0 else chip):
                    c = next((q for a, _, q in plan if a == n), C.COMPUTE); w = min(w, 932 - x)
                    if n and w > 4:
                        s.rect(x, yy, w - 2, 28, c, r=4)
                        if w > 40 and k < 2 and not (n.startswith("make objects,") and w < 200):
                            s.text(x + w / 2 - 1, yy + 19, n, 11, C.INK if c == C.WAIT else "#ffffff", anchor="middle")
                    elif w > 60:
                        s.rect(x, yy, w - 2, 28, C.SURFACE, C.WAIT, 1.2, 4, "4 3"); s.text(x + w / 2, yy + 19, "waits", 11, C.INK2, anchor="middle")
                    x += w
                k += 1
                if t == "After":
                    x += 0
    s.source("Source: Herschel, by Alibaba and others, September 2026 (arXiv 2609.40247), sections 3 and 9.1, grade C. The kind of chip is withheld."); s.save("svg/measure-idle.svg")


if __name__ == "__main__":
    order(); felt(); ruler(); testers(); small(); idle()
