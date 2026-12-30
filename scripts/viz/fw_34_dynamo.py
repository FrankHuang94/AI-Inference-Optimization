"""Pictures for deep dive 3.4, NVIDIA Dynamo. Data: milestones, data/calc/dynamo_*.csv. Code read at v1.8.0."""
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "calc"), str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import dynamo_router as sim
from engine_kit import bands, borrowed, calc, shares
from svgkit import SVG
from timeline import column_timeline

V = "Dynamo v1.8.0, commit 96860cc (17 December 2026)"


def timeline():
    P, G, X = C.COMPUTE, C.GOOD, C.BAD
    column_timeline("svg/dyn-timeline.svg", "Two years from a new layer for Triton to a layer above every engine", "Blue: code. Green: adoption. Red: dropped or a security problem.", "Timeline of NVIDIA Dynamo from January 2025 to December 2026.",
                    [("f34-ms-tritondist25", 'First README: "Triton Distributed"', P), ("f34-ms-rust25", "A new foundation in Rust", P), ("h-dynamo25", "Launch at NVIDIA's conference", P), ("f34-ms-planner25", "The planner adds and removes servers", P), ("f34-ms-formula25", "Today's routing formula", P), ("f34-ms-sdkout25", "Its own way of writing services is dropped", X),
                     ("f34-ms-v1-26", "Version 1.0", P), ("f34-ms-sidecar26", "Runs beside an unchanged engine", P), ("f34-ms-sec26", "First security bulletin, 15 holes", X), ("f34-ms-ray26", "Ray builds its router on Dynamo's code", G), ("f34-ms-tritonback26", "Triton becomes one of its engines", P),
                     ("f34-ms-aws26", "Amazon offers it as a managed add-on", G), ("c25-ms-kvbm-removed26", "Its own cache manager is deleted", X), ("f34-ms-180", "Version 1.8, read here", P)], "Source: data/milestones.csv: git history, tags, NVIDIA posts and bulletins, 2025 and 2026.")


def family():
    borrowed("svg/dyn-family.svg", "It thanked its sources by name, and rivals now use its parts", "Left: sources named in its README, code and history. Right: who builds on it", "Ideas flowing into Dynamo and projects that use its parts.",
             [("Triton", "NVIDIA's older server for any model"), ("DistServe", "paper on reading apart from writing"), ("Mooncake", "Moonshot's shared notes"), ("BentoML", "its way to write services, until July 2025"), ("SGLang's router", "a rule with two levels")],
             "Dynamo", "price every server in the same unit",
             [("NIXL in vLLM and SGLang", "its library for moving notes"), ("NIXL in llm-d, a rival", "NVIDIA is a member there, too"), ("Ray Serve", "Dynamo's index and scoring, August 2026"), ("Amazon SageMaker", "managed, November 2026"), ("LMCache", "NIXL between machines")],
             f"Source: architecture page of version 0.1.0; {V}; documentation of the users, 2025 and 2026.")


def architecture():
    bands("svg/dyn-architecture.svg", "Dynamo is everything around the engine, and nothing inside it", "One model on several servers, with reading split from writing", "Bands: frontend with router; readers and writers with engines; transfer of notes; planner and Kubernetes.",
          [("Frontend", "Rust", C.INK, [("Web server", "text to tokens happens here"), ("Router", "picks the server"), ("Index", "which server holds which opening"), ("Restart", "after a crash. Off by default")], "tokens, over TCP", "tokens and reports"),
           ("Workers", "Python or Rust beside the engine", C.COMPUTE, [("Readers", "vLLM, SGLang or TensorRT-LLM"), ("NIXL", "moves the notes over the network"), ("Writers", "the same engines")], "load and queue lengths", "more or fewer servers"),
           ("Control", "Python and Go", C.NETWORK, [("Planner", "how many readers and writers?"), ("Operator and Grove", "start all parts of a server together, on Kubernetes"), ("AISimulate", "suggests a layout before you rent chips")])],
          f"Source: {V}: architecture pages and source code. Batching, memory and kernels stay with the engine.", left=176, gap=42)


