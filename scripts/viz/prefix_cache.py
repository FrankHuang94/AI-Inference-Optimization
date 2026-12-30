"""Pictures for technique card 2.3. Data: workloads.csv, prices.csv, benchmarks.csv, milestones.csv; formulas from labs/prefix-cache/lab.py."""
import importlib.util
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K
import card_charts as CC
from timeline import column_timeline

sys.path.insert(0, str(K.ROOT / "scripts/calc"))
import agent_session

_s = importlib.util.spec_from_file_location("lab", K.ROOT / "labs/prefix-cache/lab.py")
lab = importlib.util.module_from_spec(_s); _s.loader.exec_module(lab)


def before_after():
    s = SVG(960, 372, "Three requests with the same opening, without and with a prefix cache",
            "Three requests start with the same instructions and tools. Without a cache all of the text is read three times. With a cache the first request reads it once and the others read only their own ending.")
    s.heading("Read the common opening once", "Three requests to the same assistant. Width is the number of tokens.")
    parts = [("instructions and tools", 420), ("file A", 130), ("question 1", 90)], [("instructions and tools", 420), ("file A", 130), ("question 2", 90)], [("instructions and tools", 420), ("question 3", 100)]
    for top, title, cached in ((86, "Before: everything is read every time", False), (226, "After: matching openings are looked up", True)):
        s.text(28, top, title, 14, bold=True)
        for r, row in enumerate(parts):
            x, y, same = 118, top + 12 + r * 34, True
            s.text(28, y + 19, f"request {r + 1}", 12.5, C.INK2); new = 0
            for j, (t, w) in enumerate(row):
                hit = cached and r > 0 and t in [q[0] for q in parts[0]] and same
                same = same and hit; new += 0 if hit else w
                s.rect(x, y, w - 3, 27, C.TINT[C.MEMORY] if hit else C.COMPUTE, C.MEMORY if hit else "none", 1.4, 4)
                s.text(x + w / 2 - 1, y + 18, t, 12, C.INK if hit else "#ffffff", not hit, "middle"); x += w
            s.text(772, y + 19, f"reads {round(new / 640 * 100)}%", 13, C.INK, True)
    s.legend([(C.COMPUTE, "read: arithmetic on the chip"), (C.MEMORY, "found in the cache")], 520, 86 - 24 + 24)
    s.source("Source: schematic, December 2026. 100% is the whole first request.")
    s.save("svg/prefix-before-after.svg")


