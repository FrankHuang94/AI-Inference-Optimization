"""Pictures for page 2.17, how techniques combine."""
import json
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import palette as C
import chartkit as K
from svgkit import SVG, width

sys.path.insert(0, str(K.ROOT / "scripts/calc"))
import time_slices as T

NAMES = ["Kernels, compilers", "Efficient attention", "Prefix caching", "Cache compression", "Cache offloading", "Quantization", "Speculation", "Split reading, writing", "Expert serving", "Parallelism, racks", "Routing, scheduling", "Model routing", "Pruning, distillation", "Pictures and video", "Structured output", "AI-written kernels"]
MARK = {"needs": ("N", C.GOOD, "one needs the other"), "helps": ("+", C.GOOD, "one repairs or feeds the other"), "adds": ("=", C.GOOD, "one still gains on top of the other"), "overlaps": ("~", C.DRAFT, "overlap: less than the product"), "depends": ("?", C.WAIT, "wins or loses, by load or case"),
        "cancels": ("0", C.BAD, "cancel: no better than one alone"), "fights": ("!", C.BAD, "one spoils the other"), "blocked": ("X", C.BAD, "an engine refuses the pair")}


def pairs():
    return K.rows("technique_pairs.csv")


def matrix():
    P = {tuple(sorted((int(r["technique_a"][2:]), int(r["technique_b"][2:])))): r["verdict"] for r in pairs()}
    n, x0, y0, q = 16, 214, 96, 44; H = y0 + n * q + 126
    count = {v: sum(1 for z in P.values() if z == v) for v in MARK}
    s = SVG(960, H, "Which pairs of techniques help each other", f"Triangle of 16 techniques. Of 120 pairs, {len(P)} have public evidence. " + "; ".join(f"{a}. {b}: {v}" for (a, b), v in sorted(P.items())))
    s.heading("Of 120 possible pairs, we found public evidence for " + str(len(P)), "Read across from one technique and down from another. Pale cells: nothing found, which does not mean that nothing happens")
    for i in range(1, n + 1):
        y = y0 + (i - 1) * q
        s.text(x0 - 10, y + q / 2 + 4.5, f"2.{i}  {NAMES[i - 1]}", 12.5, C.INK, anchor="end")
        for j in range(1, i):
            x = x0 + (j - 1) * q; v = P.get((j, i))
            if v:
                m, c, _ = MARK[v]; s.rect(x + 1.5, y + 1.5, q - 3, q - 3, C.TINT[c], c, 1.4, 5); s.text(x + q / 2, y + q / 2 + 6, m, 17, C.INK, bold=True, anchor="middle")
            else:
                s.rect(x + 1.5, y + 1.5, q - 3, q - 3, C.PANEL, "none", 0, 5)
        if i < n: s.text(x0 + (i - 1) * q + q / 2, y + q / 2 + 4.5, f"2.{i}", 12, C.INK2, anchor="middle")
    x, y = 470, y0 + 16
    for v, (m, c, t) in MARK.items():
        s.rect(x + 40, y, 24, 24, C.TINT[c], c, 1.4, 5); s.text(x + 52, y + 17, m, 13.5, C.INK, bold=True, anchor="middle"); s.text(x + 74, y + 17, f"{t} ({count[v]})", 12.5, C.INK2); y += 31
    s.source(f"data/technique_pairs.csv, 30 December 2026: measurements, engine code and documentation. Grades run from A to D.")
    s.save("svg/comb-matrix.svg")