def price():
    f = sim.simulate()[6]; s = SVG(960, 372, "What a server costs", "Prices of three servers for one new chat. A holds the opening but is busy. B reads a long document. C is idle and has nothing. C is cheapest.")
    s.heading("The price of a server: what must be read there, plus what its answers hold", "Chat 5 of the animation: six blocks, of which A already holds four. One unit is one block")
    for i, t in enumerate(f["table"]):
        y = 98 + i * 66; w = 14.5; win = t["server"] == f["pick"]
        s.text(28, y + 25, f"Server {t['server']}", 15, bold=True); s.rect(120, y, t["read"] * w, 38, C.COMPUTE, r=5); s.rect(120 + t["read"] * w + 3, y, t["use"] * w, 38, C.MEMORY, r=5)
        s.text(120 + t["read"] * w / 2, y + 24, f"{t['read']:g}", 13, "#ffffff", True, "middle"); s.text(123 + (t["read"] + t["use"] / 2) * w, y + 24, f"{t['use']}", 13, "#ffffff", True, "middle")
        s.text(134 + t["price"] * w, y + 25, f"= {t['price']:g}" + ("   lowest price, chosen" if win else ""), 14.5, C.INK, win)
    s.legend([(C.COMPUTE, "still to be read there, minus what is found"), (C.MEMORY, "blocks in use by running answers")], 28, 312)
    s.source(f"Source: scripts/calc/dynamo_router.py, with the default weights of {V}: scorer.rs lines 123 to 191."); s.save("svg/dyn-price.svg")


def router():
    F = sim.simulate(); H = 420
    s = SVG(960, H, "Ten steps of a cache-aware router", "Three servers. For each new chat the router adds up reading and memory and picks the lowest price."); s.heading("Follow the notes, unless their owner is busy", "Each new chat is priced on three servers. Blue: to be read. Green: in use. The lowest sum wins")
    for i, n in enumerate("ABC"):
        s.rect(28, 84 + i * 76, 904, 66, C.PANEL, r=8); s.text(42, 122 + i * 76, f"Server {n}", 15, bold=True)
    s.legend([(C.COMPUTE, "still to be read, minus what is found"), (C.MEMORY, "in use by running answers"), (C.GOOD, "chosen")], 28, 326)

    def draw(k):
        f = F[k]; s.rect(818, 20, 114, 28, C.INK, r=14); s.text(875, 39, f"Step {k + 1} of {len(F)}", 12.5, "#ffffff", True, "middle")
        last = next((F[j] for j in range(k, -1, -1) if F[j]["table"]), None)
        for i, t in enumerate(last["table"]):
            y = 98 + i * 76; w = 12; live = f["table"] is not None; a, b = (C.COMPUTE, C.MEMORY) if live else (C.WAIT, C.WAIT)
            s.rect(140, y, max(2, t["read"] * w), 38, a, r=5); s.rect(143 + t["read"] * w, y, t["use"] * w, 38, b, r=5)
            if live:
                s.text(156 + t["price"] * w, y + 25, f"{t['read']:g} + {t['use']} = {t['price']:g}", 14, C.INK, t["server"] == f["pick"])
                if t["server"] == f["pick"]:
                    s.rect(836, y + 3, 82, 32, C.GOOD, r=6); s.text(877, y + 24, "chosen", 13, "#ffffff", True, "middle")
        s.rect(28, H - 70, 904, 34, C.PANEL, r=8); s.text(42, H - 48, f["note"], 13.5, C.INK, maxw=880)
    s.frames(draw, len(F), 2.8); s.source(f"Source: simulation in scripts/calc/dynamo_router.py with the default weights of {V}. Gray: the last prices, no new chat."); s.save("anim/dyn-router.svg")


def planner():
    s = SVG(960, 336, "The planner's four thresholds", "Readers are added when a queue holds one full context of text and removed when all queues are below a tenth. Writers are added when memory in use and queued passes 100 percent and removed when all are below 60 percent.")
    s.heading("Every five seconds: too full, add one. Too empty, remove one", "The planner's simple rules. It changes one server at a time and must be switched on")
    for y, head, lo, hi, unit, up, down in ((104, "Readers", .1, 1.0, "text waiting, against the longest text the model allows", "one is above 100%: add a reader", "all below 10%: remove one"), (206, "Writers", .6, 1.0, "memory in use and queued, against the memory there is", "one is above 100%: add a writer", "all below 60%: remove one")):
        x0, w = 150, 560; s.text(28, y + 26, head, 15, bold=True)
        s.rect(x0, y, w * lo / 1.25, 40, C.TINT[C.WAIT], C.WAIT, r=4); s.rect(x0 + w * lo / 1.25, y, w * (hi - lo) / 1.25, 40, C.TINT[C.GOOD], C.GOOD, r=4); s.rect(x0 + w * hi / 1.25, y, w * .25 / 1.25, 40, C.TINT[C.BAD], C.BAD, r=4)
        s.text(x0 + w * (lo + hi) / 2.5, y + 25, "leave it", 13, anchor="middle"); s.text(730, y + 14, up, 12.5, C.INK, True, maxw=204); s.text(730, y + 48, down, 12.5, C.INK2, maxw=204); s.text(x0, y + 60, unit, 12.5, C.INK2)
        s.text(x0 + w * lo / 1.25, y - 7, f"{100 * lo:.0f}%", 12, C.INK2, anchor="middle"); s.text(x0 + w * hi / 1.25, y - 7, "100%", 12, C.INK2, anchor="middle")
    s.source(f"Source: {V}: components/src/dynamo/planner/core/load_scaling.py lines 26 to 37, defaults.py. By default it never uses more than eight chips."); s.save("svg/dyn-planner.svg")


