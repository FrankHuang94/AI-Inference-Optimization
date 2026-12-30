"""Pictures for deep dive 3.5, llm-d. Data: milestones, benchmarks, data/calc/llmd_vs_dynamo.csv. Code read at llm-d v1.1.0 and llm-d-router v1.1.0."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "calc"), str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import llmd_router as sim
from engine_kit import bands, borrowed, calc, shares
from svgkit import SVG
from timeline import column_timeline

V = "llm-d v1.1.0 (commit 733f17d) and llm-d-router v1.1.0 (commit 16d145f), December 2026"


def timeline():
    P, G, X = C.COMPUTE, C.GOOD, C.BAD
    column_timeline("svg/llmd-timeline.svg", "Three of its own parts are already gone", "Blue: code. Green: adoption. Red: dropped, or a security problem.", "Timeline of llm-d from August 2024 to December 2026.",
                    [("f35-ms-gaie24", "Kubernetes starts a plug for language models", P), ("f35-ms-first-commit25", "First commit of llm-d", P), ("h-llmd25", "Launch, with five founding companies", G), ("f35-ms-operator-dead25", "Its own controller is dropped", X), ("f35-ms-v02", "First recipes, called well-lit paths", P),
                     ("f35-ms-cncf26", "Joins a neutral foundation, at the lowest level", G), ("f35-ms-gaie-move26", "Kubernetes hands over the code that picks servers", G), ("f35-ms-v07", "The full gateway is no longer required", P), ("f35-ms-v08", "Its own vLLM packages are dropped", X), ("f35-ms-v09", "One rule replaces the weights", P),
                     ("f35-ms-wva-dead26", "Its own autoscaler is dropped", X), ("c211-ms-llmd1", "Version 1.0", P), ("f35-ms-v11", "Version 1.1, read here", P), ("f35-ms-cve26", "First public security hole", X), ("f35-ms-limit26", "The limit falls from 18 to 5 seconds, next version", P)], "Source: data/milestones.csv: git history, release notes and project posts, 2024 to 2026.")


def family():
    borrowed("svg/llmd-family.svg", "Assembled from parts, and built into other people's products", "Left: what it stands on. Right: who ships or uses it", "Projects that flow into llm-d and products that contain it.",
             [("Kubernetes", "the plug, and 846 commits of the picker"), ("vLLM", "the first engine underneath"), ("Envoy", "the proxy that carries the traffic"), ("DistServe and DeepSeek", "the reasons to split reading from writing"), ("NVIDIA NIXL", "moves the notes")],
             "llm-d", "a standard plug for choosing the server",
             [("KServe", "ships llm-d's router inside"), ("Google's GKE gateway", '"powered by llm-d"'), ("Red Hat AI", "sold with support"), ("Amazon SageMaker", "in HyperPod"), ("NVIDIA Dynamo", "its planner reads llm-d's batch queue")],
             f"Source: launch post of May 2025; {V}; documentation of the users.")


def architecture():
    bands("svg/llmd-architecture.svg", "The proxy asks one question, and the picker answers with an address", "One model behind llm-d. All of it runs on Kubernetes, unless you list the servers in a file", "Bands: proxy; endpoint picker with tokens, map, rule and queue; servers with engines; and the general tools around.",
          [("Proxy", "Envoy or a cloud's gateway", C.NETWORK, [("Holds the connection", "and sends the request to the address that it is told")], "the request, for a decision", "one header with the address"),
           ("Endpoint picker", "one program, written in Go", C.INK, [("Count and cut", "four bytes a token, blocks of 64"), ("Map", "which server got which text"), ("Rule", "filter, score, pick"), ("Waiting line", "by priority and customer. Off by default")], "reads figures 20 times a second", "the answers pass by here"),
           ("Servers", "vLLM, SGLang or TensorRT-LLM", C.COMPUTE, [("Copies of the model", "each a group of chips"), ("Readers and writers", "if split, with a helper that fetches notes")], "", ""),
           ("Around it", "general tools, not llm-d's own", C.WAIT, [("KEDA", "adds and removes copies"), ("LeaderWorkerSet", "starts all machines of one large model together"), ("Prometheus", "collects figures")])],
          f"Source: {V}: docs/architecture.", left=172, gap=40)


def rule():
    s = SVG(960, 372, "Stay with the holder until it is 18 seconds behind", "First sort the servers into those that hold at least 80 percent of the text and the rest. Then compare the shortest wait in each group. If the holders are over 18 seconds slower, all servers may bid.")
    s.heading("Stay with the server that knows the text, until it is 18 seconds behind", "The recommended rule in three questions")
    s.box(28, 92, 262, 84, "1. Who holds 80% of the text?", "counted in blocks of 64 tokens from the start", C.MEMORY, size=14, body_size=12.5); s.box(348, 92, 262, 84, "2. How long is the wait?", "unread tokens there, divided by 15,928 a second", C.WAIT, size=14, body_size=12.5); s.box(668, 92, 264, 84, "3. Over 18 seconds longer than at the others?", "compare the best of both groups", C.INK, size=14, body_size=12.5)
    s.line(292, 134, 345, 134, arrow=True); s.line(612, 134, 665, 134, arrow=True)
    s.line(740, 178, 610, 236, C.GOOD, 2.2, arrow=True); s.line(850, 178, 850, 236, C.BAD, 2.2, arrow=True); s.text(646, 200, "no", 13.5, C.INK, True); s.text(862, 212, "yes", 13.5, C.INK, True)
    s.box(348, 240, 290, 64, "Stay with the holders", "of these, the one with the least to read", C.GOOD, size=14, body_size=12.5); s.box(668, 240, 264, 64, "Forget the notes", "of all servers, the one with the least to read", C.BAD, size=14, body_size=12.5)
    s.text(28, 262, "The number 15,928 was measured for one model", 12.5, C.INK2); s.text(28, 280, "on two H100 chips. For any other pair it is wrong.", 12.5, C.INK2)
    s.source(f"Source: {V}: prefixcacheaffinity/plugin.go lines 143 to 149 and 290 to 333."); s.save("svg/llmd-rule.svg")


def picker():
    R = sim.simulate(); keep = [0, 1, 2, 3, 4, 9, 14, 15, 16, 17, 19, 20]; H = 424
    s = SVG(960, H, "Twelve moments of llm-d's routing rule", "Three servers. Sixteen helpers of one project arrive at once. Twelve queue at server A, which holds their text, until its wait passes 18 seconds. Then B reads the text and holds it, too.")
    s.heading("Sixteen helpers arrive at once, and two servers stand idle", "Bars: seconds of unread text on each server after the choice. The recommended rule of v1.1"); x0, w = 210, 31
    for i, n in enumerate("ABC"):
        s.rect(28, 92 + i * 74, 904, 64, C.PANEL, r=8); s.text(42, 129 + i * 74, f"Server {n}", 15, bold=True)
    s.line(x0 + 18 * w, 84, x0 + 18 * w, 312, C.BAD, 1.8, "5 4"); s.text(x0 + 18 * w + 6, 326, "18 s", 12.5, C.INK2)
    s.legend([(C.WAIT, "waiting to be read"), (C.GOOD, "this request")], 28, 332)

    def draw(k):
        r = R[keep[k]]; s.rect(818, 20, 114, 28, C.INK, r=14); s.text(875, 39, f"Moment {k + 1} of {len(keep)}", 12, "#ffffff", True, "middle")
        for i, n in enumerate("ABC"):
            y = 105 + i * 74; new = r["read"] / sim.RATE if n == r["pick"] else 0; old = r["queue"][n] - new
            if old > .05:
                s.rect(x0, y, old * w, 38, C.WAIT, r=4)
            if new:
                s.rect(x0 + max(0, old) * w, y, max(6, new * w), 38, C.GOOD, r=4)
            s.text(118, 129 + i * 74, f"holds {100 * r['share'][n]:.0f}%", 13, C.INK2)
        note = {"nobody": "No server knows it", "stay": f"Stays with {r['pick']}, which holds {100 * r['share'][r['pick']]:.0f}%", "too busy": "A is over 18 s behind, so its notes no longer count"}[r["why"]]
        s.rect(28, H - 70, 904, 34, C.PANEL, r=8); s.text(42, H - 48, f"Second {r['time']}, {r['who']}. {note}. Goes to {r['pick']}, reads {r['read']:,} tokens, first word after {r['first']:.1f} s.", 13.5, C.INK, maxw=880)
    s.frames(draw, len(keep), 3); s.source("Source: simulation in scripts/calc/llmd_router.py with the rule of llm-d-router v1.1.0. Projects, lengths and times are invented."); s.save("anim/llmd-picker.svg")


def floors():
    s = SVG(960, 372, "Four floors of a serving system", "Top: a catalog of models. Second: choosing the server, where llm-d and Dynamo compete. Third: grouping machines. Bottom: the engine.")
    s.heading("Four floors, and most names compete on only one of them", "Who does what when a company serves models on Kubernetes")
    F = [("Catalog of models", "one entry for each model of a company", C.INK, ["KServe"]), ("Which server?", "the floor of this page", C.NETWORK, ["llm-d", "NVIDIA Dynamo", "AIBrix", "Production Stack", "Ray Serve"]), ("Which machines belong together?", "start, place and restart as one", C.MEMORY, ["LeaderWorkerSet", "Grove"]), ("The arithmetic", "engines", C.COMPUTE, ["vLLM", "SGLang", "TensorRT-LLM"])]
    for i, (h, b, c, n) in enumerate(F):
        y = 84 + i * 64; s.rect(28, y, 904, 56, C.TINT[c], c, 1.4); s.text(42, y + 24, h, 14, bold=True); s.text(42, y + 42, b, 12, C.INK2); x = 300; w = 120 if len(n) > 3 else 150
        for t in n:
            own = t == "llm-d"; s.rect(x, y + 10, w, 36, c if own else C.SURFACE, c, 1.3, 6); s.text(x + w / 2, y + 33, t, 12.5, "#ffffff" if own else C.INK, own, "middle"); x += w + 6
    s.source("Source: documentation of the projects, December 2026. Dynamo also reaches one floor up and one down. The floors are our simplification."); s.save("svg/llmd-floors.svg")


def tie():
    r = [q for q in calc("llmd_vs_dynamo.csv") if q["model"] == "DeepSeek-V4-Pro" and q["date"] in ("2026-07-30", "2026-08-10")]; k = lambda q: (int(q["requests_at_once"]), q["reader_chips"], q["writer_chips"])
    a = {k(q): float(q["tokens_per_chip"]) for q in r if q["system"].startswith("llmd")}; b = {k(q): float(q["tokens_per_chip"]) for q in r if q["system"].startswith("dynamo")}; both = sorted(set(a) & set(b))
    fig, ax = K.figure("Where nothing can be routed, the two leading systems tie", "llm-d divided by Dynamo, work per chip, at equal load and equal split of the chips", h=3.9, left=.06, bottom=.23, right=.97, top=.79)
    for i, q in enumerate(both):
        v = a[q] / b[q]; ax.bar(i, v, width=.6, color=C.COMPUTE); ax.text(i, .5, f"{v:.2f}×", ha="center", fontweight="bold", color="white")
    ax.axhline(1, color=C.INK2, lw=1.3); ax.set_ylim(0, 1.25); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.set_xticks(range(len(both)), [f"{n:,} at once\n{x} read, {y} write" for n, x, y in both], fontsize=9.2)
    K.save(fig, "charts/llmd-tie.svg", "Source: InferenceX: DeepSeek V4 Pro on GB200, random prompts of 8,192 tokens, Dynamo with vLLM 0.25 (30 July 2026), llm-d with vLLM 0.26 (10 August). data/calc/llmd_vs_dynamo.csv.", "llm-d against Dynamo", "; ".join(f"{q[0]} at once, {q[1]}+{q[2]} chips: {a[q] / b[q]:.2f}" for q in both))


def claims():
    rows = [(q["claim"], float(q["headline_x"]), float(q["fair_x"]), q["headline_compares"], q["fair_compares"]) for q in calc("llmd_claims.csv")]
    fig, ax = K.figure("Three headline numbers shrink when the comparison is fair", "Gray: the project's headline. Blue: the same test, read at equal terms", h=4.2, left=.29, bottom=.16, right=.96, top=.8)
    for i, (n, h, f, a, b) in enumerate(rows[::-1]):
        ax.barh(i + .19, h, height=.34, color=C.WAIT); ax.barh(i - .19, f, height=.34, color=C.COMPUTE); ax.text(h + .04, i + .19, f"{h:.2g}×  {a}", va="center", fontsize=10); ax.text(max(f, 1) + .04, i - .19, f"{f:.2f}×  {b}", va="center", fontsize=10, fontweight="bold")
    ax.axvline(1, color=C.INK2, lw=1.2); ax.set_yticks(range(3), [r[0] for r in rows[::-1]]); ax.set_xticks([]); ax.grid(False); ax.set_xlim(0, 4.4); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/llmd-claims.svg", "Source: llm-d posts and Amazon's post of 2025 and 2026, grade D; recalculated from their own tables (data/calc/llmd_claims.csv). Amazon: if one copy ran, which the post does not say.", "Headlines and fair readings", "; ".join(f"{n}: {h:.2g} against {f:.2f}" for n, h, f, _, _ in rows))


def people():
    shares("charts/llmd-people.svg", "Red Hat announced it. IBM, its owner, writes most of what we can identify", "Share of 7,835 commits in twelve months, by employer", [("IBM", 31.1, ""), ("Google", 15.9, ""), ("Red Hat", 11.0, ""), ("DaoCloud", 3.5, ""), ("NVIDIA", .1, "a founding member"), ("Not known", 35.1, "")],
           "Source: git history of ten llm-d repositories to 30 December 2026, our count; public list of employers of the foundation CNCF. CoreWeave, also a founding member: none found.", left=.14)


if __name__ == "__main__":
    timeline(); family(); architecture(); rule(); picker(); floors(); tie(); claims(); people()
