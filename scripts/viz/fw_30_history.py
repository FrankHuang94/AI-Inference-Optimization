"""Pictures for page 3.0, the history of inference software. Data: milestones, benchmarks, data/calc/engine_*.csv."""
import sys
from datetime import date
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "calc"), str(Path(__file__).resolve().parent)]
import matplotlib.dates as md
import palette as C
import chartkit as K
from engine_kit import calc
from story_kit import near_misses
from svgkit import SVG
from timeline import column_timeline

MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def day(s):
    p = [int(v) for v in s.split("-")] + [1, 1]
    return date(*p[:3])


def month(s):
    d = day(s); return f"{MON[d.month - 1]} {d.year % 100}"


def eras():
    near_misses("svg/era-table.svg", "The unit of work shrank for three eras and then grew again. The machine only grew", "The unit that a scheduler decides about", "Table of five eras with the unit of work, who led and what ended the era.",
                [("2016 to 2019", "A whole picture", "Google, NVIDIA, Microsoft, Berkeley", "Models that answer in many steps and do not fit on one chip"), ("2019 to June 2023", "One request, later one token", "NVIDIA and Microsoft for speed, Hugging Face for use", "vLLM"),
                 ("June 2023 to March 2025", "One token, in blocks of memory", "vLLM in use, two rivals in speed", "DeepSeek's design and split serving"), ("2025", "One token between machines", "vLLM and SGLang below, Dynamo and llm-d above", "Overlaps with the next"), ("2026", "One session of an agent", "The same two, now with companies behind them", "Open")],
                "Source: data/milestones.csv. The borders of the eras are our reading.", heads=("When", "Unit of work", "Who led", "What ended it"), cols=(120, 214, 300, 270), last=False)


def timeline():
    P, G, X, M = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/era-timeline.svg", "From a server for pictures to a system for agents", "Blue: new software. Green: opened or handed on. Red: ended. Orange: money.", "Timeline of inference software from 2016 to 2026.",
                    [("h-tfserving16", "TensorFlow Serving, by Google", P), ("h-trtis18", "NVIDIA's Triton, for any model", P), ("h-fastertransformer19", "FasterTransformer, NVIDIA's fast kernels", P), ("h-tgi22", "Hugging Face starts its own server, TGI", P), ("vllm-m05", "vLLM", P), ("f30-ms-tgilicense23", "Hugging Face restricts the license of TGI", X), ("h-trtllm23", "TensorRT-LLM", P), ("f30-ms-sglneedsvllm24", "SGLang, with vLLM inside", P),
                     ("f30-ms-vllmcredits25", "vLLM's second engine credits five rivals", G), ("h-dsinfra25", "DeepSeek shows its split system", G), ("h-dynamo25", "NVIDIA Dynamo", P), ("f33-ms-open25", "TensorRT-LLM is opened", G), ("h-llmd25", "llm-d", P), ("f30-ms-bloom22", "Hugging Face explains why it built its own", P), ("h-radixark26", "RadixArk raises $100 million", M), ("f33-ms-removed26", "NVIDIA deletes its compiler path", X), ("f30-ms-deepinfercredit26", "DeepSeek opens its engine", G), ("f32-ms-v1", "SGLang 1.0", P)],
                    "Source: data/milestones.csv: git history, package index, project and company posts, 2016 to 2026.")


ARROWS = [("2023-07-01", "vLLM", "TGI", "code"), ("2024-01-16", "vLLM", "SGLang", "code"), ("2024-02-26", "TensorRT-LLM", "vLLM", "code"), ("2024-04-14", "vLLM", "DeepSeek", "code"), ("2025-01-27", "SGLang", "vLLM", "credit"), ("2025-03-18", "vLLM", "Dynamo", "credit"), ("2025-05-05", "DeepSeek", "SGLang", "credit"),
          ("2025-05-28", "DeepSeek", "llm-d", "credit"), ("2025-07-14", "SGLang", "vLLM", "code"), ("2025-01-30", "SGLang", "TensorRT-LLM", "credit"), ("2026-05-16", "SGLang", "vLLM", "credit"), ("2026-08-15", "SGLang", "TensorRT-LLM", "code"), ("2026-10-20", "vLLM", "DeepSeek", "credit"), ("2025-06-26", "DeepSeek", "vLLM", "code"), ("2023-09-09", "vLLM", "TensorRT-LLM", "credit")]


