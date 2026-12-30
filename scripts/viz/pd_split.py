"""Pictures for technique card 2.8. Data: curves.csv, benchmarks.csv, milestones.csv; model from labs/prefill-decode-split/lab.py."""
import importlib.util
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K
import card_charts as CC
import json
from timeline import column_timeline

M = {r["model_id"]: r for r in K.rows("models.csv")}

_s = importlib.util.spec_from_file_location("lab", K.ROOT / "labs/prefill-decode-split/lab.py")
lab = importlib.util.module_from_spec(_s); _s.loader.exec_module(lab)


def before_after():
    s = SVG(960, 376, "One machine for both jobs, or one group for each job",
            "Before: every machine reads prompts and writes answers, and the two jobs interrupt each other. After: one group reads prompts, sends the notes over the network, and another group writes the answers.")
    s.heading("Give each half of the job its own machines", "Reading is limited by arithmetic, writing by memory")
    s.text(28, 96, "Before: every machine does both", 14.5, bold=True)
    for i in range(3):
        s.rect(28 + i * 140, 112, 126, 78, C.PANEL, C.INK3); s.rect(38 + i * 140, 122, 106, 26, C.COMPUTE, r=4); s.text(91 + i * 140, 140, "read", 13, "#ffffff", True, "middle"); s.rect(38 + i * 140, 154, 106, 26, C.MEMORY, r=4); s.text(91 + i * 140, 172, "write", 13, "#ffffff", True, "middle")
    s.text(470, 136, "One user's long prompt stops everyone else's words.", 13.5, C.INK2, maxw=440); s.text(470, 160, "All chips, settings and batch sizes are a compromise.", 13.5, C.INK2, maxw=440)
    s.text(28, 232, "After: readers, a link, and writers", 14.5, bold=True)
    for i in range(2):
        s.rect(28 + i * 140, 248, 126, 60, C.COMPUTE, r=8); s.text(91 + i * 140, 283, "read", 14, "#ffffff", True, "middle")
    s.line(300, 278, 462, 278, C.NETWORK, 3, arrow=True); s.text(380, 266, "notes", 13, C.INK, True, "middle"); s.text(380, 298, "over the network", 12, C.INK2, anchor="middle")
    s.rect(470, 248, 126, 60, C.MEMORY, r=8); s.text(533, 283, "write", 14, "#ffffff", True, "middle")
    s.text(620, 268, "Words come at a steady pace.", 13.5, C.INK2, maxw=310); s.text(620, 292, "The two groups must be sized to match, and the notes must travel.", 13.5, C.INK2, maxw=312)
    s.source("Source: schematic after Splitwise (arXiv 2311.18677, 2023) and DistServe (arXiv 2401.09670, 2024).")
    s.save("svg/pd-before-after.svg")


