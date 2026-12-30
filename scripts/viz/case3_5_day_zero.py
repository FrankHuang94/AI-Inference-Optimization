"""Case 3.19.5: what an engine team changes when a new model arrives, and how long it takes to be right."""
import statistics as st

import palette as C
import chartkit as K
import engine_kit as EK
from svgkit import SVG

DAYS = EK.calc("zero_days.csv"); FIX = EK.calc("zero_correct.csv"); TYPES = EK.calc("zero_types.csv")
ENG = ["vLLM", "SGLang", "llama.cpp", "MLX-LM", "TensorRT-LLM"]


def day(model, engine, key, rows=DAYS):
    r = next((r for r in rows if r["model"].startswith(model) and r["engine"] == engine), None); return int(r[key]) if r and r[key] else None


def lanes():
    s = SVG(960, 300, "Kimi K3 from the image to the last repair", ""); W = lambda d: 150 + d * 13; txt = []; s.heading("Ready on the day, right after weeks", "Kimi K3 in two engines, days after the weights appeared on 27 July 2026")
    for d in range(0, 61, 10):
        s.line(W(d), 84, W(d), 238, C.GRID); s.text(W(d), 256, f"day {d}", 12, C.INK2, anchor="middle")
    for i, e in enumerate(("vLLM", "SGLang")):
        y = 118 + i * 74; a, b, c, d = day("Kimi K3 (", e, "days_to_main"), day("Kimi K3 (", e, "days_to_stable"), day("Kimi K3 (", e, "days_to_fix", FIX), day("Kimi K3 (", e, "days_to_stable_with_fix", FIX); txt.append(f"{e}: image day 0, main code day {a}, stable release day {b}, last repair found day {c}, in a stable release day {d}")
        s.text(28, y + 14, e, 15, bold=True)
        for x0, x1, col, lab in ((0, a, C.WAIT, ""), (a, b, C.TINT[C.COMPUTE], ""), (b, d, C.TINT[C.BAD], "repairs"), (d, 60, C.TINT[C.GOOD], "")):
            s.rect(W(x0), y, W(x1) - W(x0), 26, col, r=3); s.text((W(b) + W(c if c - b > 8 else d)) / 2, y + 17, lab, 11.5, C.INK2, anchor="middle")
        for x, t, up, an in ((0, "image", 0, "middle"), (a, f"main code, {a}", 1, "end" if a > 5 else "middle"), (b, f"stable, {b}", 0, "middle"), (c, f"last repair, {c}", 1, "start"), (d, f"in a release, {d}", 0, "middle")):
            s.circle(W(x), y + 13, 5, C.INK, "#fff", 1.5); s.text(W(x), y - 6 if up else y + 42, t, 11.5, C.INK, anchor=an)
    s.desc = ". ".join(txt); s.source("Source: Docker Hub, git tags and commits, our count; data/calc/zero_days.csv and zero_correct.csv. \"Last repair\": the last one that changes answers, found within 60 days."); s.save("svg/zero-lanes.svg")


def table():
    M = list(dict.fromkeys(r["model"] for r in DAYS)); s = SVG(960, 108 + len(M) * 34 + 60, "Days until the main code of an engine ran a new model", "; ".join(f"{m}: " + ", ".join(f"{e} {day(m, e, 'days_to_main') if day(m, e, 'days_to_main') is not None else 'not there'}" for e in ENG) for m in M))
    s.heading("Three days here, two hundred there", "Days from a model's release until the main code of each engine could run it"); X = lambda j: 290 + j * 130
    for j, e in enumerate(ENG):
        s.text(X(j) + 60, 90, e, 13.5, bold=True, anchor="middle")
    for i, m in enumerate(M):
        y = 100 + i * 34; s.text(28, y + 21, f"{m.replace(' (hybrid)', '').replace('-', ' ', 1) if m.startswith('DeepSeek') else m.replace(' (hybrid)', '')}", 13)
        for j, e in enumerate(ENG):
            d = day(m, e, "days_to_main"); c = C.SURFACE if d is None else C.TINT[C.GOOD] if d <= 3 else C.TINT[C.DRAFT] if d <= 20 else C.TINT[C.BAD]; s.rect(X(j), y, 122, 30, c, C.WAIT if d is None else "none", 1, 4, "4 3" if d is None else ""); s.text(X(j) + 61, y + 20, "not there" if d is None else f"{d}" if d >= 0 else f"{-d} before", 13, C.INK3 if d is None else C.INK, d is not None, "middle")
    y = 100 + len(M) * 34; s.text(28, y + 23, "Middle", 13, bold=True)
    for j, e in enumerate(ENG):
        v = [day(m, e, "days_to_main") for m in M]; v = [x for x in v if x is not None]; s.text(X(j) + 61, y + 23, f"{st.median(v):g}" + ("" if len(v) == len(M) else f" ({len(v)} models)"), 13.5, bold=True, anchor="middle")
    s.source("Source: git histories, our count, 30 December 2026; data/calc/zero_days.csv. Green: up to 3 days. Red: more than 20."); s.save("svg/zero-table.svg")