def tree():
    rows = [("TGI", "2022-10-08", "2025-12-11"), ("vLLM", "2023-02-09", ""), ("SGLang", "2023-10-09", ""), ("TensorRT-LLM", "2023-09-09", ""), ("DeepSeek", "2024-04-14", ""), ("Dynamo", "2025-01-07", ""), ("llm-d", "2025-04-29", "")]; W = date(2022, 10, 1), date(2027, 1, 1); x0, x1 = 176, 920
    s = SVG(960, 512, "Who borrowed from whom, and when", "Seven projects as horizontal lines from their start. Fifteen numbered arrows lead from the source to the borrower. vLLM is the source of six, SGLang of five, DeepSeek of three.")
    s.heading("Most borrowed from vLLM first, and later from SGLang", "Each line is a project, from its first public sign. Each arrow runs from the source to the borrower. Numbers: table below")
    X = lambda d: x0 + (x1 - x0) * (day(d) - W[0]).days / (W[1] - W[0]).days
    for y in range(2023, 2027):
        x = X(f"{y}-01-01"); s.line(x, 84, x, 432, C.GRID, 1.2); s.text(x + 4, 96, str(y), 12, C.INK2)
    Y = {n: 122 + i * 49 for i, (n, _, _) in enumerate(rows)}
    for n, a, b in rows:
        col = C.INK if not b else C.WAIT; s.text(28, Y[n] + 5, n if n != "DeepSeek" else "DeepSeek's engine", 14, bold=True); s.line(X(a), Y[n], X(b) if b else x1, Y[n], col, 5); s.circle(X(a), Y[n], 6, col)
        if b:
            s.text(X(b) + 8, Y[n] + 5, "only repairs", 12, C.INK2)
    for i, (d, a, b, k) in enumerate(ARROWS, 1):
        x = X(d) + {9: 20, 8: 8, 14: 22, 10: -11, 5: 11, 15: 4}.get(i, 0); up = -1 if Y[b] < Y[a] else 1; c = C.COMPUTE if k == "code" else C.NETWORK
        s.line(x, Y[a] + 6 * up, x, Y[b] - 8 * up, c, 2.4, arrow=True); s.circle(x, Y[a], 9.5, c); s.text(x, Y[a] + 4, str(i), 11.5, "#ffffff", True, "middle")
    s.legend([(C.COMPUTE, "code or an installed package"), (C.NETWORK, "design, with written credit")], 28, 462)
    s.source("Source: file headers, package lists, READMEs and posts; data/calc/engine_family.csv holds 32 proven links with sources, December 2026."); s.save("svg/era-tree.svg")


STAR = {("automatic prefix reuse", "TensorRT-LLM"), ("split of reading and writing", "TensorRT-LLM")}


