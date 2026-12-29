"""Pictures for page 2.0. Dates from data/milestones.csv, gains from data/benchmarks.csv (rows h-bm-*)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG, width, wrap
import chartkit as K
from timeline import column_timeline

ERAS = [("1", "Generic model servers", "2016 to 2019", "Chips idle between small requests", "Group requests; compile the model", "Neural Magic, OctoML, Deci, Groq"),
        ("2", "Transformers get big", "2019 to 2022", "Arithmetic, and models too big for one chip", "Hand-written kernels; split the model", "Modal, fal"),
        ("3", "Batch by the token", "2022 to 2023", "Finished requests hold seats; memory is wasted", "Continuous batching; paged cache", "Together, Fireworks, FriendliAI"),
        ("4", "Stop repeating work", "Late 2023 to 2024", "The same prompt computed again and again", "Prefix caching; prefill apart from decode", "Tensormesh and RadixArk, later"),
        ("5", "Expert models on racks", "Late 2024 to 2025", "Memory speed, and the links between chips", "Design the model and the server together", "Dynamo and llm-d, inside big firms"),
        ("6", "Agents", "2026", "Very long repeated input; engineers' time", "Cache first; kernels written by AI", "Inferact, RadixArk launch")]


def eras():
    s = SVG(960, 562, "Six eras of inference", "; ".join(f"{t} ({y}): bottleneck {b}; winning idea {w}; companies {c}" for _, t, y, b, w, c in ERAS))
    s.heading("Six eras: each winning idea moved the bottleneck somewhere else", "Dates mark when an idea took over, not when it was first written down")
    for x, t in ((72, "Era"), (292, "What held it back"), (510, "The idea that won"), (734, "Companies it created or shaped")):
        s.text(x, 90, t, 12.5, C.INK2, bold=True)
    for i, (n, t, y, b, w, c) in enumerate(ERAS):
        yy = 100 + i * 70
        s.rect(28, yy, 904, 62, C.PANEL, C.GRID, 1.2); s.circle(48, yy + 31, 13, C.INK); s.text(48, yy + 36, n, 13.5, "#ffffff", True, "middle")
        s.text(72, yy + 27, t, 14, bold=True, maxw=212); s.text(72, yy + 46, y, 12, C.INK2)
        for x, q, mw in ((292, b, 204), (510, w, 210), (734, c, 190)):
            l = wrap(q, 12.5, mw); s.text(x, yy + 36 - (len(l) - 1) * 8, q, 12.5, C.INK if x == 510 else C.INK2, bold=x == 510 and False, maxw=mw)
    s.source("Source: data/milestones.csv and data/companies.csv, December 2026. The division into eras is this repo's judgment.")
    s.save("svg/history-eras.svg")


LANES = [("Batching", C.COMPUTE, [("h-batchmaker18", "BatchMaker"), ("h-orca22", "Orca"), ("h-tgi22", "TGI"), ("h-sarathi23", "Sarathi chunks")]),
         ("Cache", C.MEMORY, [("PAGED", "PagedAttention"), ("h-radixattention23", "RadixAttention"), ("h-gcache24", "First cache price"), ("h-mooncake24", "Mooncake")]),
         ("Attention", C.MEMORY, [("h-mqa19", "Multi-query"), ("h-gqa23", "Grouped-query"), ("h-mla24", "Latent (MLA)"), ("h-dsa25", "Sparse (DSA)"), ("h-kimik3-26", "Mostly linear")]),
         ("Kernels", C.COMPUTE, [("h-fastertransformer19", "FasterTransf."), ("h-tritonlang21", "Triton"), ("h-flashattention22", "FlashAttention"), ("h-torchcompile23", "torch.compile"), ("h-flashattention3-24", "FlashAtt. 3"), ("h-alphaevolve25", "AlphaEvolve"), ("vllm-m36", "GPT-Ada")]),
         ("Numbers", C.COMPUTE, [("h-h100fp8-22", "FP8 chips"), ("h-gptq22", "GPTQ 4-bit"), ("h-awq23", "AWQ"), ("h-nvfp4-25", "NVFP4"), ("h-k2think25", "Trained in 4-bit")]),
         ("Guessing", C.DRAFT, [("BLOCK", "Guess and check"), ("EXACT", "Exact rule"), ("EAGLE", "EAGLE"), ("MTP", "Built in (V3)"), ("DFLASH", "Whole blocks")]),
         ("Splitting", C.NETWORK, [("h-gshard20", "GShard experts"), ("h-pope22", "Google PaLM"), ("h-splitwise23", "Splitwise"), ("h-dsinfra25", "DeepSeek design"), ("h-llmd25", "Dynamo, llm-d")])]
ALIAS = {}


def tree():
    ms = K.rows("milestones.csv"); by = {m["milestone_id"]: m for m in ms}
    def find(key):
        if key in by:
            return by[key]
        pat = {"PAGED": "PagedAttention", "BLOCK": "Blockwise parallel decoding", "EXACT": "2211.17192", "EAGLE": "2401.15077", "MTP": "DeepSeek-V3", "DFLASH": "2602.06036"}[key]
        z = [m for m in ms if pat in m["event"] or pat in m["source_url"]]; assert z, key
        return sorted(z, key=lambda m: m["date"])[0]
    num = lambda d: (lambda p: int(p[0]) + (int(p[1]) - 1) / 12 + (int(p[2]) / 365 if len(p) > 2 else 0) if len(p) > 1 else int(p[0]))(d.split("-"))
    X0, X1 = 112, 846; xs = lambda y: X0 + (y - 2018) / 9 * (X1 - X0)
    y = 104; geo = []; pos = {}
    for name, c, items in LANES:
        rows = []; placed = []
        for key, lab in items:
            m = find(key); x = xs(num(m["date"])); w = width(lab, 11.2, True) + 14
            r = next((i for i, e in enumerate(rows) if e < x), None)
            if r is None:
                rows.append(0); r = len(rows) - 1
            rows[r] = x + w + 5; placed.append((key, lab, m["date"][:4], x, r, w))
        h = len(rows) * 34 + 12; geo.append((name, c, y, h, placed)); y += h + 6
    s = SVG(960, y + 48, "Family tree of inference techniques, 2018 to 2026", "; ".join(f"{n}: " + ", ".join(f"{l} ({d})" for _, l, d, *_ in p) for n, _, _, _, p in geo))
    s.heading("Seven families grew side by side, and met in 2025", "Left edge of each box is the date of the first public version. Dashed lines: one family borrowing from another.")
    for yr in range(2018, 2027):
        s.text(xs(yr), 92, str(yr), 12, C.INK2, anchor="start"); s.line(xs(yr), 98, xs(yr), y - 4, C.GRID, 1)
    for name, c, yy, h, placed in geo:
        s.rect(20, yy, 920, h, "none", C.GRID, 1); s.text(30, yy + h / 2 + 5, name, 13, bold=True)
        pos |= {key: (x, yy + 8 + r * 34, w) for key, _, _, x, r, w in placed}
    for a, b in [("h-orca22", "PAGED"), ("h-radixattention23", "h-gcache24"), ("h-mla24", "h-dsinfra25"), ("h-splitwise23", "h-dsinfra25"), ("MTP", "h-dsinfra25")]:
        (xa, ya, wa), (xb, yb, wb) = pos[a], pos[b]
        if ya == yb:
            s.line(xa + wa, ya + 13, xb - 1, yb + 13, C.INK2, 1.3, "4 3", True)
        elif yb > ya:
            s.path(f"M{xa + wa * .5:.0f},{ya + 26} C{xa + wa * .5:.0f},{(ya + yb) / 2 + 20:.0f} {xb + 14:.0f},{(ya + yb) / 2:.0f} {xb + 14:.0f},{yb - 1}", C.INK2, 1.3, "4 3", True)
        else:
            s.path(f"M{xa + wa},{ya + 13} L{xb + 22:.0f},{ya + 13} L{xb + 22:.0f},{yb + 28}", C.INK2, 1.3, "4 3", True)
    for name, c, yy, h, placed in geo:                       # boxes last, so that no line crosses a label
        for key, lab, d, x, r, w in placed:
            by_ = yy + 8 + r * 34
            s.rect(x, by_, w, 26, C.TINT[c], c, 1.4, 5); s.text(x + w / 2, by_ + 17.5, lab, 11.2, bold=True, anchor="middle")
    s.source("Source: data/milestones.csv: first arXiv versions, tagged releases and launch posts. Triton here is the kernel language, not NVIDIA's server of the same name.")
    s.save("svg/history-family-tree.svg")


def when():
    G, P, M, B = C.GOOD, C.COMPUTE, C.MONEY, C.BAD
    column_timeline("svg/history-timeline.svg", "Ten years in 24 dates", "Blue: technical step. Green: adoption. Red: dropped or admitted. Orange: money. Violet: deal between companies.", "Timeline of 24 events from TensorFlow Serving in 2016 to AI-written kernels in December 2026.",
                    [("h-tfserving16", "Google opens TensorFlow Serving", G), ("h-batchmaker18", "BatchMaker: requests join and leave a running batch", P), ("h-mqa19", "Multi-query attention shrinks the cache", P), ("h-gpt3api20", "OpenAI sells GPT-3 through an API", M),
                     ("h-flashattention22", "FlashAttention moves less data", P), ("h-orca22", "Orca schedules one token at a time", P), ("h-tgi22", "Hugging Face ships it in open source", G), ("h-llamacpp23", "llama.cpp runs Llama on a laptop", G),
                     ("h-splitwise23", "Splitwise: read and write on separate machines", P), ("h-radixattention23", "SGLang reuses shared openings by itself", P), ("h-mla24", "DeepSeek's latent attention", P), ("h-gcache24", "Google prices cached tokens", M),
                     ("h-mooncake24", "Moonshot describes a cache-centered service", G), ("h-octoai24", "NVIDIA buys OctoAI", C.NETWORK), ("h-r1-25", "DeepSeek-R1: long reasoning goes open", G), ("h-dsinfra25", "DeepSeek publishes its serving design", G),
                     ("h-dynamo25", "NVIDIA moves up to the cluster with Dynamo", G), ("h-alphaevolve25", "AlphaEvolve: AI improves a kernel", P), ("h-dsa25", "Sparse attention halves DeepSeek's price", M), ("h-tgimaint25", "Hugging Face stops developing TGI", B),
                     ("h-groqnvidia25", "NVIDIA licenses Groq's technology", C.NETWORK), ("h-agentcross26", "Agents send more tokens than people", G), ("h-trtremoved26", "TensorRT-LLM drops its compiler", B), ("vllm-m36", "Kernels written by GPT-Ada, in preview", P)],
                    "Source: data/milestones.csv; each date has a primary source.")


def gains():
    b = K.bench
    fig, axs = K.plt.subplots(1, 3, figsize=(9.6, 5.0)); fig.subplots_adjust(top=.69, bottom=.2, left=.06, right=.97, wspace=.32)
    fig.text(.03, 1 - .32 / 5, "Three separate tests: software, hardware and model design each cut costs", fontsize=14.5, fontweight="bold", va="center")
    fig.text(.03, 1 - .62 / 5, "Different models, dates and units. Do not multiply them.", fontsize=10.5, color=C.INK2, va="center")
    ax = axs[0]; ax.set_title("Software\nsame chip, newer code", loc="left", fontsize=11, fontweight="bold")
    l2 = [b(f"h-bm-sw-l2-h100-v{v}") for v in ("40", "41", "50")]; gb = [b(f"h-bm-sw-r1-gb200-server-v{v}") for v in ("51", "60", "61")]; h2 = [b("h-bm-sw-r1-h200-sgl-oct25"), b("h-bm-sw-r1-h200-sgl-dec26")]
    for x, v, m, n, dy in [([0, 5, 12], gb, "s", "GB200, new", .0), ([0, 5, 12], l2, "o", "H100", .06), ([0, 14], h2, "^", "H200, mature", -.12)]:
        r = [q / v[0] for q in v]; ax.plot(x, r, color=C.COMPUTE, marker=m, ms=8, mec="white", mew=1.3, ls="-" if m != "^" else (0, (4, 3))); ax.text(x[-1] + .6, r[-1] + dy, f"{r[-1]:.2f}×\n{n}", va="center", fontsize=9.5)
    ax.set_xlim(-.5, 21); ax.set_ylim(.8, 3.05); ax.set_xticks([0, 6, 12], ["0", "6", "12 months"]); ax.set_yticks([1, 2, 3], ["1×", "2×", "3×"])
    ax = axs[1]; ax.set_title("Hardware\nsame code, newer chip", loc="left", fontsize=11, fontweight="bold")
    hw = [b(f"h-bm-hw-l33-{c}-ix") for c in ("h100", "h200", "b200")]; wt = [b(f"h-bm-hw-l2-{c}-v50") / w for c, w in (("h100", 700), ("h200", 700), ("b200", 1000))]
    for i in range(3):
        for off, v, c in ((-.19, hw, C.COMPUTE), (.19, wt, C.TINT[C.COMPUTE])):
            r = v[i] / v[0]; ax.bar(i + off, r, width=.35, color=c, edgecolor=C.COMPUTE, lw=1); ax.text(i + (off if i else 0), r + .05, f"{r:.1f}×" if i or off < 0 else "", ha="center", fontsize=9.2, fontweight="bold")
    ax.set_xticks(range(3), ["H100", "H200", "B200"]); ax.set_yticks([]); ax.set_ylim(0, 3.6); ax.grid(False); ax.spines["left"].set_visible(False); ax.text(-.4, 3.4, "dark: per chip\npale: per watt, other test", fontsize=9.3, color=C.INK2, va="center")
    ax = axs[2]; ax.set_title("Model design\nsame chip, new attention", loc="left", fontsize=11, fontweight="bold")
    d = [(k, b(f"h-bm-md-dsa-decode-{k}", "gain_x")) for k in ("32k", "128k")]
    for i, (k, v) in enumerate(d):
        ax.bar(i, v, width=.5, color=C.MEMORY); ax.text(i, v + .15, f"{v:.1f}×\ncheaper", ha="center", fontsize=10, fontweight="bold")
    ax.set_xticks([0, 1], ["at 32,000\ntokens", "at 128,000\ntokens"]); ax.set_yticks([]); ax.set_ylim(0, 11); ax.set_xlim(-.6, 1.6); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/history-gains.svg", "Source: software, MLPerf (Llama 2 70B on H100, 2024 to 2025; DeepSeek-R1 on GB200, 2025 to 2026) and InferenceX (R1 on H200). Hardware, InferenceX, October 2025, Llama 3.3 70B; per watt from MLPerf 5.0. Model design, DeepSeek, September 2025, company test read from a chart.",
           "Gains from software, hardware and model design in three separate tests", f"Software: H100 {l2[-1] / l2[0]:.2f} times in 12 months, GB200 {gb[-1] / gb[0]:.2f} times in 12 months, H200 {h2[-1] / h2[0]:.2f} times in 14 months. Hardware: H200 {hw[1] / hw[0]:.2f} and B200 {hw[2] / hw[0]:.2f} times an H100 per chip, {wt[2] / wt[0]:.2f} per watt. Model design: writing {d[0][1]} times cheaper at 32,000 tokens and {d[1][1]} times at 128,000.")


def agents():
    w = {q["workload_id"]: float(q["value"]) for q in K.rows("workloads.csv") if q["workload_id"] in ("wl-159", "wl-160", "wl-161", "wl-162")}
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 3.9)); fig.subplots_adjust(top=.66, bottom=.2, left=.07, right=.97, wspace=.16)
    fig.text(.03, 1 - .32 / 3.9, "In eleven months agents took over the traffic, and most input became reused", fontsize=14.5, fontweight="bold", va="center")
    fig.text(.03, 1 - .62 / 3.9, "One marketplace: OpenRouter, December 2025 and November 2026", fontsize=10.5, color=C.INK2, va="center")
    for ax, a, b, t, c in [(axs[0], "wl-160", "wl-159", "Tokens sent by agents", C.COMPUTE), (axs[1], "wl-161", "wl-162", "Paid input that came from a cache", C.MEMORY)]:
        for i, k in enumerate((a, b)):
            ax.barh(1 - i, w[k], height=.5, color=c); ax.barh(1 - i, 100 - w[k], left=w[k], height=.5, color=C.PANEL); ax.text(w[k] + 1.5 if w[k] < 60 else w[k] - 2, 1 - i, f"{w[k]:.0f}%", va="center", ha="left" if w[k] < 60 else "right", fontweight="bold", color=C.INK if w[k] < 60 else "white")
        ax.set_yticks([1, 0], ["2025", "2026"]); ax.set_xticks([]); ax.grid(False); ax.set_xlim(0, 100); ax.set_title(t, loc="left", fontsize=11, fontweight="bold"); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/history-agents.svg", "Source: OpenRouter, State of AI 2026 (December 2026), in data/workloads.csv. Its own classifier decides what counts as an agent. One marketplace is not the whole market.", "Share of agent tokens and of cached input", f"Agents: {w['wl-160']:.0f} to {w['wl-159']:.0f} percent of tokens. Cached share of paid input: {w['wl-161']:.0f} to {w['wl-162']:.0f} percent.")


def cache_price():
    ms = {m["milestone_id"]: m for m in K.rows("milestones.csv")}
    it = [("h-gcache24", "Google", "announces a price;\nyou pay for storage", 1), ("h-kimicache24", "Moonshot", "public beta;\nyou pay for storage", -1), ("h-dscache24", "DeepSeek", "automatic, no storage\nfee, 90% off", 1), ("h-ancache24", "Anthropic", "beta; you mark the\ntext, 90% off", -1), ("h-oacache24", "OpenAI", "automatic,\n50% off", 1)]
    import datetime as dt
    d0 = dt.date(2024, 5, 1); x = lambda k: (dt.date.fromisoformat(ms[k]["date"]) - d0).days
    fig, ax = K.figure("Five sellers priced cached tokens within twenty weeks", "2024. The systems idea became a line on the price list.", h=4.1, left=.04, right=.97, bottom=.15, top=.8)
    ax.axhline(0, color=C.INK3, lw=3)
    for k, n, t, up in it:
        ax.plot([x(k)] * 2, [0, .28 * up], color=C.INK3, lw=1.2); ax.plot([x(k)], [0], "o", ms=13, color=C.MONEY, mec="white", mew=2)
        d = dt.date.fromisoformat(ms[k]["date"]); ax.text(x(k), .36 * up, f"{n}, {d.day} {d:%B}\n{t}" if up > 0 else f"{n}, {d.day} {d:%B}\n{t}", ha="center", va="bottom" if up > 0 else "top", fontsize=10.5)
    ax.set_xlim(-14, 175); ax.set_ylim(-1.15, 1.15); ax.axis("off")
    K.save(fig, "charts/history-cache-price.svg", "Source: data/milestones.csv: company posts and release notes, 2024. Google's price is from a same-day press post (grade E); its service opened on 27 June.", "Order in which sellers priced cached tokens", "; ".join(f"{n}: {ms[k]['date']}" for k, n, *_ in it))


LAG = [("Shared keys (grouped-query attention)", "h-mqa19", "h-mistral7b-23", "Mistral 7B"), ("Reading apart from writing", "h-splitwise23", "h-dynamo25", "NVIDIA Dynamo"), ("Exact guessing ahead", "ms-sd-lev22", "ms-sd-hf23", "Transformers"),
       ("Automatic prefix reuse", "h-radixattention23", "vllm-m09", "vLLM 0.4.0"), ("Continuous batching", "h-orca22", "h-tgi22", "TGI"), ("Load-aware guessing", "ms-sd-dspark26", "V28", "vLLM 0.28.0")]


def lag():
    import datetime as dt
    ms = {m["milestone_id"]: m["date"] for m in K.rows("milestones.csv")} | {"V28": "2026-08-26"}      # vLLM 0.28.0 on PyPI, see data/calc/vllm_releases.csv
    assert any(r["version"].startswith("0.28.0") and r["date"].startswith("2026-08-26") for r in __import__("csv").DictReader((K.ROOT / "data/calc/vllm_releases.csv").open()))
    v = [(n, (dt.date.fromisoformat(ms[b]) - dt.date.fromisoformat(ms[a])).days / 30.44, w) for n, a, b, w in LAG]; v.sort(key=lambda q: -q[1])
    fig, ax = K.figure("Engine-only ideas reach open code in months; model and rack ideas take years", "Months from the first paper to the first widely used open version", h=4.7, left=.36, bottom=.19, right=.93)
    for i, (n, x, w) in enumerate(v[::-1]):
        ax.barh(i, x, height=.55, color=C.INK2); ax.text(x + .6, i, f"{x:.0f}, {w}", va="center", fontweight="bold", fontsize=10.5)
    ax.set_yticks(range(len(v)), [q[0] for q in v[::-1]]); ax.set_xlim(0, 60); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/history-lag.svg", "Source: data/milestones.csv: first arXiv version or conference date, then the first tagged release or launch. Which open version counts as widely used is this repo's judgment.",
           "Months from paper to open code for six ideas", "; ".join(f"{n}: {x:.0f} months, {w}" for n, x, w in v))


DEAD = [("Smarter fixed batches", "FasterTransformer, TurboTransformers", "Continuous batching removed the problem"), ("Compiler only", "TensorRT engines, OctoML", "Hand-written kernels plus PyTorch"), ("Sparse models on processors", "Neural Magic DeepSparse", "GPUs with vLLM; tools ended June 2025"), ("Swapping a paused request", "vLLM's first engine", "Computing it again is simpler"),
        ("Medusa heads", "vLLM, TensorRT-LLM", "Better guessers; removed October 2026"), ("Text Generation Inference", "Hugging Face", "vLLM and SGLang; stopped December 2025"), ("8-bit as a speed trick", "LLM.int8(), 2022", "It saved memory, not time, until chips had 8-bit units"), ("Window-only attention", "Mistral 7B, first version", "Full attention came back in version 0.2")]


def dead():
    s = SVG(960, 400, "Eight ideas that lost", "; ".join(f"{a} ({b}): {c}" for a, b, c in DEAD))
    s.heading("Eight ideas that lost, and what beat them", "Most were good ideas for the bottleneck of their day")
    for i, (a, b, c) in enumerate(DEAD):
        x, y = 28 + (i % 4) * 228, 80 + (i // 4) * 144
        s.rect(x, y, 218, 134, C.PANEL, C.INK3, 1.3, dash="5 4"); s.text(x + 12, y + 24, a, 13.2, bold=True, maxw=196); n = len(wrap(a, 13.2, 196, True))
        s.text(x + 12, y + 24 + n * 17, b, 11.8, C.INK2, maxw=196); s.text(x + 12, y + 88, c, 12.3, maxw=194)
    s.source("Source: project files, release notes and papers listed in data/milestones.csv; evidence for each is in the table on the page. December 2026.")
    s.save("svg/history-dead-ends.svg")


if __name__ == "__main__":
    eras(); tree(); when(); gains(); agents(); cache_price(); lag(); dead()