G = [("kernels", ("kernels and attention",), C.COMPUTE), ("the model itself", ("model definition and weights",), C.MEMORY), ("tests", ("tests and CI",), C.WAIT), ("prompt and answer format", ("chat format, parsers, API",), C.NETWORK), ("rest", ("settings and other", "docs and recipes", "memory, scheduler, runner"), C.INK)]


def lines():
    M = [("gpt-oss-120b", "gpt-oss\nAug 25"), ("DeepSeek-V3.2-Exp", "V3.2\nSep 25"), ("Qwen3.5", "Qwen3.5\nFeb 26"), ("DeepSeek-V4", "V4\nApr"), ("MiniMax M3", "MiniMax\nM3, Jun"), ("Kimi K3", "Kimi K3\nJul"), ("DeepSeek-V4.1-Flash", "V4.1\nSep"), ("Muse Spark Open", "Muse\nSpark, Oct"), ("Kimi K3.1 Pro", "Kimi\nK3.1, Nov"), ("Ergo", "Ergo\nDec")]; fig, ax = K.figure("How much work a model makes depends on what is new in it", "New lines in vLLM for the first support of ten models, August 2025 to December 2026", h=4.6, left=.04, bottom=.15, top=.74, right=.98); say = []
    for i, (m, n) in enumerate(M):
        b = 0
        for g, keys, c in G:
            v = sum(int(r["lines_added"]) for r in TYPES if r["model"] == m and r["engine"] == "vLLM" and r["type_of_file"] in keys); ax.bar(i, v, bottom=b, width=.7, color=c, edgecolor="white", linewidth=1, label=g if i == 0 else None); b += v
        ax.text(i, b + 700, f"{b:,}", ha="center", fontweight="bold", fontsize=11.5); say.append(f"{m}: {b:,}")
    ax.set_xticks(range(len(M)), [n for _, n in M], fontsize=9.5); ax.set_yticks([]); ax.set_ylim(0, 45500); ax.grid(False); ax.spines["left"].set_visible(False); ax.legend(loc="lower left", bbox_to_anchor=(-.01, 1.0), ncol=5, frameon=False, fontsize=10.5, handlelength=1.2, columnspacing=1.4)
    K.save(fig, "charts/zero-lines.svg", "Source: vLLM git history, our count; data/calc/zero_types.csv. V3.2, V4 and V4.1: DeepSeek. The set of changes that counts as first support is our choice; for Kimi K3.1 it is the first three parts of six.", "Lines for a new model", "; ".join(say))