def ideas():
    std = calc("engine_ideas_standard.csv"); sup = {(q["idea"], q["engine"]): q for q in calc("engine_ideas.csv")}; E = ("vLLM", "SGLang", "TensorRT-LLM")
    NAME = {"continuous batching": "Join the batch at any step", "paged cache": "Memory in pages", "automatic prefix reuse": "Reuse of known openings", "chunked reading": "Long prompts in pieces", "quantized weights": "Shrunk weights", "guided output": "Fixed formats", "speculative decoding": "Guessing ahead", "overlap of CPU and GPU work": "Plan while the chip works", "split of reading and writing": "Read apart from writing", "cache offload to ordinary memory": "Notes in ordinary memory", "wide expert groups": "Experts spread over chips", "reporting the cache to routers": "Tell the router what is stored"}
    std.sort(key=lambda q: (q["standard_date"] or "9", q["offered_by_all_date"])); H = 120 + 30 * len(std) + 62
    s = SVG(960, H, "When did each idea become standard?", "Grid of twelve ideas and three engines. Five ideas are on by default in all three. Seven are still switches.")
    s.heading("What needs no decision became standard, with two exceptions", "First stable release with the idea. Green: on by default today. Gray: must be switched on"); X = (28, 292, 432, 572, 748)
    for x, t in zip(X, ("Idea", *E, "On in all three since")):
        s.text(x, 98, t, 13.5, bold=True)
    for i, q in enumerate(std):
        y = 110 + i * 30; s.text(28, y + 18, NAME[q["idea"]], 13.2)
        for x, e in zip(X[1:], E):
            r = sup[(q["idea"], e)]; on = bool(r["default_date"]) and e not in q["off_in"].split("; "); s.rect(x, y, 132, 25, C.TINT[C.GOOD] if on else C.TINT[C.WAIT], C.GOOD if on else C.WAIT, 1, 5); s.text(x + 66, y + 17, month(r["first_support_date"]) + ("*" if (q["idea"], e) in STAR else ""), 12.5, anchor="middle", bold=r["first_support_date"] == q["first_of_three_date"])
        d = q["standard_date"]; s.text(X[4], y + 18, month(d) if d else "not yet", 13.5, C.INK if d else C.INK2, bool(d))
    s.source("Source: tagged code of the three engines and package dates; data/calc/engine_ideas.csv. Bold: first of these three, not always first in the world. * Only a name in the public part of a closed program. Notes in ordinary memory: since version 1.3 TensorRT-LLM switches them on by itself for 30 of 81 kinds of models."); s.save("svg/era-ideas.svg")


def people():
    r = calc("engine_authors.csv"); fig, ax = K.figure("vLLM passed TGI in its first month and llama.cpp a year later", "People with at least one change in a month, by project", h=4.8, left=.07, bottom=.12, right=.8, top=.84); say = []
    for n, c in (("vLLM", C.COMPUTE), ("SGLang", C.INK), ("llama.cpp", C.WAIT), ("TensorRT-LLM", C.INK3), ("TGI", C.INK2)):
        v = [(day(q["month"]), int(q["authors"])) for q in r if q["project"] == n and "2022-10" <= q["month"] <= "2026-11"]; ax.plot([a for a, _ in v], [b for _, b in v], color=c, lw=2.3); d, m = v[-1]; ax.annotate(f"{n}, {m if n != 'TGI' else 0}", (d, m), xytext=(8, -4 if n != "TGI" else -2), textcoords="offset points", fontsize=10.5, fontweight="bold", color=C.INK, annotation_clip=False); say.append(f"{n}: {m} in {d:%B %Y}")
    ax.set_xlim(date(2022, 10, 1), date(2026, 11, 1)); ax.set_ylim(0, 720); ax.xaxis.set_major_locator(md.YearLocator()); ax.xaxis.set_major_formatter(md.DateFormatter("%Y")); ax.grid(axis="x", visible=False)
    K.save(fig, "charts/era-people.svg", "Source: git history of each project, default branch, October 2022 to November 2026, our count; data/calc/engine_authors.csv. TGI had its last change in March 2026.", "Active authors by month", "; ".join(say))


def march():
    s = SVG(960, 316, "Four weeks in March 2025", "1 March: DeepSeek shows its split system. 18 March: vLLM 0.8 turns on its second engine, and NVIDIA launches Dynamo. 22 March: NVIDIA declares TensorRT-LLM fully open; the code had come on 11 March. 27 March: SGLang no longer needs vLLM.")
    s.heading("Four weeks in March 2025", "Five events that turned engines into systems"); x0, w = 60, 27.4
    s.line(x0, 176, x0 + 30.5 * w, 176, C.INK2, 2)
    for d in range(1, 32):
        x = x0 + (d - 1) * w; s.line(x, 171, x, 181, C.INK3, 1)
        if d in (1, 8, 15, 22, 29):
            s.text(x, 198, f"{d} March" if d == 1 else str(d), 12, C.INK2, anchor="middle")
    for d, bx, y, h, b, c in ((1, 28, 84, "DeepSeek", "shows how it splits reading from writing over hundreds of chips", C.GOOD), (18, 330, 84, "vLLM 0.8", "second engine, reuse and pieces on by default", C.COMPUTE), (18, 400, 218, "NVIDIA Dynamo", "a layer above the engines", C.COMPUTE), (22, 580, 84, "TensorRT-LLM", "declared fully open; the code came on 11 March", C.GOOD), (27, 690, 218, "SGLang", "no longer needs vLLM on NVIDIA chips", C.COMPUTE)):
        x = x0 + (d - 1) * w; s.box(bx, y - 2, 230, 62, h, b, c, size=13.5, body_size=12); s.circle(x, 176, 6, c); s.line(x, 168 if y < 176 else 184, min(max(x, bx + 14), bx + 216), y + 60 if y < 176 else y - 3, c, 1.6)
    s.source("Source: data/milestones.csv: DeepSeek's repository, package index, NVIDIA's launch post, READMEs of TensorRT-LLM and SGLang."); s.save("svg/era-march.svg")