def defaults():
    s = SVG(960, 356, "What is on by default", "Of seven functions of Dynamo only the frontend is on. Requests are dealt out in turn. Cache-aware routing, reports, split, planner, restart and queueing are off.")
    s.heading("With every default on, Dynamo is a fast front desk that deals requests out in turn", "Each gain must be switched on")
    rows = [("Spread requests over servers, in turn", True, ""), ("Send a chat to the server that knows it", False, "--router-mode kv"), ("Let engines report what they hold", False, "--kv-events-config on every engine"), ("Read and write on different chips", False, "--disaggregation-mode"), ("Add and remove servers", False, "deploy the planner"), ("Restart an answer after a crash", False, "--migration-limit 3"), ("Make new requests wait when all are full", False, "a threshold in the policy file")]
    for i, (t, on, how) in enumerate(rows):
        y = 84 + i * 33; s.rect(28, y, 52, 24, C.GOOD if on else C.WAIT, r=12); s.circle(68 if on else 40, y + 12, 9, "#ffffff"); s.text(96, y + 17, t, 14, bold=on); s.text(470, y + 17, how or "on", 13, C.INK2, mono=how.startswith("--"))
    s.source(f"Source: {V}: groups/router_args.py line 412, vllm/args.py lines 677 to 698, frontend_args.py line 696, planner configuration."); s.save("svg/dyn-defaults.svg")


def gains():
    g = defaultdict(list)
    for r in calc("dynamo_vs_plain.csv"):
        near = abs((date.fromisoformat(r["dynamo_run"]) - date.fromisoformat(r["plain_run"])).days) <= 8
        if r["what_differs"] == "split + Dynamo vs plain" and near and r["tokens_in"] != "1024":
            g[(r["model"], r["chip"])].append((float(r["speed_per_user_tps"]), float(r["ratio"])))
    fig, ax = K.figure("The split pays when many share a chip, and costs when each wants speed", "Work per chip with Dynamo and a split, divided by the plain engine on the same chip. Blue: coding sessions. Gray: plain text", h=4.9, left=.105, bottom=.17, right=.79, top=.82); say = []
    ends = []
    for (m, h), v in sorted(g.items()):
        c = C.COMPUTE if m == "Kimi-K3.1-Pro" else C.INK3; v.sort(); ax.plot([a for a, _ in v], [b for _, b in v], color=c, lw=2.2, marker="o", ms=6, mec="white"); ends.append([v[-1][1], v[-1][0], f"{m.replace('-Pro', ' Pro').replace('MiniMax-M', 'MiniMax M').replace('Kimi-K', 'Kimi K')}, {h.upper()}"]); say.append(f"{m} on {h}: " + ", ".join(f"{b} at {a:.0f}" for a, b in v))
    ax.axhline(1, color=C.INK2, lw=1.4); ax.set_ylim(0, 2.75); ax.set_xlim(0, 310); ax.set_yticks([.5, 1, 1.5, 2, 2.5], ["0.5×", "1×, equal", "1.5×", "2×", "2.5×"]); ax.set_xlabel("Speed for each user, tokens a second")
    ends.sort(); y = -1
    for r, x, t in ends:
        y = max(r - .03, y + .17); ax.annotate(t, (x, r), xytext=(318, y), fontsize=9.6, color=C.INK2, annotation_clip=False, va="center", arrowprops=dict(arrowstyle="-", color=C.GRID, lw=1))
    K.save(fig, "charts/dyn-gains.svg", "Source: InferenceX, June to December 2026; data/calc/dynamo_vs_plain.csv: every pair with a split and 8,192 tokens in or coding sessions, runs at most 8 days apart. Builds can differ. Kimi K3.1 Pro: coding sessions with guessing on. Ratios are ours.", "Dynamo with a split against the plain engine", "; ".join(say))


def people():
    shares("charts/dyn-people.svg", "NVIDIA writes most of it and decides all of it", "Share of 3,183 commits in the last six months, by employer", [(q["employer"], float(q["share_pct"]), {"NVIDIA": "at least", "Other known companies": "DaoCloud, Intel, CoreWeave, Datadog, Amazon"}.get(q["employer"], "")) for q in calc("engine_people.csv") if q["project"] == "dynamo"],
           "Source: git history to 30 December 2026, our count without merge commits and robots; data/calc/engine_people.csv. A name counts for NVIDIA if one of its author or sign-off lines carries an NVIDIA address.", left=.22)


if __name__ == "__main__":
    timeline(); family(); architecture(); price(); router(); planner(); defaults(); gains(); people()
