"""Pictures for the Baseten deep dive. Data: funding, milestones, benchmarks, gpu_prices; scores in data/calc/baseten_advantage.csv."""
import csv
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K
from timeline import column_timeline


def timeline():
    N, M, X = C.COMPUTE, C.MONEY, C.NETWORK
    column_timeline("svg/baseten-timeline.svg", "Seven years: a slow start, one pivot, then a race", "Blue: product. Orange: funding. Violet: acquisition.",
                    "Timeline from the founding in 2019 to the Series G in December 2026.",
                    [("bt-ms-02", "Founded in San Francisco by people who had met at Gumroad", X), ("bt-ms-03", "Closed beta of a tool for building machine-learning apps, with a drag-and-drop screen builder", N),
                     ("bt-ms-04", "Public beta and Series A", M), ("bt-ms-05", "Truss, its open-source packaging tool, appears", N), ("bt-ms-06", "Series B, $40M. The pitch is now inference", M),
                     ("bt-ms-08", "Self-hosted and, soon after, hybrid deployment", N), ("bt-ms-11", "Model APIs and training", N), ("bt-ms-13", "Cache-aware routing with NVIDIA Dynamo", N),
                     ("bt-ms-14", "Buys Parsed, for model training after release", X), ("bt-ms-15", "Series E, $300M at $5B, with NVIDIA", M), ("bt-ms-17", "Hires the Inferless team", X),
                     ("bt-ms-20", "Series F, $1.5B at $11B and $13B", M), ("bt-ms-22", "GPU code written by AI agents goes into production", N), ("bt-ms-23", "Buys Blaxel, for agent sandboxes", X),
                     ("bt-ms-27", "Series G, $3B at $26B and $30B", M)],
                    "Source: data/milestones.csv; company posts, SEC Form D and press releases, 2019 to December 2026.")


def valuation():
    ids = {"bt-fund-04": "E", "bt-fund-05": "E", "bt-fund-06": "E", "bt-fund-07": "C", "bt-fund-09": "D", "bt-fund-13": "D"}
    f = [r for r in K.rows("funding.csv") if r["funding_id"] in ids]
    f.sort(key=lambda r: r["date"])
    low = {"bt-fund-09": 11, "bt-fund-13": 26}
    fig, ax = K.figure("Valuation rose about 14-fold in fifteen months", "Headline valuation by round, billions of US dollars. Pre-money or post-money was never stated.", h=4.9, bottom=.25)
    for i, r in enumerate(f):
        v = float(r["valuation_usd_m"]) / 1000
        ax.bar(i, v, width=.5, color=C.MONEY)
        t = f"${v:g}B" if v >= 1 else f"${v * 1000:.0f}M"
        if r["funding_id"] in low:
            ax.plot([i - .25, i + .25], [low[r["funding_id"]]] * 2, color="white", lw=2)
            t = f"\\${low[r['funding_id']]}B and \\${v:g}B"
        ax.text(i, v + .7, t.replace("$", "\\$").replace("\\\\", "\\"), ha="center", fontweight="bold", fontsize=11)
    ax.set_xticks(range(len(f)), [f"{r['round']}\n{K.MONTH(r['date'])}\n\\${float(r['amount_usd_m']):,.0f}M raised" for r in f], fontsize=9.5)
    ax.set_ylim(0, 34); ax.set_yticks(range(0, 31, 10), [f"\\${v}B" if v else "0" for v in range(0, 31, 10)]); ax.grid(axis="x", visible=False)
    K.save(fig, "charts/baseten-valuation.svg", "Source: data/funding.csv. Series B to D values are press reports (grade E); E is a company post (C); F and G are company releases (D). White line: lower-priced tranche.",
           "Baseten valuation by funding round", "Valuation: about 200 million dollars in March 2024, 825 million, 2.15 billion, 5 billion, 11 and 13 billion, then 26 and 30 billion in December 2026.")