def versions():
    v = [("0.2", "020"), ("0.3", "030"), ("0.4", "040"), ("0.5.3", "053"), ("0.6", "060"), ("0.7", "070"), ("0.8", "080"), ("0.9", "090"), ("0.10", "0100"), ("0.11", "0110")]; y = [K.bench(f"f30-bm-vllmver-{b}") for _, b in v]
    fig, ax = K.figure("One old chip, ten versions of vLLM: twice the work in 18 months, then flat", "Requests a second for the same small model on the same A100", h=4, left=.05, bottom=.17, right=.97, top=.8)
    for i, a in enumerate(y):
        ax.bar(i, a, width=.62, color=C.COMPUTE if i else C.WAIT); ax.text(i, a + .25, f"{a:g}", ha="center", fontweight="bold", fontsize=10.5)
    ax.set_xticks(range(10), [f"{a}" for a, _ in v]); ax.set_ylim(0, 16); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.set_xlabel("vLLM version, October 2023 to October 2025", labelpad=2)
    K.save(fig, "charts/era-versions.svg", "Source: Ahuja and Garg, February 2026, grade C: StableLM 7B, one A100 with 40 GB, recorded chats, about 1,000 requests, number format not stated.", "Ten versions of vLLM on one chip", "; ".join(f"{a}: {b}" for (a, _), b in zip(v, y)))


def layers():
    q = {x["benchmark_id"]: float(x["gain_x"].split()[0]) for x in K.rows("benchmarks.csv") if x["benchmark_id"].startswith("f30-bm-trt-r1-")}
    L = [("adp", "Attention copied to every chip", "layout"), ("ep", "Experts spread over chips", "layout"), ("graph", "Recorded launches", "engine"), ("mla", "Attention kernel", "kernel"), ("topk", "Kernel that picks the experts", "kernel"), ("fp8kv", "Notes in 8 bits", "format"), ("stream", "Side-by-side steps", "engine"), ("fp4ag", "Exchange in 4 bits", "format"), ("mixio", "No conversion of numbers", "kernel"), ("overlap", "Plan while the chip works", "engine"), ("cutlass", "New templates for kernels", "kernel")]; col = dict(layout=C.NETWORK, engine=C.COMPUTE, kernel=C.INK, format=C.WAIT)
    fig, ax = K.figure("The layout of the work brought most, then the engine and single kernels", "Gain that NVIDIA states for each change. The baselines differ. DeepSeek R1 on eight B200", h=5.2, left=.3, bottom=.12, right=.95, top=.8)
    for i, (k, n, l) in enumerate(L[::-1]):
        g = (q["f30-bm-trt-r1-" + k] - 1) * 100; ax.barh(i, min(g, 60), color=col[l], height=.62); ax.text(min(g, 60) + 1, i, f"+{g:.1f}%".replace(".0%", "%") + ("  (bar cut)" if g > 60 else ""), va="center", fontsize=10.5, fontweight="bold")
    ax.set_yticks(range(len(L)), [n for _, n, _ in L[::-1]]); ax.set_xticks([]); ax.grid(False); ax.set_xlim(0, 100); ax.spines["bottom"].set_visible(False); ax.legend([__import__("matplotlib.patches", fromlist=["Patch"]).Patch(color=c) for c in col.values()], ["layout over chips", "engine", "kernels", "number formats"], loc="lower right", frameon=False, fontsize=10.5)
    K.save(fig, "charts/era-layers.svg", "Source: NVIDIA, 30 May 2025, company test, grade D. The post does not say whether its 400% and 142% mean times or added gain; we read them as 4 and 1.42 times. All work of those months together brought 2.3 times, so the gains must not be multiplied.", "Eleven changes, each against its own baseline", "; ".join(f"{n}: {q['f30-bm-trt-r1-' + k]} times" for k, n, _ in L))