def animation():
    n = 16
    mixed = ["w"] * 5 + ["r"] * 4 + ["w"] * 7                 # the long prompt arrives at step 5 and takes four steps to read
    chunk = ["w"] * 5 + ["h"] * 8 + ["w"] * 3                 # cut into pieces: every step carries some reading and runs slower
    s = SVG(960, 452, "A long prompt arrives while two users are being served",
            "Three ways to handle a long prompt that arrives at step five. If it is read in one go, the two users wait four steps. If it is cut into chunks, they keep getting words but at half speed for eight steps. With separate machines they are not disturbed.")
    s.heading("A long prompt arrives. What happens to users who are already reading?", "Each box is a word for the two waiting users. The arrival is marked. Illustrative.")
    x0, w = 206, 45.4
    lanes = [("Read in one go", "same machine", 86), ("Read in chunks", "same machine", 186), ("Split", "two machines", 286)]

    def draw(i):
        for name, sub, y in lanes:
            s.text(28, y + 22, name, 14.5, bold=True); s.text(28, y + 41, sub, 12, C.INK2)
        for j in range(min(i + 1, n)):
            x = x0 + j * w
            m = mixed[j]
            s.rect(x, 86, w - 4, 52, C.COMPUTE if m == "r" else C.MEMORY, r=4); s.text(x + w / 2 - 2, 117, "stop" if m == "r" else "word", 12, "#ffffff", True, "middle")
            if chunk[j] == "h":
                s.rect(x, 186, w - 4, 26, C.COMPUTE, r=4); s.rect(x, 214, w - 4, 24, C.MEMORY, r=4)
                if (j - 5) % 2:
                    s.text(x + w / 2 - 2, 230, "word", 12, "#ffffff", True, "middle")
            else:
                s.rect(x, 186, w - 4, 52, C.MEMORY, r=4); s.text(x + w / 2 - 2, 217, "word", 12, "#ffffff", True, "middle")
            s.rect(x, 314, w - 4, 26, C.MEMORY, r=4); s.text(x + w / 2 - 2, 331, "word", 12, "#ffffff", True, "middle")
            if 5 <= j < 9:
                s.rect(x, 284, w - 4, 26, C.COMPUTE, r=4)
            if j == 9:
                s.rect(x, 284, w - 4, 26, C.NETWORK, r=4); s.text(x + w / 2 - 2, 301, "send", 12, "#ffffff", True, "middle")
            if j >= 10:
                s.rect(x, 284, w - 4, 26, C.PANEL, C.GRID, 1, 4)
        if i >= 5:
            s.path(f"M{x0 + 5 * w - 2},78 L{x0 + 5 * w - 2},348", C.INK, 1.4, "4 3")
        a, b, c = (sum(1 for j in range(min(i + 1, n)) if mixed[j] == "w"), sum(1 if chunk[j] == "w" else .5 for j in range(min(i + 1, n))), min(i + 1, n))
        s.rect(28, 366, 904, 34, C.PANEL); s.text(42, 388, f"Words so far for each waiting user:  one go {a}   ·   chunks {int(b)}   ·   split {c}", 14, bold=True)
        s.legend([(C.COMPUTE, "reading the long prompt"), (C.MEMORY, "writing"), (C.NETWORK, "moving notes")], 28, 422)
    s.frames(draw, n + 2, .75)
    s.source("Source: schematic after Sarathi (arXiv 2308.16369) and DistServe (arXiv 2401.09670). Split uses twice the machines here, so compare smoothness, not output.")
    s.save("anim/prefill-interference.svg")


def timeline():
    P, E, X, D = C.COMPUTE, C.GOOD, C.BAD, C.NETWORK
    column_timeline("svg/pd-timeline.svg", "From one clause in a paper to machines built for each half", "Blue: technical step. Green: released code or production use. Red: a warning or something shelved. Violet: a deal between companies.",
                    "Timeline of splitting prefill from decode, from Google in November 2022 to December 2026.",
                    [("h-pope22", "Google names the idea in one clause", P), ("h-sarathi23", "Sarathi: the milder rival, reading in chunks", P), ("h-splitwise23", "Splitwise: the first full design", P), ("h-distserve24", "DistServe adds a measure: requests served on time", P), ("h-mooncake24", "Mooncake: Kimi runs this way", E),
                     ("c28-ms-vllm-pd24", "vLLM ships it as an experiment", E), ("h-dsinfra25", "DeepSeek publishes its split service", E), ("h-dynamo25", "NVIDIA launches Dynamo", E), ("c28-ms-buzz25", "NVIDIA paper: not a universal solution", X), ("c28-ms-cpx25", "NVIDIA announces a chip only for reading, later shelved", X),
                     ("h-groqnvidia25", "NVIDIA licenses Groq's technology", D), ("c28-ms-meta-mlsys26", "Meta: about 30% less capacity needed", E), ("c28-ms-dynamo-cond26", "Dynamo decides for each request", E), ("c28-ms-cerebras-prod26", "Cerebras writes, AMD reads, in production", E), ("c28-ms-nvidia-cerebras26", "NVIDIA and Cerebras pair their systems", D)],
                    "Source: data/milestones.csv; papers, tagged code and company posts, 2022 to 2026.")