def scatter():
    d = json.loads((K.ROOT / "labs/technique-stacking/results.json").read_text()); fig, ax = K.figure("Multiplying two gains is usually too kind", "Each mark: one model on one type of chip, both techniques on, at one speed for each user", h=5.4, left=.09, bottom=.14, top=.8, right=.96)
    a = [(p["product"], p["both"]) for g in d["grids"] for p in g["points"] if not g["name"].startswith("MiniMax")]; m = [(p["product"], p["both"]) for g in d["grids"] for p in g["points"] if g["name"].startswith("MiniMax")]; b = [(p["product"], p["both"]) for g in d["split"] for p in g["points"]]
    ax.plot([.7, 20], [.7, 20], color=C.INK2, lw=1.4, ls=(0, (6, 4))); ax.text(10.4, 12.6, "both gains\nin full", fontsize=10.5, ha="right", color=C.INK2)
    ax.scatter(*zip(*a), s=50, facecolors="white", edgecolors=C.COMPUTE, linewidths=1.6, zorder=3); ax.scatter(*zip(*m), s=70, color=C.COMPUTE, edgecolors="white", linewidths=1.2, zorder=4); ax.scatter(*zip(*b), s=62, color=C.NETWORK, marker="D", edgecolors="white", linewidths=1.2, zorder=3)
    ax.set_xscale("log"); ax.set_yscale("log"); t = [1, 2, 5, 10, 20]; ax.set_xticks(t, [f"{v}×" for v in t]); ax.set_yticks(t[:-1] + [15], [f"{v}×" for v in t[:-1]] + ["15×"]); ax.minorticks_off(); ax.set_xlim(.95, 21); ax.set_ylim(.95, 16); ax.set_xlabel("What multiplying the two separate gains would give"); ax.set_ylabel("Measured")
    fig.legend(handles=[K.plt.Line2D([], [], marker="o", ls="", color=C.COMPUTE, ms=8, label=f"4-bit and speculation, equal chips ({len(m)}, {sum(q < p for p, q in m)} below)"), K.plt.Line2D([], [], marker="o", ls="", mfc="white", mec=C.COMPUTE, mew=1.6, ms=7, label=f"same, fewer chips for 4-bit ({len(a)}, {sum(q < p for p, q in a)} below)"), K.plt.Line2D([], [], marker="D", ls="", color=C.NETWORK, ms=7, label=f"4-bit and split serving ({len(b)}, {sum(q > p for p, q in b)} above)")], loc="upper left", bbox_to_anchor=(.015, .885), ncols=3, fontsize=9, columnspacing=1, handletextpad=.3)
    K.save(fig, "charts/comb-scatter.svg", "Source: InferenceX, runs of May to July 2026 with random text, grade A; five setups with four models on NVIDIA and AMD chips. labs/technique-stacking.", "Measured gain of a pair against the product of the two gains", f"4-bit weights and speculation with equal chips: {len(m)} readings, {sum(q < p for p, q in m)} below the product; with fewer chips for 4 bits: {len(a)} readings, {sum(q < p for p, q in a)} below. 4-bit weights and split serving: {len(b)} readings, {sum(q > p for p, q in b)} above the product.")


def order():
    d = json.loads((K.ROOT / "labs/technique-stacking/results.json").read_text()); p = min([g for g in d["grids"] if g["name"].startswith("MiniMax") and g["size"] == "8k"][0]["points"], key=lambda q: abs(q["speed"] - 84))
    f, s, b = p["four_bit"], p["second"], p["both"]; fig, ax = K.figure("Whichever comes second looks smaller", f"Output of one chip against the plain setup. MiniMax-M3 on four MI355X, {p['speed']:.0f} tokens/s for each user", h=4.2, left=.25, bottom=.1, top=.74, right=.95)
    for k, (n, x, cx, cy) in enumerate((("Speculation first,\nthen 4-bit weights", s, C.DRAFT, C.COMPUTE), ("4-bit weights first,\nthen speculation", f, C.COMPUTE, C.DRAFT))):
        u, w = math.log(x), math.log(b)                 # lengths follow the factors: equal factors, equal lengths
        ax.barh(k, u, height=.5, color=cx, edgecolor="white", lw=1.5); ax.barh(k, w - u, left=u, height=.5, color=cy, edgecolor="white", lw=1.5)
        ax.text(u / 2, k, f"{x:.2f}×", ha="center", va="center", color=C.INK if cx == C.DRAFT else "white", fontweight="bold"); ax.text((u + w) / 2, k, f"{b / x:.2f}×", ha="center", va="center", color=C.INK if cy == C.DRAFT else "white", fontweight="bold"); ax.text(w + .02, k, f"{b:.2f}× in all", va="center", fontweight="bold")
    ax.set_yticks([0, 1], ["Speculation first,\nthen 4-bit weights", "4-bit weights first,\nthen speculation"]); ax.set_xlim(0, 1.42); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.COMPUTE, "4-bit weights"), (C.DRAFT, "speculation"))], loc="upper left", bbox_to_anchor=(.02, .845), ncols=2, fontsize=10)
    K.save(fig, "charts/comb-order.svg", "Source: InferenceX, 8,192 tokens in and 1,024 out, runs of May to July 2026, grade A. Lengths follow the logarithm of each factor. labs/technique-stacking.", "Gain of two techniques in either order", f"4-bit weights first {f:.2f} times, then speculation {b / f:.2f}; speculation first {s:.2f} times, then 4-bit weights {b / s:.2f}; together {b:.2f}")