def lifelines():
    r = [q for q in calc("engine_lifelines.csv") if q["project"] not in ("Mooncake", "DeepInfer")]; r.sort(key=lambda q: day(q["start"])); end = date(2026, 12, 30)
    fig, ax = K.figure("Nineteen projects and parts, and nine have ended or faded", "From the first release or commit to the end of work", h=6.4, left=.27, bottom=.09, right=.97, top=.87); say = []; gone = 0
    for i, q in enumerate(r[::-1]):
        a, b = day(q["start"]), day(q["end"]) if q["end"] else end; dead = bool(q["end"]); gone += dead; ax.barh(i, (b - a).days, left=md.date2num(a), height=.5, color=C.WAIT if dead else C.COMPUTE)
        if dead:
            ax.text(md.date2num(b) + 30, i, f"{MON[b.month - 1]} {b.year}", va="center", fontsize=9.5, color=C.INK2)
        say.append(f"{q['project']}: {q['start'][:7]} to {q['end'][:7] or 'today'}")
    assert (len(r), gone) == (19, 9), (len(r), gone)
    ax.set_yticks(range(len(r)), [q["project"] for q in r[::-1]], fontsize=10); ax.xaxis_date(); ax.set_xlim(date(2016, 1, 1), date(2028, 6, 1)); ax.xaxis.set_major_locator(md.YearLocator(2)); ax.xaxis.set_major_formatter(md.DateFormatter("%Y")); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/era-lifelines.svg", "Source: git history, package index and notices of each project; data/calc/engine_lifelines.csv. Gray: ended, only repaired, or no change any more.", "Lifelines of inference projects", "; ".join(say))


def downloads():
    r = [q for q in calc("engine_downloads.csv") if q["package"] == "sglang" and q["month"] >= "2026-01" and q["month"] < "2026-12"]
    fig, ax = K.figure("Half a billion downloads that were not users", "Downloads of SGLang in 2026, in millions a month", h=3.9, left=.06, bottom=.15, right=.97, top=.8)
    for i, q in enumerate(r):
        a, p = int(q["downloads_all"]) / 1e6, int(q["downloads_pip"]) / 1e6; ax.bar(i, a, width=.62, color=C.TINT[C.BAD], edgecolor=C.BAD, lw=1); ax.bar(i, p, width=.62, color=C.GOOD); ax.text(i, a + 9, f"{a:.0f}" if a >= 10 else f"{a:.1f}", ha="center", fontweight="bold", fontsize=10.5)
    ax.set_xticks(range(len(r)), [month(q["month"]).split()[0] for q in r]); ax.set_yticks([]); ax.set_ylim(0, 580); ax.grid(False); ax.spines["left"].set_visible(False); p = max(int(q["downloads_pip"]) for q in r) / 1e6; ax.text(-.4, 400, f"Red: all downloads.\nGreen: with Python's own tool\npip, never above {p:.1f} million,\ntoo thin to see here", fontsize=10.5, color=C.INK2)
    K.save(fig, "charts/era-downloads.svg", "Source: public copy of the log of Python's package index, 30 December 2026; data/calc/engine_downloads.csv. In June 99.8% came through one tool that fetched 36 versions about 12.4 million times each.", "Downloads of SGLang by month", "; ".join(f"{q['month']}: {q['downloads_all']} in all, {q['downloads_pip']} with pip" for q in r))


if __name__ == "__main__":
    eras(); timeline(); tree(); ideas(); people(); march(); versions(); layers(); lifelines(); downloads()