def meta():
    b = K.bench; rows = [("405B model\nstrict speed limit", "405b-online"), ("70B model\nstrict speed limit", "70b-online"), ("70B model\nno speed limit", "70b-offline")]
    fig, ax = K.figure("One formula shows the win, and shows why it vanishes without a speed limit", "Requests a second for 256 chips. Split = reader × writer ÷ (reader + writer)", h=4.4, left=.2, bottom=.14, right=.95, top=.76)
    say = []
    for i, (n, k) in enumerate(rows[::-1]):
        p, d, t = (b(f"c28-bm-meta-{k}-{q}") for q in ("reader", "writer", "together")); s = p * d / (p + d)
        ax.barh(i + .19, t, height=.34, color=C.WAIT); ax.barh(i - .19, s, height=.34, color=C.NETWORK); ax.text(t + 5, i + .19, f"{t:.0f}", va="center", fontsize=10.5); ax.text(s + 5, i - .19, f"{s:.1f}   = {p:.0f} × {d:.0f} ÷ {p + d:,.0f}", va="center", fontsize=10.5, fontweight="bold"); say.append(f"{n.replace(chr(10), ', ')}: together {t:.0f}, split {s:.0f}")
    ax.set_yticks(range(3), [q[0] for q in rows[::-1]]); ax.set_xlim(0, 510); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.WAIT, "Both jobs on the same machines"), (C.NETWORK, "Split, two groups in balance"))], loc="upper left", bbox_to_anchor=(.02, .855), ncols=2, fontsize=10)
    K.save(fig, "charts/pd-meta.svg", "Source: Meta, MLSys 2026 (May 2026), tables 6 to 8, grade C: Meta's simulator, chips not named. The sums are ours and round to the published 67, 356 and 143.", "Requests a second, together and split", "; ".join(say[::-1]))


def pair():
    lines = [("B200", (60, 70, 84, 117, 150, 176), "-", C.COMPUTE), ("B300", (52, 70, 85, 98, 117, 150), (0, (5, 2)), C.NETWORK)]
    fig, ax = K.figure("The split wins clearly at middle speeds. Above about 110, results are mixed", "Throughput of the split system divided by the unsplit one, at equal speed for each user", h=4.6, left=.09, bottom=.2, right=.93)
    say = []
    for chip, speeds, st, c in lines:
        g = [K.bench(f"c28-bm-ix-m3-{chip.lower()}-{s}", "gain_x") for s in speeds]
        ax.plot(speeds, g, color=c, ls=st, marker="o", ms=8, mec="white", mew=1.4); say.append(f"{chip}: " + ", ".join(f"{v:.2f} at {s}" for s, v in zip(speeds, g)))
        for s, v in zip(speeds, g):
            up = (chip, s) not in (("B200", 60), ("B200", 150), ("B200", 176), ("B300", 85), ("B300", 98), ("B300", 117))
            if (chip, s) != ("B200", 70):
                ax.text(s, v + (.055 if up else -.055), f"{v:.2f}×", ha="center", va="bottom" if up else "top", fontsize=10)
    ax.text(121, 1.64, "B200", color=C.INK, fontweight="bold", va="center"); ax.text(153, 1.11, "B300", color=C.INK, fontweight="bold", va="center")
    ax.axhline(1, color=C.INK2, lw=1.4, ls=(0, (6, 4))); ax.set_xlabel("Tokens a second for each user"); ax.set_xlim(45, 182); ax.set_ylim(.55, 1.95); ax.set_yticks([.75, 1, 1.25, 1.5, 1.75], ["0.75×", "1×", "1.25×", "1.5×", "1.75×"])
    K.save(fig, "charts/pd-pair.svg", "Source: InferenceX, 4 August 2026, grade A: MiniMax-M3, 4-bit, vLLM, same day and software image, 8,192 tokens in, 1,024 out. Split: 5 to 24 chips. Together: 2 to 8. The first word comes later when split.", "Split against together on two chips", "; ".join(say))