def slices():
    fig, ax = K.figure("Find the large slice first", "Machine time for an average request, in percent", h=5.2, left=.25, bottom=.12, top=.76, right=.96); say = []
    for k, c in enumerate(T.CASES[::-1]):
        r, w = T.slices(*c[1:]); p = r / (r + w) * 100
        ax.barh(k, p, height=.58, color=C.COMPUTE); ax.barh(k, 100 - p, left=p, height=.58, color=C.MEMORY)
        ax.text(p / 2, k, f"{p:.0f}", ha="center", va="center", color="white", fontweight="bold")
        if 100 - p > 4: ax.text((p + 100) / 2, k, f"{100 - p:.0f}", ha="center", va="center", color="white", fontweight="bold")
        say.append(f"{c[0]}: reading {p:.0f}%, writing {100 - p:.0f}%")
    ax.set_yticks(range(len(T.CASES)), [c[0] for c in T.CASES[::-1]]); ax.set_xlim(0, 100); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.COMPUTE, "reading the prompt"), (C.MEMORY, "writing the answer"))], loc="upper left", bbox_to_anchor=(.02, .86), ncols=2, fontsize=10)
    K.save(fig, "charts/comb-slices.svg", "Source: scripts/calc/time_slices.py, December 2026, a model: average lengths from public traces, and speeds of DeepSeek's service in February 2025 at 20 to 22 tokens/s for each user.", "Share of machine time by workload", "; ".join(say[::-1]))


def agent():
    r0, w = T.slices(*T.CASES[3][1:]); r9, _ = T.slices(*T.CASES[4][1:]); r97, _ = T.slices(*T.CASES[5][1:]); rows = [("No cache", r0, w), ("90% found in the cache", r9, w), ("97% found", r97, w), ("97% found, writing twice as cheap", r97, w / 2)]
    fig, ax = K.figure("For an agent, first the cache. Then both halves count", f"Milliseconds of machine time for one step: {T.AGENT_IN:,.0f} tokens in, {T.AGENT_OUT:,.0f} out", h=4.2, left=.32, bottom=.12, top=.75, right=.94); m = 760
    for k, (n, r, q) in enumerate(rows[::-1]):
        cut = r + q > m; x = m * .93 if cut else r
        ax.barh(k, x, height=.56, color=C.COMPUTE); ax.barh(k, q, left=x, height=.56, color=C.MEMORY)
        if cut: ax.text(m * .5, k, "bar cut short", ha="center", va="center", color="white", fontsize=10)
        ax.text(x + q + 5, k, f"{r + q:,.0f}", va="center", fontweight="bold")
    ax.set_yticks(range(4), [n for n, _, _ in rows[::-1]]); ax.set_xlim(0, m * 1.1); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.COMPUTE, "reading"), (C.MEMORY, "writing"))], loc="upper left", bbox_to_anchor=(.02, .85), ncols=2, fontsize=10)
    K.save(fig, "charts/comb-agent.svg", "Source: scripts/calc/time_slices.py, December 2026, a model: average lengths in InferenceX's agent benchmark, speeds of DeepSeek's service in 2025.", "Machine time of one agent step in four cases", "; ".join(f"{n}: {r + q:,.0f} ms" for n, r, q in rows))


def path():
    steps = [("Measure", "lengths, reuse, speed target", "any"), ("A good engine", "its defaults do a lot", "2.1"), ("Prefix caching", "stable text first", "2.3"), ("Smaller numbers", "8 bits, then 4", "2.6"), ("Speculation", "watch the peak hour", "2.7"),
             ("Route by cache", "from the second server on", "2.11, 2.5"), ("Go wider", "only for size or speed", "2.9, 2.10"), ("Split", "for strict pace, large fleets", "2.8"), ("A smaller model", "cut, teach or route", "2.12, 2.13"), ("Own kernels", "one large, stable model", "2.16")]
    s = SVG(960, 372, "Ten steps from a plain setup to a fully tuned one", "; ".join(f"{i + 1}. {a}: {b} ({c})" for i, (a, b, c) in enumerate(steps)))
    s.heading("From a plain setup to a tuned one: stop when the target is met", "Green: almost always worth it. Yellow: test it on your load. Gray: only for some")
    for i, (a, b, c) in enumerate(steps):
        col = C.GOOD if i < 4 else C.DRAFT if i < 7 else C.WAIT; r, k = divmod(i, 5); x = 28 + k * 184; y = 92 + r * 122
        s.rect(x, y, 168, 92, C.TINT[col], col, 1.6); s.text(x + 14, y + 24, f"{i + 1}. {a}", 13.5, bold=True); s.text(x + 14, y + 46, b, 12, C.INK2, maxw=144); s.text(x + 154, y + 82, "" if c == "any" else c, 11.5, C.INK3, anchor="end")
        if k < 4: s.line(x + 169, y + 46, x + 182, y + 46, C.INK2, 1.5, arrow=True)
    s.source("this repo, from the evidence on cards 2.1 to 2.16, December 2026. Our judgment, not a measurement.")
    s.save("svg/comb-path.svg")


if __name__ == "__main__":
    matrix(); scatter(); order(); slices(); agent(); path()
