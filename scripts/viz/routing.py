"""Pictures for card 2.11, scheduling and cache-aware routing."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import palette as C
import chartkit as K
import card_charts as CC
from card_trees import tree
from svgkit import SVG
from timeline import column_timeline

sys.path.insert(0, str(K.ROOT / "scripts/calc"))
import routing as T


def servers(s, x, y, held, hot=None, load=None, w=196):
    for i, h in enumerate(held):
        yy = y + i * 62
        s.rect(x, yy, w, 52, C.PANEL, C.INK3, 1.2); s.text(x + 10, yy + 20, f"server {i + 1}", 12.5, bold=True)
        for k, n in enumerate(h):
            s.rect(x + 10 + k * 46, yy + 27, 42, 19, C.MEMORY if hot and n == hot[0] and i == hot[1] else C.TINT[C.MEMORY], C.MEMORY, 1.2, 4); s.text(x + 31 + k * 46, yy + 41, n, 11.5, "#ffffff" if hot and n == hot[0] and i == hot[1] else C.INK, True, "middle")
        if load is not None:
            for k in range(load[i]):
                s.circle(x + w - 14 - k * 13, yy + 16, 4.6, C.COMPUTE)


def before_after():
    s = SVG(960, 390, "A router that takes turns, and a router that knows where the notes are",
            "Before: the next step of agent A is sent to server 2 because it is its turn. Its notes are on server 1, so 100,000 tokens are read again. After: the router compares stored notes with waiting lines and sends the step to server 1, where only 2,000 tokens are new.")
    s.heading("The same request, sent to the wrong server and to the right one", "Agent A sends its next step: 98,000 tokens that were seen before, and 2,000 new ones")
    held = [["A", "D"], ["B", "E"], ["C", "F"]]
    for k, (x0, t, to, txt, c) in enumerate([(28, "Before: servers take turns", 1, "100,000 tokens to read", C.BAD), (500, "After: look for the notes first", 0, "2,000 tokens to read", C.GOOD)]):
        s.text(x0, 92, t, 14.5, bold=True); s.box(x0, 170, 96, 56, "Agent A", "next step", C.COMPUTE, size=13, body_size=12)
        s.box(x0 + 126, 170, 80, 56, "Router", "", C.INK, size=13); s.line(x0 + 98, 198, x0 + 124, 198, arrow=True)
        servers(s, x0 + 236, 110, held, ("A", 0)); s.path(f"M{x0 + 208},198 C{x0 + 222},198 {x0 + 214},{136 + to * 62} {x0 + 234},{136 + to * 62}", c, 2.6, arrow=True)
        s.rect(x0, 306, 432, 34, C.TINT[c], c, 1.4); s.text(x0 + 216, 328, ("✕ " if c == C.BAD else "✓ ") + txt, 14, bold=True, anchor="middle")
    s.text(28, 360, "Green blocks: notes that a server still holds for a conversation.", 12.5, C.INK2)
    s.source("Source: schematic, this repo, December 2026. Text lengths are illustrative for a coding agent.")
    s.save("svg/route-before-after.svg")


def animation():
    s = SVG(960, 432, "A cache-aware router fills a hot server, and then has to look at the queue as well",
            "Requests arrive. First each goes to the server that holds its notes. Then many requests share the same notes on server 1 and its line grows. The router then weighs the saved reading against the waiting line and sends one to a free server, which gets its own copy of the notes.")
    s.heading("Follow the notes, but watch the waiting line", "Dots are requests waiting at each server. Blocks are stored notes")
    F = [([["A"], ["B"], ["C"]], [0, 0, 0], None, None, "Three servers, each with notes for one customer's instructions."),
         ([["A"], ["B"], ["C"]], [1, 0, 0], "A", 0, "A request with A's instructions goes to server 1. The notes are there."),
         ([["A"], ["B"], ["C"]], [1, 1, 0], "B", 1, "B's request goes to server 2, for the same reason."),
         ([["A"], ["B"], ["C"]], [5, 1, 0], "A", 0, "Customer A gets busy. Following the notes alone, everything lands on server 1."),
         ([["A"], ["B"], ["C"]], [6, 1, 0], "A", 0, "The line at server 1 now costs more time than reading A's text again."),
         ([["A"], ["B"], ["C", "A"]], [6, 1, 1], "A", 2, "So the next one goes to server 3, which reads the text once and keeps the notes."),
         ([["A"], ["B"], ["C", "A"]], [4, 1, 3], "A", 2, "Two servers can now serve customer A. The line gets shorter.")]

    def draw(i):
        held, load, who, to, msg = F[i]
        s.box(296, 180, 118, 66, "Router", "saved reading − waiting", C.INK, size=13, body_size=11)
        servers(s, 560, 96, held, (who, to) if who else None, load, 300)
        if who:
            s.box(90, 186, 120, 56, f"request {who}", "", C.COMPUTE, size=14); s.line(212, 214, 293, 214, arrow=True)
            s.path(f"M416,214 C480,214 480,{122 + to * 62} 557,{122 + to * 62}", C.GOOD if i != 4 else C.BAD, 2.6, arrow=True)
        s.rect(28, 330, 904, 34, C.PANEL); s.text(42, 352, msg, 14)
    s.frames(draw, len(F), 1.9)
    s.legend([(C.COMPUTE, "request waiting"), (C.MEMORY, "stored notes")], 28, 392)
    s.source("Source: schematic of the scoring rules in llm-d, NVIDIA Dynamo and SGLang's router, December 2026.")
    s.save("anim/route-hot-spot.svg")


def timeline():
    P, E, X, O = C.COMPUTE, C.GOOD, C.BAD, C.GOOD
    column_timeline("svg/route-timeline.svg", "Web servers knew the trick in 1998. Model servers learned it in 2024", "Blue: paper. Green: software or live service. Red: incident or warning.",
                    "Timeline of request routing from 1997 to December 2026.",
                    [("c211-ms-hash97", "Consistent hashing", P), ("c211-ms-lard98", "Web servers route by content", P), ("h-orca22", "Orca: a new queue at every step", P), ("c211-ms-preble24", "Preble routes by cache and by queue", P), ("c211-ms-conductor24", "Kimi picks the shortest wait", O),
                     ("c211-ms-sglrouter24", "SGLang's router, on by default", E), ("c211-ms-dynamo25", "Dynamo listens to the engines", E), ("c211-ms-incident25", "Claude requests stick to a wrong pool", X), ("c211-ms-gaie25", "In Kubernetes' default recipe", E), ("c211-ms-sticky26", "llm-d: one rule instead of four", E),
                     ("c211-ms-cacheroute26", "Meta prints where it loses", P), ("c211-ms-llmd1", "llm-d 1.0", E), ("c211-ms-sglrouter26", "SGLang's new router: cache off", E), ("c211-ms-pilot26", "IBM: 22 million requests a week", O), ("c211-ms-cascade26", "A fleet that stays broken", X)],
                    "Source: data/milestones.csv: papers, tagged code and company posts, 1997 to 2026.")


def family():
    tree("svg/route-family-tree.svg", "Four questions that a scheduler answers", "Each row is one question. The last box says where it stands in December 2026",
         "Four branches. Which server has the text: common. Which one is free: standard. Who goes first: options in every engine. When to say no: new.",
         [("Who has the text?", [("May 2024", "Preble"), ("Dec 2024", "SGLang"), ("March 2025", "Dynamo"), ("Aug 2026", "llm-d's one rule")], "good", "common, not always on"),
          ("Who is free?", [("1990s", "Web servers"), ("Dec 2026", "ServiceDebt")], "good", "the default everywhere"),
          ("Who goes first?", [("Oct 2022", "Orca"), ("Dec 2023", "Fair shares"), ("Aug 2024", "Guess the length"), ("June 2026", "UniBoost")], "wait", "first come, first served, unless changed"),
          ("When to say no?", [("June 2024", "Mooncake"), ("Oct 2026", "llm-d 1.0"), ("Nov 2026", "Deadlines")], "new", "new; saves a fleet in trouble")],
         "Source: papers and tagged code in data/milestones.csv and data/framework_features.csv, rows c211.")


def fleet():
    x = (1, 2, 4, 8, 16); a = [T.hits(n) * 100 for n in x]; b = [T.hits(n, sticky=True) * 100 for n in x]
    fig, ax = K.figure("Blind routing gives a fleet the memory of one server", "Percent of the input found in a cache. 150 shared openings, room for 19 on each server", h=4.5, left=.08, bottom=.18, right=.8)
    for y, c, n in ((b, C.MEMORY, "cache-aware"), (a, C.WAIT, "blind")):
        ax.plot(range(5), y, color=c, marker="o", ms=8, mec="white", lw=2.6); ax.text(4.1, y[-1], f"{n}: {y[-1]:.0f}%", va="center", fontweight="bold")
        if n == "cache-aware":
            for i, v in enumerate(y[:-1]): ax.text(i - .06, v + 4, f"{v:.0f}", ha="right", fontsize=10.5)
    pb, ps = K.bench("c211-bm-gol-hit-blind"), K.bench("c211-bm-gol-hit-sticky"); ax.scatter([3, 3], [pb, ps], s=150, facecolors="none", edgecolors=C.INK, linewidths=2.2, zorder=5); ax.text(3.1, 26, "circles: measured", fontsize=10.5)
    ax.set_xticks(range(5), x); ax.set_xlim(-.2, 4.05); ax.set_ylim(0, 108); ax.set_yticks([0, 25, 50, 75, 100]); ax.set_xlabel("Servers in the fleet")
    K.save(fig, "charts/route-fleet.svg", "Source: scripts/calc/routing.py, December 2026, a simulation. The room for 19 openings is our fit. Circles: A. Golubev, June 2026, grade B.", "Share of input found in a cache, by fleet size", "; ".join(f"{n} servers: blind {p:.0f}%, cache-aware {q:.0f}%" for n, p, q in zip(x, a, b)) + f"; measured with 8 servers: {pb:.0f}% and {ps:.0f}%")


def wrong():
    CC.hbars("charts/route-wrong.svg", "One wrong turn costs an agent eleven times the reading", "Seconds of reading for an average agent request of 86,200 tokens, of which 91% was read before", [("Server that holds the text", T.step_seconds(True), C.GOOD), ("Any other server", T.step_seconds(False), C.BAD)],
             "Source: scripts/calc/routing.py, December 2026, a model from three published numbers: length, reuse, and 24,027 tokens/s for GLM-5.2 on eight B200.", fmt="{:.2f} s", left=.24, h=2.8)


def sticky():
    k = ("blind", "stick", "plan"); h = [K.bench("c211-bm-meta-hit-" + v) for v in k]; c = [K.bench("c211-bm-meta-cap-" + v) for v in k]; n = ("Blind", "Always follow\nthe cache", "Cache and load,\nplanned")
    fig, ax = K.plt.subplots(1, 2, figsize=(9.6, 4.3)); fig.subplots_adjust(left=.05, right=.97, top=.7, bottom=.2, wspace=.12)
    fig.text(.03, .94, "Following the cache alone finds more and serves no more", fontsize=14.5, fontweight="bold", color=C.INK); fig.text(.03, .875, "Meta's test on 60 H100, Llama 3.3 70B", fontsize=11, color=C.INK2)
    for a, y, t, f, col in ((ax[0], h, "Input found in a cache", "{:.0f}%", [C.WAIT, C.MEMORY, C.MEMORY]), (ax[1], c, "Requests a second, in time", "{:.0f}", [C.WAIT, C.BAD, C.GOOD])):
        a.bar(range(3), y, width=.56, color=col); a.set_title(t, loc="left", fontsize=11.5, fontweight="bold")
        for i, v in enumerate(y): a.text(i, v + max(y) * .02, f.format(v), ha="center", fontweight="bold")
        a.set_xticks(range(3), n); a.set_ylim(0, max(y) * 1.15); a.set_yticks([]); a.grid(False); a.spines[["left", "top", "right"]].set_visible(False)
    K.save(fig, "charts/route-sticky.svg", "Source: Meta, CacheRoute (arXiv 2608.19677), August 2026, grade C: engine not named. In time: 99% of first words within 3.5 s. Bars 1 and 2 on the right overlap within their error.", "Cache hits and capacity of three routing rules", "; ".join(f"{q.replace(chr(10), ' ')}: {p}% found, {r:.0f} requests a second" for q, p, r in zip(n, h, c)))


def evidence():
    CC.evidence("charts/route-evidence.svg", "Large gains on busy fleets with shared text, and four ways to lose", "Change against blind routing on the same servers. Letter is the evidence grade.",
                [("", [("c211-bm-meta-70b", "Capacity: 60 H100, shaped like real traffic"), ("c211-bm-golubev-512", "Output: 8 small GPUs, outside test"), ("c211-bm-llmd-b2b-57", "Reading: business openings, 57 requests/s"), ("c211-bm-llmd-code-mid", "Reading: coding, middle of ten loads")]),
                 ("", [("c211-bm-llmd-reason-450", "Output: long answers, worst of five loads"), ("c211-bm-debt-e2e", "Whole answer: a hot spot, slowest 5%"), ("c211-bm-meta-70b-sticky", "Capacity: follow the cache only"), ("c211-bm-meta-32b-mid", "Capacity: little shared text (0.50 to 0.67)")])],
                "Source: data/benchmarks.csv, 2026. Loads differ; conditions are in the table on the page.", left=.37, log=True)


def case():
    p = [("memory of the chip", "chip", C.MEMORY), ("ordinary memory", "host", "#7fdcc6"), ("copied from a neighbor", "peer", C.NETWORK), ("computed again", "none", C.COMPUTE)]
    fig, ax = K.figure("Of every 100 tokens, fewer than three were computed", "Where the input of one day came from, in percent. GLM-5.3 at IBM Research", h=2.9, left=.04, right=.96, bottom=.14, top=.6); x = 0
    for n, k, c in p:
        v = K.bench("c211-bm-pilot-" + k); ax.barh(0, v, left=x, height=.7, color=c, edgecolor="white", lw=1.5)
        if v > 5: ax.text(x + v / 2, 0, f"{v}%", ha="center", va="center", color="white" if k == "chip" else C.INK, fontweight="bold")
        x += v
    ax.set_xlim(0, 100); ax.set_yticks([]); ax.set_xticks([]); ax.grid(False); ax.spines[["left", "bottom"]].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=f"{n}, {K.bench('c211-bm-pilot-' + k)}%") for n, k, c in p], loc="upper left", bbox_to_anchor=(.02, .78), ncols=4, fontsize=9.5, columnspacing=1.2)
    K.save(fig, "charts/route-case.svg", "Source: llm-d blog by IBM Research and Red Hat, 9 December 2026, grade D: number of chips and engine version not stated.", "Where the input came from", "; ".join(f"{n}: {K.bench('c211-bm-pilot-' + k)}%" for n, k, _ in p))


def outage():
    CC.hbars("charts/route-outage.svg", "A warm fleet that loses half its servers may not recover by itself", "Percent of requests answered in a drill: half of the servers gone for 170 seconds, then back", [("Cache-aware routing", K.bench("c211-bm-dis-plain"), C.BAD), ("The same, with a queue at the gate", K.bench("c211-bm-dis-queue"), C.GOOD)],
             "Source: llm-d, 22 December 2026, Qwen3 32B on 16 H200, 20 requests a second, grade D: number format not stated.", fmt="{:.0f}%", left=.33, h=2.8)


def adoption():
    CC.adoption("charts/route-adoption.svg", "Seven months to the first engine, sixteen to the default Kubernetes recipe", "Months after Preble, 7 May 2024",
                [("c211-ms-preble24", "Preble"), ("c211-ms-sglrouter24", "SGLang"), ("c211-ms-dynamo25", "Dynamo"), ("c211-ms-gaie25", "Kubernetes\nrecipe"), ("c211-ms-llmd1", "llm-d 1.0")], "Source: data/milestones.csv: paper and tagged code, 2024 to 2026.")


if __name__ == "__main__":
    before_after(); animation(); timeline(); family(); fleet(); wrong(); sticky(); evidence(); case(); outage(); adoption()