def cliff():
    pts = []
    for r in lab.curve("f-cv-m25-gb300"):
        a, b = lab.layout(r["serving_layout"])
        prompts = float(r["output_tps_per_gpu"]) * (a + b) / (.9 * float(r["output_tokens"]))
        pts.append((prompts * .9 * float(r["input_tokens"]) / a / K.bench("c28-bm-ix-reader-cap") * 100, float(r["ttft_median_s"])))
    pts.sort(); low = [q for q in pts if q[0] < 95]; high = [q for q in pts if q[0] >= 95]
    assert len(pts) == 18 and max(q[1] for q in low) < 1.1 and min(q[1] for q in high) > 5
    fig, ax = K.figure("Up to 94% busy, a second. Full, and every extra user joins a line", "Typical seconds until the first word, on a scale that multiplies, against how busy the reading chips are", h=4.4, left=.09, bottom=.18, right=.96)
    ax.set_yscale("log"); ax.scatter([q[0] for q in low], [q[1] for q in low], s=70, color=C.COMPUTE, edgecolor="white", lw=1.4, zorder=3); ax.scatter([q[0] for q in high], [q[1] for q in high], s=70, color=C.BAD, edgecolor="white", lw=1.4, zorder=3)
    ax.text(60, .7, f"{len(low)} runs: {min(q[1] for q in low):.1f} to {max(q[1] for q in low):.1f} s", ha="center", fontweight="bold", fontsize=10.5); ax.text(93.5, 30, f"{len(high)} runs with full readers:\n{min(q[1] for q in high):.0f} to {max(q[1] for q in high):.0f} s", ha="right", va="center", fontweight="bold", fontsize=10.5)
    ax.set_xlim(17, 104); ax.set_ylim(.25, 220); ax.set_yticks([.5, 1, 10, 100], ["0.5 s", "1 s", "10 s", "100 s"]); ax.minorticks_off(); ax.set_xticks([20, 40, 60, 80, 100], [f"{v}%" for v in (20, 40, 60, 80, 100)]); ax.set_xlabel("Share of full reading speed in use")
    K.save(fig, "charts/pd-reader-load.svg", "Source: InferenceX, 3 June 2026: all 18 runs of MiniMax-M2.5 on GB300, 16 to 2,048 users at once. Load is our division: prompt tokens read by each chip ÷ the full rate of 32,760 a second.", "First-word wait against reader load",
           f"{len(low)} runs below 95% load waited {min(q[1] for q in low):.1f} to {max(q[1] for q in low):.1f} seconds; {len(high)} runs above it waited {min(q[1] for q in high):.0f} to {max(q[1] for q in high):.0f}")


def sizes():
    r = json.loads((K.ROOT / "labs/prefill-decode-split/results.json").read_text()); rows = [q for q in r["by_size"] if q["machines"] != 12]; pub = r["public"]
    fig, ax = K.figure("A small split fleet gains in the middle and loses at the top", "Output of the best split divided by the same chips unsplit. Long prompts, MiniMax-M2.5", h=4.6, left=.09, bottom=.2, right=.8)
    for q, st in zip(rows, ((0, (1, 1.5)), "-")):
        xs, ys = [p["speed"] for p in q["points"]], [p["gain"] for p in q["points"]]
        ax.plot(xs, ys, color=C.COMPUTE, ls=st); ax.text(121.5, ys[-1], f"Our model,\n{q['machines']} machines", va="center", fontsize=10.5)
    ax.plot([q["speed"] for q in pub], [q["gain"] for q in pub], color=C.INK2, marker="o", ms=8, mec="white", mew=1.4, ls="none"); ax.text(99.5, pub[-1]["gain"] - .02, "Public test,\n6 to 14 newer chips", va="top", ha="center", fontsize=10.5, fontweight="bold")
    ax.axhline(1, color=C.INK2, lw=1.4, ls=(0, (6, 4))); ax.set_xlim(25, 120); ax.set_ylim(.55, 1.4); ax.set_yticks([.6, .8, 1, 1.2], ["0.6×", "0.8×", "1×", "1.2×"]); ax.set_xlabel("Tokens a second promised to each user")
    K.save(fig, "charts/pd-fleet-size.svg", "Source: labs/prefill-decode-split (machines of four H200, fitted to unsplit runs only) and InferenceX runs on B200, May and June 2026, grade B: engine versions differ between the two sides.", "Gain against speed: model and public test",
           "; ".join(f"model, {q['machines']} machines: {q['points'][1]['gain']:.2f} at 30 tokens a second, {q['points'][10]['gain']:.2f} at 75, {q['points'][15]['gain']:.2f} at 100" for q in rows) + "; public test: " + ", ".join(f"{q['gain']:.2f} at {q['speed']}" for q in pub))