def ladder():
    fig, ax = K.figure("First support is not yet correct support", "Days after a model's release, middle of the models", h=3.1, left=.13, bottom=.2, top=.7, right=.95); say = []
    for i, e in enumerate(("SGLang", "vLLM")):
        m = [r for r in FIX if r["engine"] == e and r["days_to_stable_with_fix"]]; f = lambda k, q: st.median(int(r[k]) for r in q if r[k]); ten = [r for r in DAYS if r["engine"] == e]; P = [(f("days_to_main", ten), "main code", C.COMPUTE), (f("days_to_stable", ten), "stable release", C.INK2), (f("days_to_stable_with_fix", m), "stable, with the last repair", C.BAD)]
        ax.plot([0, P[-1][0]], [i, i], color=C.WAIT, lw=3, zorder=1); ax.scatter([0], [i], s=60, color=C.WAIT, zorder=2)
        for x, n, c in P:
            ax.scatter([x], [i], s=110, color=c, zorder=3); ax.text(x, i + .2, f"{x:g}", ha="center", fontweight="bold", fontsize=12); ax.text(x, i - .34, n, ha="center", fontsize=9.5, color=C.INK2)
        say.append(f"{e}: " + ", ".join(f"{n} {x:g} days" for x, n, _ in P) + f" ({len(ten)} models; the last step {len(m)})")
    ax.set_yticks([0, 1], ["SGLang", "vLLM"]); ax.set_xlim(-3, 68); ax.set_ylim(-.55, 1.5); ax.set_xticks([0, 20, 40, 60], ["day 0", "20", "40", "60"]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/zero-ladder.svg", "Source: git histories, our reading; data/calc/zero_days.csv (ten models) and zero_correct.csv (six models), grade C for the last step.", "From release to a correct release", "; ".join(say))


def demo():
    s = SVG(960, 300, "One error in the maker's own code", "DeepSeek's demo code for V3.2-Exp held an error in the position code from 29 September to 17 November 2025. SGLang and TensorRT-LLM repaired their copies on 18 November and vLLM on 19 November."); s.heading("When the recipe is wrong, every kitchen is wrong", "An error in the position code of DeepSeek V3.2-Exp, 2025"); X = lambda d: 190 + d * 13.6
    for i, (n, a, b, c) in enumerate((("DeepSeek's demo code", 0, 49, C.NETWORK), ("SGLang", 7, 50, C.BAD), ("TensorRT-LLM", 25, 50, C.BAD), ("vLLM", 1, 51, C.BAD))):
        y = 84 + i * 40; s.text(28, y + 20, n, 13.5, bold=True); s.rect(X(a), y, X(b) - X(a), 28, C.TINT[c], c, 1.4, 4); s.text(X(a) + 12, y + 19, f"wrong for {b - a} days", 12.5)
    for d, t in ((0, "29 September"), (49, "17 November")):
        s.line(X(d), 78, X(d), 250, C.INK2, 1.2, dash="4 3"); s.text(X(d), 266, t, 12, C.INK2, anchor="middle")
    s.source("Source: DeepSeek's model card and git histories of the three engines, 2025. Bars of the engines start when their main code first ran the model."); s.save("svg/zero-demo.svg")


def steps():
    T = [("1", "Read the files", "settings, weights in their format", C.MEMORY), ("2", "Build the layers", "attention, experts, memory", C.MEMORY), ("3", "Write fast kernels", "one set for each chip maker", C.COMPUTE), ("4", "Teach the memory", "a new kind of note", C.MEMORY), ("5", "Prompt in, answer out", "a program of its own", C.NETWORK), ("6", "Test", "against the maker's own code", C.WAIT), ("7", "Pack containers", "one for each chip", C.GOOD), ("8", "Measure quality", "against the maker's service", C.GOOD)]
    s = SVG(960, 268, "Eight steps to support a model", "; ".join(f"{n}. {a}: {b}" for n, a, b, _ in T)); s.heading("What \"support\" means", "Eight steps for an engine team, most of them before the release day")
    for i, (n, a, b, c) in enumerate(T):
        x = 28 + (i % 4) * 230; y = 80 + (i // 4) * 80; s.rect(x, y, 214, 66, C.TINT[c], c, 1.6); s.text(x + 14, y + 27, f"{n}. {a}", 14, bold=True); s.text(x + 14, y + 49, b, 12.5, C.INK2, maxw=192)
    s.source("Source: vLLM's first support for Kimi K3, July 2026; the division is ours."); s.save("svg/zero-steps.svg")


if __name__ == "__main__":
    lanes(); table(); lines(); ladder(); demo(); steps()