def stack():
    s = SVG(960, 516, "Baseten software stack by ownership", "Three zones. Private: control plane, engine tuning, speculation. Open source: engines, Dynamo, Truss. Rented: GPUs from more than 20 clouds.")
    s.heading("Baseten owns the middle: the engines are shared and the chips are rented", "Only parts that Baseten or a supplier has documented")
    s.box(28, 80, 904, 44, "Customers: apps, coding tools, health-care software, model labs", "", C.INK)
    zones = [(140, C.COMPUTE, "Private", "Baseten's own code", [("Capacity manager", "one pool across many clouds"), ("Tuned engine", "custom kernels and patches; some written by AI agents"), ("Speculation engine", "draft models trained on live traffic"), ("Router, Loops, Sandboxes", "model choice, training, agents")]),
             (258, C.INK2, "Open source", "anyone can use it", [("vLLM, SGLang, TensorRT-LLM", "the base engines, picked per model"), ("NVIDIA Dynamo", "cache-aware routing, prefill and decode split"), ("ModelOpt, Outlines", "4-bit formats, structured output"), ("Truss", "Baseten's own packaging tool, MIT licence")]),
             (376, C.MONEY, "Rented", "paid to others", [("20+ clouds, 100+ clusters", "company figure, December 2026"), ("AWS, Google, Nebius, Vultr", "named suppliers"), ("WhiteFiber", "1,392 B300 GPUs for 36 months"), ("ChronoScale", "about 4 MW for three years")])]
    for y, c, t, u, parts in zones:
        s.rect(28, y, 904, 106, C.TINT.get(c, C.PANEL), c)
        s.text(44, y + 46, t, 16, bold=True); s.text(44, y + 66, u, 12.5, C.INK2)
        for i, (a, b) in enumerate(parts):
            s.box(182 + i * 187, y + 12, 178, 82, a, b, c, size=13, body_size=12, fill="#ffffff")
    s.source("Source: Baseten engineering posts and docs, 2024 to 2026; WhiteFiber 10-Q (12 August 2026); ChronoScale 10-Q (14 October 2026).")
    s.save("svg/baseten-stack.svg")


def doors():
    s = SVG(960, 300, "Three ways to buy from Baseten", "Model APIs: pay per token on shared GPUs. Dedicated inference: pay per GPU minute for your own model. Self-hosted or hybrid: run it in your own cloud.")
    s.heading("Three doors into the same software", "Control rises from left to right, and so does the customer's own work")
    for i, (t, a, b, e) in enumerate([("Model APIs", "Popular open models on shared GPUs", "Pay per million tokens", "gpt-oss-120b: $0.10 in, $0.50 out"),
                                      ("Dedicated inference", "Your own or fine-tuned model on GPUs reserved for you", "Pay per GPU-minute", "H100 at $6.50 an hour, B300 at $15.00"),
                                      ("Self-hosted and hybrid", "Baseten's software in the customer's cloud, with overflow into Baseten's", "Contract price", "Price not published")]):
        x = 28 + i * 306
        s.rect(x, 80, 292, 168, C.TINT[C.COMPUTE] if i != 2 else C.PANEL, C.COMPUTE if i != 2 else C.INK2)
        s.text(x + 18, 108, t, 16, bold=True); y = s.text(x + 18, 132, a, 13, C.INK2, maxw=256)
        s.rect(x + 18, 176, 256, 56, "#ffffff", C.MONEY, 1.4, 6); s.text(x + 30, 199, b, 13.5, bold=True); s.text(x + 30, 218, e, 11.5, C.INK2, maxw=236)
    s.source("Source: Baseten pricing page and documentation, opened 29 December 2026.")
    s.save("svg/baseten-doors.svg")