def animation():
    s = SVG(960, 420, "A prefix tree grows, is reused, and drops its least used end",
            "Request 1 is read and stored as a chain of blocks. Request 2 shares the first two blocks, so it reads only one new block. Request 3 shares one block. When memory is full, the end that was unused for longest is dropped, and the shared start stays.")
    s.heading("The notes form a tree. Shared openings are stored once", "Each box is a block of text. Memory holds six blocks in this example.")
    pos = {"A": (60, 190, "Instructions"), "B": (250, 130, "File A"), "C": (440, 90, "Question 1"), "D": (440, 170, "Question 2"), "E": (250, 266, "Question 3"), "F": (440, 266, "Answer, file B"), "G": (630, 266, "Question 4")}
    parent = {"B": "A", "C": "B", "D": "B", "E": "A", "F": "E", "G": "F"}
    frames = [([], [], None, "The cache is empty."),
              ([], ["A", "B", "C"], None, "Request 1: nothing matches. Three blocks are read and kept."),
              (["A", "B"], ["D"], None, "Request 2 has the same opening. Two blocks are found, one is read."),
              (["A"], ["E"], None, "Request 3 shares only the instructions. One found, one read."),
              (["A", "E"], ["F"], None, "Its next step sends everything again. Two found, one read. Memory is now full."),
              (["A", "E", "F"], ["G"], "C", "The next step needs room. The end unused for longest, question 1, is dropped."),
              ([], [], None, "The instructions stay, because every request uses them.")]

    def draw(i):
        have = set()
        for a, (hit, new, drop, _) in enumerate(frames[:i + 1]):
            have |= set(new)
            if drop and (a < i):
                have.discard(drop)
        hit, new, drop, msg = frames[i]
        for k in sorted(have):
            if k in parent:
                (x1, y1, _), (x2, y2, _) = pos[parent[k]], pos[k]
                s.path(f"M{x1 + 160},{y1 + 24} C{x1 + 176},{y1 + 24} {x2 - 18},{y2 + 24} {x2 - 2},{y2 + 24}", C.WAIT, 1.8)
        for k in sorted(have):
            x, y, t = pos[k]
            if k == drop:
                s.rect(x, y, 160, 48, C.TINT[C.BAD], C.BAD, 1.8, 8, "5 4"); s.text(x + 80, y + 21, t, 13, bold=True, anchor="middle"); s.text(x + 80, y + 38, "✕ dropped", 12, C.INK2, anchor="middle")
            elif k in new:
                s.rect(x, y, 160, 48, C.COMPUTE, r=8); s.text(x + 80, y + 21, t, 13, "#ffffff", True, "middle"); s.text(x + 80, y + 38, "read now", 12, "#ffffff", anchor="middle")
            else:
                s.rect(x, y, 160, 48, C.MEMORY if k in hit else C.TINT[C.MEMORY], C.MEMORY, 1.6, 8); s.text(x + 80, y + (21 if k in hit else 29), t, 13, "#ffffff" if k in hit else C.INK, True, "middle")
                if k in hit:
                    s.text(x + 80, y + 38, "✓ found", 12, "#ffffff", anchor="middle")
        s.rect(28, 336, 904, 34, C.PANEL); s.text(42, 358, msg, 14)
        n = len(have) - (1 if drop else 0)
        s.text(932, 88, f"{n} of 6 blocks used", 13, C.INK2, anchor="end")
    s.frames(draw, len(frames), 1.8)
    s.source("Source: schematic of the tree in the SGLang paper (arXiv 2312.07104, 2023) with least-recently-used eviction. Text is illustrative.")
    s.save("anim/prefix-tree.svg")


def timeline():
    P, E, X, O = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/prefix-timeline.svg", "From a personal shortcut to a line on every price list", "Blue: technical step. Green: released code. Red: a problem admitted. Orange: a price.",
                    "Timeline of prefix caching from llama.cpp in June 2023 to Google's announced write charge in December 2026.",
                    [("c23-ms-03", "llama.cpp skips the start shared with the last prompt", E), ("c23-ms-04", "vLLM paper: one shared start, declared in advance", P), ("c23-ms-05", "Prompt Cache reuses marked text anywhere", P), ("h-radixattention23", "SGLang: all prompts in one tree, found automatically", P),
                     ("vllm-m09", "vLLM ships it as an option", E), ("h-gcache24", "Google prices cached input, first of five sellers", O), ("c23-ms-09", "CacheBlend reuses text beyond the start", P), ("h-dscache24", "DeepSeek: automatic, on disk, no storage fee", O), ("c23-ms-13", "Stanford finds caches shared between customers", X),
                     ("vllm-m18", "vLLM switches it on by default", E), ("c23-ms-14", "vLLM adds a salt for each customer", E), ("c23-ms-17", "OpenAI starts to charge for writing", O), ("c23-ms-18", "vLLM: on by default for hybrid models", E), ("c23-ms-22", "vLLM bug: the salt was lost after tool calls", X), ("c23-ms-26", "Google announces a write charge for January", O)],
                    "Source: data/milestones.csv; papers, tagged code, release notes and price pages, 2023 to 2026.")