def transfer():
    it = [("Llama 3.1 70B", 327680), ("MiniMax-M2.5", lab.KV), ("DeepSeek-V3", 70272)]
    assert int(float(M["llama-3.1-70b"]["kv_bytes_per_token"])) == it[0][1] and int(float(M["deepseek-v3"]["kv_bytes_per_token"])) == it[2][1]
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 3.7)); fig.subplots_adjust(top=.67, bottom=.18, left=.16, right=.96, wspace=.25)
    fig.text(.03, 1 - .32 / 3.7, "Moving the notes is quick on a good link, if the software uses it", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 3.7, "Time to send one conversation at 400 gigabits a second, computed", fontsize=10.5, color=C.INK2, va="center")
    for ax, n in zip(axs, (8000, 100000)):
        ax.set_title(f"{n:,} tokens", loc="left", fontsize=11, fontweight="bold"); v = [b * n / 50e9 * 1000 for _, b in it]
        for i, x in enumerate(v[::-1]):
            ax.barh(i, x, height=.56, color=C.NETWORK); ax.text(x + max(v) * .03, i, f"{x:.0f} ms", va="center", fontweight="bold", fontsize=10.5)
        ax.set_yticks(range(3), [q[0] for q in it[::-1]] if n == 8000 else ["", "", ""]); ax.set_xlim(0, max(v) * 1.25); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/pd-transfer.svg", "Source: bytes for each token from published configuration files (data/models.csv; MiniMax-M2.5 in the lab) × tokens ÷ 50 GB a second, December 2026.", "Transfer time for three models", "; ".join(f"{n}: {b * 8000 / 50e6:.0f} ms for 8,000 tokens, {b * 1e5 / 50e6:.0f} ms for 100,000" for n, b in it))


def evidence():
    CC.evidence("charts/pd-evidence.svg", "From 1.8 times the work to a fifth of it", "Work done against the same chips unsplit, on a scale that multiplies. Letter is the evidence grade. Red: worse.",
                [("", [("c28-bm-meta-405b-online", "Meta's simulator: 405B, strict speed limit"), ("c28-bm-ix-m3-b300-70", "InferenceX: MiniMax-M3 on B300, middle speed"), ("c28-bm-ix-m3-b200-70", "InferenceX: MiniMax-M3 on B200, middle speed"), ("c28-bm-ix-m25-long-49", "InferenceX: M2.5, 8,000-token prompts"), ("c28-bm-dyn-v41-gb200", "NVIDIA: agents, DeepSeek V4.1 Flash")]),
                 ("", [("c28-bm-meta-70b-offline", "Meta's simulator: 70B, no speed limit"), ("c28-bm-ix-m3-top", "InferenceX: MiniMax-M3, speed ignored"), ("c28-bm-ix-m3-b200-176", "InferenceX: MiniMax-M3 on B200, top speed"), ("c28-bm-dyn-qwen122-b200", "NVIDIA: agents, Qwen3.5"), ("c28-bm-ix-m25-short-50", "InferenceX: M2.5, 1,000-token prompts"), ("c28-bm-sglang-4a100", "University test: one layout, 32,000-token prompts")])],
                "Source: data/benchmarks.csv, May to December 2026. Measures differ; conditions are in the table on the page.", left=.45, log=True)


def adoption():
    CC.adoption("charts/pd-adoption.svg", "Thirteen months to an open engine, and never the default", "Months after Splitwise, the first full design, of 30 November 2023",
                [("h-splitwise23", "Paper (Splitwise)"), ("h-mooncake24", "Live service\n(Kimi)"), ("c28-ms-vllm-pd24", "vLLM, marked\nexperimental"), ("c28-ms-sglang-pd25", "SGLang"), ("c28-ms-sagemaker26", "Managed cloud\nfeature (AWS)")], "Source: data/milestones.csv: papers, tagged code and product pages, 2023 to 2026.")


if __name__ == "__main__":
    before_after(); animation(); timeline(); meta(); pair(); cliff(); sizes(); transfer(); evidence(); adoption()