def gpu_prices():
    p = K.rows("gpu_prices.csv")
    def get(prov, key):
        for r in p:
            if r["provider"].startswith(prov) and key in r["gpu"] and "spot" not in r["gpu"] and "Cluster" not in r["gpu"] and "MIG" not in r["gpu"] and "GB300" not in r["gpu"]:
                return float(r["usd_per_gpu_hour"])
    fig, ax = K.figure("Baseten lists above most rivals and at or below Fireworks", "US dollars per GPU-hour, on demand, list price on 29 December 2026", h=4.8, left=.09, right=.96, bottom=.2, top=.75)
    provs = [("Baseten", "D", C.MONEY, 130), ("Fireworks", "o", C.INK2, 60), ("Together", "s", C.INK2, 55), ("Modal", "^", C.INK2, 65), ("Lambda", "P", C.INK3, 60), ("Nebius", "X", C.INK3, 60), ("CoreWeave", "v", C.INK3, 65)]
    for yi, g in enumerate(["B300", "B200", "H100"]):
        vals = [get(n, g) for n, *_ in provs]
        ax.plot([min(vals), max(vals)], [yi, yi], color=C.GRID, lw=5, zorder=1, solid_capstyle="round")
        for (n, m, c, z), v in zip(provs, vals):
            dy = {"Nebius": -.1, "Lambda": .1}.get(n, 0) + ({"Fireworks": .16}.get(n, 0) if g == "B300" else 0)
            ax.scatter([v], [yi + dy], marker=m, s=z, color=c, edgecolors="white", linewidths=1.2, zorder=4 if n == "Baseten" else 3)
            if n == "Baseten":
                ax.text(v, yi - .34, f"\\${v:.2f}", ha="center", fontweight="bold", fontsize=11)
    ax.scatter([4.52], [0], marker="|", s=420, color=C.MONEY, linewidths=3); ax.text(4.52, -.34, "\\$4.52, WhiteFiber to Baseten,\n3-year order (derived)", ha="center", va="center", fontsize=9.5, color=C.INK2)
    ax.set_yticks(range(3), ["B300", "B200", "H100"], fontweight="bold"); ax.set_ylim(-.62, 2.45); ax.set_xlim(2.4, 20); ax.xaxis.set_major_formatter(lambda v, _: f"\\${v:.0f}"); ax.grid(axis="y", visible=False)
    h = [K.plt.Line2D([], [], marker=m, color=c, ls="", ms=8, label=n) for n, m, c, _ in provs]
    fig.legend(handles=h, loc="upper left", bbox_to_anchor=(.02, .845), ncols=7, fontsize=9.5, handletextpad=.2, columnspacing=1.2)
    K.save(fig, "charts/baseten-gpu-prices.svg", "Source: data/gpu_prices.csv, provider price pages. Lambda, Nebius and CoreWeave rent bare machines; the others include serving software. Derived rate: $165.2M ÷ (1,392 GPUs × 36 months).",
           "GPU-hour list prices across seven providers", "Baseten charges 6.50 for H100, 9.98 for B200 and 15.00 for B300. Modal, Together, Lambda and Nebius are lower. Fireworks is higher or equal. CoreWeave is highest.")


def ranks():
    r = {q["benchmark_id"]: q for q in K.rows("benchmarks.csv")}
    items = [("GLM-5.3, Fast tier", 1, 27, "bt-bm-06"), ("DeepSeek V4.1 Flash 1214, Fast tier", 4, 28, "bt-bm-01"), ("GLM-5.4", 14, 18, "bt-bm-04"), ("Kimi K3.1 Pro", 15, 23, "bt-bm-05"), ("DeepSeek V4.1 Flash 1214, standard", 18, 28, "bt-bm-02")]
    assert all(i[3] in r for i in items)
    fig, ax = K.figure("Baseten leads on some models and trails on others", "Rank among measured providers on 29 December 2026. Left is fastest.", h=4.4, left=.34, bottom=.2, right=.93)
    for i, (n, k, tot, _) in enumerate(items[::-1]):
        ax.scatter(range(1, tot + 1), [i] * tot, s=26, color=C.GRID, zorder=2); ax.scatter([k], [i], s=150, color=C.COMPUTE, edgecolors="white", linewidths=1.5, zorder=3)
        ax.text(k, i + .27, f"{k} of {tot}", ha="center", fontweight="bold", fontsize=10.5)
    ax.set_yticks(range(5), [q[0] for q in items[::-1]]); ax.set_xticks([1, 10, 20, 28], ["1st", "10th", "20th", "28th"]); ax.grid(False); ax.set_ylim(-.5, 4.6); ax.set_xlim(-.4, 29); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/baseten-ranks.svg", "Source: Artificial Analysis provider pages, methodology 3.0; ranks are our count. GLM-5.3 is ranked on seconds to the first answer token, the others on minutes per benchmark task. Chips and precision mostly not disclosed.",
           "Baseten rank by model on an independent benchmark", "Baseten ranks 1 of 27 on GLM-5.3 Fast, 4 of 28 on DeepSeek V4.1 Flash Fast, 14 of 18 on GLM-5.4, 15 of 23 on Kimi K3.1 Pro and 18 of 28 on DeepSeek standard.")