def insight():
    s = SVG(960, 330, "Notes depend only on what came before them", "Two rows of six blocks. In the first, new text is added at the end and five of six blocks are reused. In the second, one word changes in block two, and every block from there on is read again, although blocks three to six hold the same words.")
    s.heading("The notes for a block depend on everything before it, and on nothing after it", "Each box is a block of text. The number under it is its fingerprint, made from its own words and the fingerprint before it.")
    a = ["instructions", "tools", "file A", "question 1", "answer 1"]
    def row(y, title, blocks, fp, start):
        s.text(28, y, title, 14, bold=True)
        for i, (b, f) in enumerate(zip(blocks, fp)):
            x = 28 + i * 152; new = i >= start
            s.rect(x, y + 12, 140, 44, C.COMPUTE if new else C.TINT[C.MEMORY], "none" if new else C.MEMORY, 1.5); s.text(x + 70, y + 39, b, 13, "#ffffff" if new else C.INK, True, "middle"); s.text(x + 70, y + 74, f, 12, C.INK2, anchor="middle", mono=True)
            if i:
                s.line(x - 11, y + 34, x - 2, y + 34, C.INK2, 1.4, arrow=True)
    row(92, "Add to the end: only the new block is read", a + ["question 2"], ["7f3a", "c210", "09be", "5d47", "e8c1", "41aa"], 5)
    row(200, "Change one word near the start: everything after it is read again", ["instructions", "tools, edited", "file A", "question 1", "answer 1", "question 2"], ["7f3a", "b95e", "2c08", "f7d3", "60ab", "9e1c"], 1)
    s.legend([(C.MEMORY, "found"), (C.COMPUTE, "read again")], 700, 300)
    s.source("Source: schematic of block fingerprints in vLLM 0.36.0 (kv_cache_utils.py). Fingerprints are made up.")
    s.save("svg/prefix-chain.svg")


def session():
    r = agent_session.run()
    CC.hbars("charts/prefix-session.svg", "The same agent task costs 27 cents or $2.76 to read, depending on habits", "Dollars of input for one 26-step session on a $2.00 model", [("No caching", r["none"], C.WAIT), ("Caching, prompt kept stable", r["cache"], C.MONEY), ("The same, with one long break", r["pause"], C.MONEY), ("Caching, but the first line\nshows the time", r["clock"], C.BAD)],
             "Source: scripts/calc/agent_session.py with OpenAI's gpt-6.2-sol list prices, 29 December 2026: $2.00 new, $0.10 cached, $2.50 written. Session shape from two published studies. A model.".replace("$", "\\$"), fmt="\\${:.2f}", left=.3)


def eviction():
    n = [4, 16, 64, 128]; meas = [K.bench(f"c23-bm-evict-{k}") for k in n]; sim = [100 * sum(lab.random_openings(k, q, 79_280, seed=z) for z in range(1, 21)) / 20 for k, q, _ in lab.PREFIXBENCH]
    fig, ax = K.figure("When the notes do not fit, reuse collapses", "Share of input found in the cache. Openings of 8,192 tokens; the memory holds nine of them", h=4.4, left=.09, bottom=.17, right=.96, top=.76)
    for i, (m, q) in enumerate(zip(meas, sim)):
        ax.bar(i - .2, m, width=.37, color=C.MEMORY); ax.bar(i + .2, q, width=.37, color=C.TINT[C.MEMORY], edgecolor=C.MEMORY, lw=1); ax.text(i - .2, m + 1.5, f"{m:.1f}%", ha="center", fontweight="bold", fontsize=10.5); ax.text(i + .2, q + 1.5, f"{q:.1f}%", ha="center", fontsize=10.5)
    ax.set_xticks(range(4), [f"{k} openings\nin random order" for k in n]); ax.set_yticks([0, 25, 50, 75, 100], ["0", "25%", "50%", "75%", "100%"]); ax.set_ylim(0, 102); ax.grid(axis="x", visible=False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, facecolor=f, edgecolor=C.MEMORY, label=l) for f, l in ((C.MEMORY, "Measured on vLLM 0.21"), (C.TINT[C.MEMORY], "Our simulation of the dropping rule"))], loc="upper left", bbox_to_anchor=(.02, .85), ncols=2, fontsize=10)
    K.save(fig, "charts/prefix-eviction.svg", "Source: PrefixBench (arXiv 2609.19657, September 2026), table 3: Qwen2.5 32B on one H100, room for 79,280 tokens. Simulation: labs/prefix-cache/lab.py.", "Measured and simulated reuse when memory is short", "; ".join(f"{k} openings: measured {m:.1f}%, simulated {q:.1f}%" for k, m, q in zip(n, meas, sim)))


