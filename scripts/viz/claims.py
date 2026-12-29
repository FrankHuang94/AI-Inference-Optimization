"""Pictures for page 0.3, how to read a performance claim."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K


def anatomy():
    s = SVG(960, 380, "What each speed measure covers in one answer", "One request from send to last word: waiting in line, reading the prompt, then writing words one by one. Time to first token covers the wait and the reading. Time per output token is the gap between words. Total time covers everything.")
    s.heading("Three clocks run on every answer; four other measures come from them", "Time runs from left to right. Lengths are illustrative.")
    y = 150
    s.rect(60, y, 110, 46, C.WAIT, r=4); s.text(115, y + 28, "wait in line", 13, "#ffffff", True, "middle")
    s.rect(173, y, 170, 46, C.COMPUTE, r=4); s.text(258, y + 28, "read the prompt", 13, "#ffffff", True, "middle")
    xs = [346 + i * 46 for i in range(12)]
    for x in xs:
        s.rect(x, y, 43, 46, C.MEMORY, r=4)
    s.text(621, y + 62, "write the answer, one token at each step", 12.5, C.INK2, anchor="middle")
    def span(x0, x1, yy, label, note, up=True, color=C.INK2):
        s.path(f"M{x0},{yy - 5} L{x0},{yy + 5} M{x0},{yy} L{x1},{yy} M{x1},{yy - 5} L{x1},{yy + 5}", color, 1.8)
        s.text((x0 + x1) / 2, yy - 10 if up else yy + 20, label, 14, bold=True, anchor="middle")
        if note:
            s.text((x0 + x1) / 2, yy + 37 if not up else yy - 28, note, 12.5, C.INK2, anchor="middle")
    span(60, 343, 128, "Time to first token", "")
    span(576, 619, 128, "Time per output token", "")
    span(60, 896, 230, "Total time", "", up=False)
    s.box(60, 276, 196, 62, "Speed for each user", "1 ÷ time per output token", C.MEMORY, size=13.5, fill="#ffffff"); s.box(273, 276, 196, 62, "Throughput", "all users' tokens each second", C.COMPUTE, size=13.5, fill="#ffffff")
    s.box(486, 276, 196, 62, "Cost per token", "chip rent ÷ throughput", C.MONEY, size=13.5, fill="#ffffff"); s.box(699, 276, 197, 62, "Goodput", "throughput that met its target", C.GOOD, size=13.5, fill="#ffffff")
    s.source("Schematic. Definitions compared in the table on the page. This repo, December 2026.")
    s.save("svg/claim-anatomy.svg")


def one_pair():
    sp = [("200", "w-bm-11", "w-bm-11c"), ("330", "w-bm-12", "w-bm-12c"), ("387", "w-bm-13", "w-bm-13c"), ("500", "w-bm-13b", "w-bm-13d")]
    v = [(s, K.bench(a, "gain_x"), K.bench(b, "gain_x")) for s, a, b in sp]
    fig, ax = K.figure("One pair of racks, one day: 3 times or 81, depending on speed and software", "How many times more tokens a chip in the new rack handled, at four speeds for the user", h=5.0, left=.2, bottom=.17, right=.95, top=.76)
    for i, (s, a, b) in enumerate(v[::-1]):
        ax.barh(i + .19, a, height=.34, color=C.TINT[C.COMPUTE], edgecolor=C.COMPUTE, lw=1); ax.barh(i - .19, b, height=.34, color=C.COMPUTE)
        ax.text(a + 1, i + .19, f"{a:g}×" + ("  the headline" if s == "387" else ""), va="center", fontsize=10.5, fontweight="bold"); ax.text(b + 1, i - .19, f"{b:g}×", va="center", fontsize=10.5, fontweight="bold")
    ax.set_yticks(range(4), [f"{s} tokens/s" for s, *_ in v[::-1]]); ax.set_xlim(0, 96); ax.xaxis.set_major_formatter(lambda x, _: f"{x:.0f}×" if x else "0"); ax.grid(axis="y", visible=False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, facecolor=f, edgecolor=C.COMPUTE, label=l) for f, l in ((C.TINT[C.COMPUTE], "Old rack with the software used in the headline"), (C.COMPUTE, "Old rack with its best public software"))], loc="upper left", bbox_to_anchor=(.02, .85), ncols=2, fontsize=10)
    K.save(fig, "charts/claim-one-pair.svg", "Source: this repo's calculation from the public InferenceX interface: Vera Rubin run of 13 November 2026 (preview hardware), GB300 runs of 20 October. DeepSeek V4.1 Flash, agent traffic, cached input counted, 90th-percentile speeds. Rows w-bm-11 to 13d.",
           "Ratio of two racks at four speeds, against two software setups", "; ".join(f"at {s} tokens a second: {a:g} times against the headline's setup, {b:g} against the best" for s, a, b in v))


def dumbbell():
    # headline, fuller picture, note. Every pair is sourced in the table on the page.
    items = [("Rack against older chips (2024)", 30, 18, "same number format, simulated"), ("Continuous batching (2023)", 23, 5.5, "against the best older engine"), ("Rack against one server, video (2026)", 9, 1.17, "divided by the number of chips"),
             ("New rack, image questions (2026)", 3.7, 1.8, "with no speed limit"), ("Rack against H100 (2026)", 98, 9.7, "per dollar, at 40 tokens a second")]
    fig, ax = K.figure("The headline and the fuller picture are often several times apart", "Claimed gain (red) and what a second look shows (blue). Each mark is ten times the last.", h=5.0, left=.32, bottom=.15, right=.95)
    for i, (n, a, b, w) in enumerate(items[::-1]):
        ax.plot([b, a], [i, i], color=C.GRID, lw=5, zorder=1); ax.plot([a], [i], "o", ms=12, color=C.BAD, mec="white", mew=1.5, zorder=3); ax.plot([b], [i], "o", ms=12, color=C.COMPUTE, mec="white", mew=1.5, zorder=3)
        ax.text(a * 1.12, i, f"{a:g}×", va="center", fontweight="bold"); ax.text(b, i + .3, f"{b:g}×", ha="center", va="center", fontweight="bold"); ax.text(b, i - .32, w, ha="left" if b < 4 else "center", va="center", fontsize=9.8, color=C.INK2)
    ax.set_xscale("log"); ax.set_xlim(.9, 170); ax.set_ylim(-.6, 4.6); ax.minorticks_off(); ax.set_xticks([1, 10, 100], ["1×", "10×", "100×"]); ax.set_yticks(range(5), [q[0] for q in items[::-1]]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/claim-dumbbell.svg", "Source: NVIDIA (March 2024, September 2026), SemiAnalysis (April 2024, February 2026), Anyscale (June 2023), MLPerf Inference 6.1 (September 2026). Conditions are in the table on the page.",
           "Headline gain and fuller picture for five claims", "; ".join(f"{n}: claimed {a} times, {b} times {w}" for n, a, b, w in items))


def goodput():
    r = [q for q in K.rows("curves.csv") if q["curve_id"] == "f-cv-m25-b200" and float(q["gpus"]) == 2]
    r.sort(key=lambda q: int(q["concurrency"])); x = [q["concurrency"] for q in r]; tot = [float(q["total_tps_per_gpu"]) for q in r]; w = [float(q["ttft_median_s"]) for q in r]
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.3)); fig.subplots_adjust(top=.7, bottom=.24, left=.07, right=.97, wspace=.16)
    fig.text(.03, 1 - .32 / 4.3, "Throughput keeps rising after the service has become unusable", fontsize=14.5, fontweight="bold", va="center")
    fig.text(.03, 1 - .62 / 4.3, "Two B200 chips running MiniMax-M2.5, by number of requests at once", fontsize=10.5, color=C.INK2, va="center")
    for ax, v, t, c, f in [(axs[0], tot, "Tokens a second for each chip", C.COMPUTE, lambda z: f"{z / 1000:.1f}K"), (axs[1], w, "Typical wait for the first token, seconds", C.WAIT, lambda z: f"{z:.1f}" if z < 10 else f"{z:.0f}")]:
        for i, z in enumerate(v):
            ax.bar(i, z, width=.64, color=c if w[i] < 2 else C.BAD); ax.text(i, z + max(v) * .02, f(z), ha="center", fontweight="bold", fontsize=10)
        ax.set_title(t, loc="left", fontsize=11, fontweight="bold"); ax.set_xticks(range(len(x)), x); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.set_ylim(0, max(v) * 1.15)
    fig.text(.5, .125, "Requests at once. Red: typical wait above two seconds, so most answers miss the limit.", ha="center", fontsize=10.5, color=C.INK2)
    K.save(fig, "charts/claim-goodput.svg", "Source: InferenceX, 31 May 2026: vLLM 0.22.0, 8-bit, about 8,000 tokens in and 1,000 out, input included. Data in data/curves.csv. The two-second limit is ours, from MLPerf's rule for chat.",
           "Throughput and waiting time as load rises", "; ".join(f"{a} requests: {b:,.0f} tokens per second, wait {c:.1f} seconds" for a, b, c in zip(x, tot, w)))


def checklist():
    s = SVG(960, 352, "Eight questions to ask of any speed claim", "Which point on the curve, which tokens, same number format, who tuned the baseline, per user or per chip or per dollar, which prompts, measured or projected, and are the answers still right.")
    s.heading("Eight questions that settle most speed claims", "If a claim cannot answer the first four, give it little weight")
    q = [("1  Which point?", "Show the ratio at two other speeds"), ("2  Which tokens?", "Output only, or cached input too"), ("3  Same number format?", "4-bit against 8-bit is not one change"), ("4  Who tuned the baseline?", "Version, date and settings"),
         ("5  Per what?", "User, chip, watt or dollar"), ("6  Which prompts?", "Length, reuse, and arrival pattern"), ("7  Measured, and for sale?", "Or projected, or a preview"), ("8  Still right?", "Was answer quality checked?")]
    for i, (a, b) in enumerate(q):
        s.box(28 + (i % 4) * 228, 84 + (i // 4) * 112, 218, 96, a, b, C.INK, size=14.5, body_size=12.5, fill="#ffffff" if i > 3 else C.PANEL)
    s.source("This repo's checklist, December 2026, from the documented cases on this page.")
    s.save("svg/claim-checklist.svg")


if __name__ == "__main__":
    anatomy(); one_pair(); dumbbell(); goodput(); checklist()