def zed():
    fig, axs = K.plt.subplots(1, 3, figsize=(9.6, 3.7)); fig.subplots_adjust(top=.68, bottom=.2, left=.05, right=.97, wspace=.3)
    fig.text(.03, 1 - .32 / 3.7, "Zed moved provider: a faster answer and more work per machine", fontsize=14.5, fontweight="bold", va="center")
    fig.text(.03, 1 - .62 / 3.7, "Edit Prediction launch, February 2025. Previous provider = 100. Absolute figures were not published.", fontsize=10.5, color=C.INK2, va="center")
    for ax, (t, a, b, c, lab) in zip(axs, [("Slowest-tenth latency", 100, 55, C.WAIT, "45% lower"), ("Throughput", 100, 360, C.COMPUTE, "3.6 times"), ("GPUs for the same traffic", 100, 100 / 3.6, C.MONEY, "(derived)")]):
        ax.bar([0], [a], width=.5, color=C.PANEL, edgecolor=C.INK3, lw=1.2); ax.bar([1], [b], width=.5, color=c); ax.set_title(t, loc="left", fontsize=11.5, fontweight="bold")
        ax.text(0, a + 8, "100", ha="center", fontweight="bold"); ax.text(1, b + 8, f"{b:.0f}\n{lab}", ha="center", fontweight="bold", fontsize=10.5, va="bottom")
        ax.set_xticks([0, 1], ["Before", "Baseten"]); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.set_ylim(0, 470 if b > 200 else 150); ax.set_xlim(-.5, 1.6)
    K.save(fig, "charts/baseten-zed.svg", "Source: Baseten customer story, 25 July 2025 (company claim); Zed blog, 13 February 2025, confirms targets were met. GPU figure is our arithmetic, assuming steady load.",
           "Zed before and after", "Latency for the slowest tenth fell 45 percent, throughput rose 3.6 times, and the same traffic would need about 28 percent of the GPUs.")


def advantage():
    with (K.ROOT / "data/calc/baseten_advantage.csv").open() as f:
        a = list(csv.DictReader(f))
    fig, ax = K.figure("Strong on money and customers, weaker on what a rival could not copy", "Advantage test, 0 to 5. Scores are this repo's judgment from public evidence.", h=4.9, left=.33, bottom=.12, right=.95)
    a.sort(key=lambda r: float(r["score"]))
    for i, r in enumerate(a):
        v = float(r["score"]); ax.barh(i, v, height=.5, color=C.INK2 if v >= 3 else C.WAIT); ax.text(v + .07, i, f"{v:g}", va="center", fontweight="bold")
    ax.axvline(3, color=C.INK2, lw=1.5, ls=(0, (6, 4))); ax.text(3.06, -.72, "3 = clear, but copyable", fontsize=9.5, color=C.INK2, va="center")
    ax.set_yticks(range(len(a)), [r["factor"] for r in a]); ax.set_xlim(0, 5); ax.set_ylim(-1, len(a) - .4); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/baseten-advantage.svg", "Source: data/calc/baseten_advantage.csv, 29 December 2026.", "Advantage scores for Baseten",
           "; ".join(f"{r['factor']} {r['score']}" for r in reversed(a)))


if __name__ == "__main__":
    timeline(); valuation(); stack(); doors(); gpu_prices(); ranks(); zed(); advantage()