def evidence():
    CC.evidence("charts/prefix-evidence.svg", "Large gains on long shared openings, none without one", "Gain over the same system without reuse, on a scale that multiplies. Letter is the evidence grade. Red: worse.",
                [("", [("w-bm-29", "First word: 8K shared, vLLM"), ("c23-bm-02", "First word: 8K shared, TensorRT-LLM"), ("c23-bm-01", "First word: 2K shared, vLLM"), ("c23-bm-03", "First word: nothing shared")]),
                 ("", [("c23-bm-11", "API bill: agent on GPT-5.2"), ("c23-bm-12", "API bill: agent on Claude Sonnet 4.5"), ("c23-bm-13", "First word at an API: GPT-4o, all cached")]),
                 ("", [("c23-bm-08", "Output: chats with long answers"), ("c23-bm-15", "Answer quality: reuse beyond the start")])],
                "Source: data/benchmarks.csv, 2024 to 2026. Speed, cost and quality are different measures; conditions are in the table on the page.", left=.37, log=True)


def discovery():
    w = [r for r in K.rows("workloads.csv") if r["workload_id"].startswith("c23-wl-pd-")]; v = [float(r["value"]) for r in w]
    fig, ax = K.figure("Moving one block of text raised reuse from 8% to 74% in a week", "Share of input found in the cache, by week, early 2026. ProjectDiscovery's security agent", h=4.0, left=.08, bottom=.2, right=.97, top=.8)
    for i, x in enumerate(v):
        ax.bar(i, x, width=.66, color=C.MEMORY if i >= 2 else C.WAIT); ax.text(i, x + 2, f"{x:.0f}%", ha="center", fontweight="bold", fontsize=10.5)
    ax.annotate("changing text moved\nto the end", (1.62, 62), xytext=(.5, 62), ha="center", va="center", fontsize=10.5, arrowprops=dict(arrowstyle="->", color=C.INK2))
    ax.set_xticks(range(9), [f"{r['period'].split('of ')[1].split(' ')[0]} {r['period'].split(' ')[-2][:3]}" for r in w]); ax.set_ylim(0, 100); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.set_xlabel("Week starting")
    K.save(fig, "charts/prefix-discovery.svg", "Source: ProjectDiscovery, 10 April 2026, grade C. Week dates counted from the week of 16 February named in the post.", "Weekly cache rate at ProjectDiscovery", "; ".join(f"week {i + 1}: {x:.1f}%" for i, x in enumerate(v)))


def prices():
    P = {r["price_id"]: r for r in K.rows("prices.csv")}; share = lambda i: 100 * float(P[i]["cached_input_usd_per_mtok"]) / float(P[i]["input_usd_per_mtok"])
    it = [("DeepSeek V4.1 Flash", "w-pr-ds-01"), ("Claude Fable 5.2", "w-pr-an-01"), ("GPT-6.2 Sol", "w-pr-oa-02"), ("Claude Sonnet 5.6", "w-pr-an-03"), ("Gemini Neon", "w-pr-go-02"), ("Kimi K3.1 Pro", "w-pr-ms-01"), ("GLM-5.4 at Z.ai", "w-pr-zp-01"), ("Grok 4.7", "w-pr-xa-01")]
    CC.hbars("charts/prefix-prices.svg", "A cached token costs 2% to 25% of a new one", "Price of cached input as a share of normal input, list prices", [(n, share(i), C.MONEY) for n, i in it],
             "Source: sellers' price pages, 29 and 30 December 2026, in data/prices.csv. OpenAI, Anthropic and Moonshot also charge for writing.", fmt="{:.3g}%", left=.24)


def adoption():
    CC.adoption("charts/prefix-adoption.svg", "Priced within five months, and on by default within fifteen", "Months after the SGLang paper of 12 December 2023",
                [("h-radixattention23", "Paper; open code a month later"), ("h-gcache24", "First price\n(Google)"), ("vllm-m18", "Default in vLLM"), ("c23-ms-18", "Default for\nhybrid models")], "Source: data/milestones.csv, 2023 to 2026.")


if __name__ == "__main__":
    before_after(); animation(); timeline(); insight(); session(); eviction(); evidence(); discovery(); prices(); adoption()
