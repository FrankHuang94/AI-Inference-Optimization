"""Pictures for page 4.1, Market map and twelve category briefs. Data: companies, prices; data/calc/market_margins.csv, lab_engines.csv, chip_software.csv, openrouter_sellers_per_model.csv."""
import sys
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
from company_kit import calc
from svgkit import SVG, wrap

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD
GROUPS = [("inference_cloud", "1. Inference clouds"), ("serverless_platform", "2. Serverless platforms"), ("media_inference", "3. Media inference"), ("engine_company", "4. Engine companies"), ("cache_memory_software", "5. Cache and memory"), ("compiler_optimization", "6. Compilers"),
          ("routing_orchestration", "7. Routing"), ("model_compression", "8. Compression"), ("large_cloud", "9. Large clouds"), ("ai_lab", "10. AI labs"), ("local_edge", "11. Local software"), ("chip_maker", "12. Chip makers")]
STATE = {"independent": "alone", "public": "alone", "subsidiary": "part", "acquisition_pending": "part", "acquired": "sold", "license_and_hire": "sold", "closed": "closed"}


def counts():
    t = defaultdict(Counter)
    for c in K.rows("companies.csv"):
        t[c["group"]][STATE[c["status"]]] += 1; t[c["group"]]["all"] += 1
    return t


def market_map():
    t = counts(); name = dict(GROUPS)
    rows = [("What the user meets", C.INK, [("ai_lab", "OpenAI, Anthropic, Google, DeepSeek"), ("media_inference", "fal, Runware, Runway, ElevenLabs"), ("local_edge", "Ollama, LM Studio, Argmax")]),
            ("Who picks the seller", X, [("routing_orchestration", "OpenRouter, LiteLLM, Hugging Face, LangChain, Anyscale")]),
            ("Who runs the model", M, [("inference_cloud", "Baseten, Fireworks, Together, DeepInfra"), ("serverless_platform", "Modal, Runpod, E2B, Daytona"), ("large_cloud", "AWS, Google Cloud, Microsoft, Alibaba")]),
            ("Software that makes it faster", N, [("engine_company", "Inferact, RadixArk, Red Hat"), ("cache_memory_software", "Tensormesh, VAST, WEKA"), ("model_compression", "Multiverse, Nota, Unsloth"), ("compiler_optimization", "Gimlet, Wafer, Luminal")]),
            ("What it runs on", C.MEMORY, [("chip_maker", "NVIDIA, AMD, Google, Huawei, Cerebras, Qualcomm")])]
    h = 88; s = SVG(960, 84 + len(rows) * (h + 12) + 32, "Twelve kinds of company between a user and a chip", "; ".join(f"{lab}: " + ", ".join(f"{name[g]} ({t[g]['alone']} of {t[g]['all']} stand alone)" for g, _ in b) for lab, _, b in rows)); s.heading("Twelve kinds of company between a user and a chip", "Counts: companies in our database that stand alone today, out of all that we found.")
    for i, (lab, c, b) in enumerate(rows):
        y = 80 + i * (h + 12); s.text(28, y + h / 2 - (len(wrap(lab, 13.5, 130, True)) - 1) * 9 + 4, lab, 13.5, bold=True, maxw=130); w = (764 - 10 * (len(b) - 1)) / len(b)
        for k, (g, ex) in enumerate(b):
            x = 168 + k * (w + 10); s.rect(x, y, w, h, C.TINT.get(c, C.PANEL), c); s.text(x + 12, y + 23, name[g], 13.5, bold=True, maxw=w - 20); s.text(x + 12, y + 42, f"{t[g]['alone']} of {t[g]['all']} stand alone", 11.5, C.INK2); s.text(x + 12, y + 60, ex, 11.5, C.INK2, maxw=w - 20)
    s.source("Source: data/companies.csv, 30 December 2026. Rows from the user at the top to the chip at the bottom; the place of each group is our reading."); s.save("svg/market-map.svg")


def glance():
    r = [("1. Inference clouds", "Answers of open models", "Token, or GPU-hour", "Speed, tuning, contracts", 3), ("2. Serverless platforms", "A place for one's own code", "Second", "Code written around it", 3), ("3. Media inference", "Pictures, clips, sound", "Piece or second", "New models first", 3), ("4. Engine companies", "Care for a free engine", "Contract, GPU-year", "The people who write it", 2), ("5. Cache and memory", "A shelf for a model's notes", "Quote; terabyte", "Correct answers from a shared store", 2), ("6. Compilers", "Speed on a given chip", "Contract, tokens", "Chips without good software", 2),
         ("7. Routing", "One door to many sellers", "5% of spending, or seats", "Records and rules", 3), ("8. Compression", "Smaller models", "Licence, GPU-hour, tokens".replace("Licence", "License"), "Odd chips, defense, cars", 3), ("9. Large clouds", "The same, on the old bill", "Token", "Contract, data, region", 1), ("10. AI labs", "Their own models", "Token, subscription", "The model itself", 1), ("11. Local software", "Mostly nothing", "Free; a cloud behind it", "Privacy, habit", 3), ("12. Chip makers", "Chips; software is a gift", "Chip, rack, tokens", "Software that others build on", 1)]
    h = 40; s = SVG(960, 116 + len(r) * h + 40, "What each kind sells, and how easily it is replaced", "; ".join(f"{a}: {b}, paid by {c}, held by {d}, risk {['', 'low', 'middle', 'high'][e]}" for a, b, c, d, e in r)); s.heading("What each kind sells, and how easily it is replaced", "Dots: risk that the product becomes the same from every seller. 1 low, 2 middle, 3 high. Our reading.")
    for x, t in ((40, "Category"), (232, "What customers buy"), (438, "Unit of price"), (632, "What keeps a customer"), (872, "Risk")):
        s.text(x, 100, t, 12.5, C.INK2, bold=True)
    for i, (a, b, c, d, e) in enumerate(r):
        y = 110 + i * h
        if i % 2 == 0:
            s.rect(28, y, 904, h, C.PANEL, r=4)
        s.text(40, y + 25, a, 13, bold=True); s.text(232, y + 25, b, 12.5); s.text(438, y + 25, c, 12.5); s.text(632, y + 25, d, 12.5)
        for k in range(3):
            s.circle(878 + k * 17, y + 20, 5.5, B if k < e else C.GRID)
    s.source("Source: the twelve briefs on this page and data/companies.csv, December 2026; the last column is this repo's judgment."); s.save("svg/market-glance.svg")


def spread():
    q = calc("openrouter_sellers_per_model.csv"); lab = {"deepseek-v4.1-flash-1214": "DeepSeek V4.1 Flash 1214", "deepseek-v4.1-flash-1017": "DeepSeek V4.1 Flash 1017", "glm-5.3-flash": "GLM-5.3-Flash", "kimi-k3.1-pro": "Kimi K3.1 Pro", "glm-5.3": "GLM-5.3", "glm-5.4": "GLM-5.4", "qwen3.8-27b": "Qwen3.8 27B", "gpt-oss-120b": "gpt-oss-120b", "llama-3.3-70b-instruct": "Llama 3.3 70B"}; n = len(q)
    fig, ax = K.figure("The same weights, up to 38 times the price", "Price of new input text at all sellers of a model on one marketplace, dollars for a million tokens", h=5.2, left=.33, bottom=.17)
    for i, r in enumerate(reversed(q)):
        a, b, c = (float(r[f"input_{k}"]) for k in ("min", "median", "max")); ax.plot([a, c], [i, i], color=C.TINT[M], lw=9, solid_capstyle="round", zorder=1); ax.scatter([a, c], [i, i], s=26, color=M, zorder=2); ax.scatter([b], [i], s=95, marker="D", color=M, edgecolors="white", linewidths=1.3, zorder=3); ax.text(c * 1.18, i, f"{c / a:.0f} times", va="center", fontsize=10)
    ax.set_xscale("log"); ax.set_xlim(.02, 12); ax.set_xticks([.03, .1, .3, 1, 3], ["3 cents", "10 cents", "30 cents", "\\$1", "\\$3"]); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.set_yticks(range(n), [f"{lab[r['model'].split('/')[1]]} ({r['sellers']} sellers)" for r in reversed(q)]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/market-spread.svg", "Source: OpenRouter, public list, 30 December 2026; data/calc/openrouter_sellers_per_model.csv. Small dots: cheapest and dearest offer, fast tiers included. Diamond: the middle offer. Speed and number format differ.",
           "Spread of input prices by model", "; ".join(f"{lab[r['model'].split('/')[1]]}: {r['sellers']} sellers, {r['input_min']} to {r['input_max']}, middle {r['input_median']}" for r in q))


def margins():
    q = calc("market_margins.csv"); col = {"tokens": M, "lab": X, "chips": N, "broad": C.INK2, "software": G}; n = len(q)
    fig, ax = K.figure("Selling tokens earns little or nothing. Software and networks earn", "What is left of 100 of revenue after direct costs (gross margin, percent)", h=5.0, left=.40, bottom=.15)
    for i, r in enumerate(reversed(q)):
        v = float(r["gross_margin_pct"]); ax.barh(i, v, height=.58, color=col[r["kind"]]); ax.text(v + (2 if v > 0 else -2), i, f"{v:g}%".replace("-", "−"), va="center", ha="left" if v > 0 else "right", fontweight="bold")
    ax.axvline(0, color=C.INK, lw=1.2); ax.set_yticks(range(n), [f"{r['company']}: {r['what'][0].lower() + r['what'][1:]}" for r in reversed(q)], fontsize=9.8); ax.tick_params(axis="y", length=0); ax.set_xlim(-150, 105); ax.set_xticks([]); ax.grid(False); [z.set_visible(False) for z in ax.spines.values()]
    K.save(fig, "charts/market-margins.svg", "Source: filings and releases of the companies, periods from 2025 to the third quarter of 2026; data/calc/market_margins.csv with a link for each. Orange: tokens. Violet: AI labs. The lines are not cut in the same way: read this as an order.",
           "Gross margins that are public", "; ".join(f"{r['company']}, {r['what']}, {r['period']}: {r['gross_margin_pct']} percent" for r in q))


def fates():
    t = counts(); cols = (("alone", G, "stands alone"), ("part", C.WAIT, "part of a firm, or sale agreed"), ("sold", X, "sold or team hired away"), ("closed", B, "closed")); g = sorted(GROUPS, key=lambda q: t[q[0]]["alone"] / t[q[0]]["all"]); n = len(g)
    fig, ax = K.figure("Tools get sold. Hosts and makers of chips stay", "State of 273 companies at the end of 2026, by category", h=5.9, left=.24, bottom=.10, top=.81)
    for i, (k, name) in enumerate(g):
        x = 0; a = t[k]["all"]
        for s, c, _ in cols:
            v = t[k][s]; ax.barh(i, 100 * v / a, left=x, height=.66, color=c, edgecolor=C.SURFACE, lw=2)
            if v / a > .06:
                ax.text(x + 50 * v / a, i, str(v), ha="center", va="center", color="white" if c != C.WAIT else C.INK, fontweight="bold", fontsize=10)
            x += 100 * v / a
    ax.set_yticks(range(n), [f"{name.split('. ')[1]} ({t[k]['all']})" for k, name in g]); ax.set_xticks([]); ax.set_xlim(0, 100.5); ax.grid(False); [z.set_visible(False) for z in ax.spines.values()]
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for _, c, l in cols], loc="upper left", bbox_to_anchor=(.02, .885), ncols=4, fontsize=10)
    K.save(fig, "charts/market-fates.svg", "Source: data/companies.csv, 30 December 2026. We searched for firms that had left, above all among platforms, compilers and compression, so their shares are too high. Read the order, not the numbers.", "State of companies by category",
           "; ".join(f"{name.split('. ')[1]}: {t[k]['alone']} alone, {t[k]['part']} part or agreed, {t[k]['sold']} sold, {t[k]['closed']} closed" for k, name in reversed(g)))


def fee():
    v = [("January 2026", 88, 88 * .055), ("July", 57, 57 * .055), ("September", 28, 28 * .055), ("November", 14, 14 * .055)]
    fig, ax = K.figure("A fee in percent melts with the price", "What a million paid tokens cost on OpenRouter, US cents, and what its fee of 5.5% leaves of that", h=4.3, bottom=.14)
    for i, (d, p, f) in enumerate(v):
        ax.bar(i, p, width=.5, color=C.TINT[M], edgecolor=M, lw=1.3); ax.bar(i, f, width=.5, color=M); ax.text(i, p + 2, f"{p}¢", ha="center", fontweight="bold", fontsize=12); ax.text(i + .29, f / 2 + 1.5, f"{f:.1f}¢", va="center", fontweight="bold", color=C.INK, fontsize=11)
    ax.set_xticks(range(4), [q[0] for q in v], fontsize=11); ax.set_ylim(0, 102); ax.set_xlim(-.5, 3.6); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/market-fee.svg", "Source: OpenRouter, State of AI, December 2026 (average price in the weeks of 5 January, 13 July, early September and 23 November), and its price page; the fee in cents is our multiplication. The fee is charged on credits bought.",
           "Average token price and marketplace fee", "; ".join(f"{d}: {p} cents, fee {f:.1f} cents" for d, p, f in v))


def cloud():
    p = {r["price_id"]: r for r in K.rows("prices.csv")}; mix = lambda i: (3 * float(p[i]["input_usd_per_mtok"]) + float(p[i]["output_usd_per_mtok"])) / 4
    sets = (("GLM-5.3", [("AWS, global", "rt8-price-aws-glm53-g", 1), ("Microsoft, by Fireworks", "rt8-price-ms-glm53-fw", 1), ("Microsoft, by Baseten", "rt8-price-ms-glm53-bt", 1), ("Its maker, Z.ai", "w-pr-zp-02", 2), ("Together AI", "w-pr-to-01", 0), ("DeepInfra", "w-pr-di-01", 0)]),
            ("gpt-oss-120b", [("IBM", "rt8-price-ibm-oss120", 1), ("AWS", "rt8-price-aws-oss120", 1), ("Microsoft", "rt8-price-ms-oss120", 1), ("Google", "rt8-price-go-oss120", 1), ("OVHcloud", "di8-pr-ovh-oss120", 0), ("DeepInfra", "di8-pr-now-oss120", 0)]))
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.4)); fig.subplots_adjust(top=.70, bottom=.15, left=.21, right=.97, wspace=.75)
    fig.text(.03, .93, "Large clouds do not undercut", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, .865, "Dollars for a million tokens, three parts in and one part out. Orange: large clouds. Dark: the maker. Gray: specialists.", fontsize=10.5, color=C.INK2, va="center"); alt = []
    for ax, (t, items) in zip(axs, sets):
        top = max(mix(i) for _, i, _ in items)
        for k, (n, i, w) in enumerate(reversed(items)):
            v = mix(i); ax.barh(k, v, height=.6, color=(C.WAIT, M, C.INK2)[w]); ax.text(v + top * .02, k, f"\\${v:.2f}", va="center", fontweight="bold", fontsize=10); alt.append(f"{t} at {n} {v:.2f}")
        ax.set_yticks(range(len(items)), [n for n, *_ in reversed(items)], fontsize=9.8); ax.set_title(t, fontsize=11.5, loc="left", fontweight="bold", pad=8); ax.set_xlim(0, top * 1.22); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/market-cloud.svg", "Source: list prices in data/prices.csv, 29 and 30 December 2026. Cached text left out. Speed, number format and guarantees differ. OpenAI publishes the weights of gpt-oss-120b; we found no price of its own.", "Price of two open models at large clouds and specialists", "; ".join(alt))


def labs():
    q = calc("lab_engines.csv"); g = [("Built on an open engine", G, lambda r: r["base"].startswith(("Built", "Partly"))), ("Left an open base for their own", X, lambda r: r["base"].startswith("Own, ")), ("Own engine, no open base named", C.INK, lambda r: r["base"].startswith("Own;"))]
    h = 62; most = max(sum(f(r) for r in q) for *_, f in g); s = SVG(960, 118 + most * (h + 8) + 34, "Seven of twelve labs grew their engine out of an open one", "; ".join(f"{t}: " + ", ".join(f"{r['lab']} ({r['engine']}, {r['base']})" for r in q if f(r)) for t, _, f in g)); s.heading("Seven of twelve labs grew their engine out of an open one", "Name of the engine and its origin, as far as the labs say so in public")
    for k, (t, c, f) in enumerate(g):
        x = 28 + k * 306; s.text(x + 146, 102, t, 13.5, bold=True, anchor="middle")
        for i, r in enumerate([z for z in q if f(z)]):
            y = 114 + i * (h + 8); s.box(x, y, 292, h, r["lab"], f"{r['engine']}. {r['base']}" if not r["base"].startswith("Own;") else r["engine"], c, size=13, body_size=11.5, fill=C.TINT.get(c, C.PANEL))
    s.source("Source: papers, filings, code and job advertisements of the labs, 2024 to 2026; data/calc/lab_engines.csv with a link and a grade for each. DeepSeek gives its engine away since October 2026."); s.save("svg/market-labs.svg")


def chips():
    q = calc("chip_software.csv"); g = [("main code", "In the main code of vLLM", G), ("plug-in", "A plug-in of its own", N), ("own engine", "Its own engine or cloud", M), ("left", "Sold, closed or changed", B)]; most = max(sum(r["reach"] == k for r in q) for k, *_ in g)
    h = 62; s = SVG(960, 118 + most * (h + 7) + 34, "A chip sells as far as its software reaches", "; ".join(f"{t}: " + ", ".join(r["maker"] for r in q if r["reach"] == k) for k, t, _ in g)); s.heading("A chip sells as far as its software reaches", "21 of the 26 chip makers in our database, by the way in which a customer can run an open model on the chip")
    for c, (k, t, col) in enumerate(g):
        x = 28 + c * 229; s.text(x + 108, 102, t, 13.5, bold=True, anchor="middle")
        for i, r in enumerate([z for z in q if z["reach"] == k]):
            s.box(x, 114 + i * (h + 7), 217, h, r["maker"], r["sells"], col, size=13, body_size=11.5, fill=C.TINT.get(col, C.PANEL))
    s.source("Source: code of vLLM and the plug-ins, filings and releases, December 2026; data/calc/chip_software.csv. The five others show no public software or make small chips for devices."); s.save("svg/market-chips.svg")


def support():
    g = lambda p: next(float(r["usd_per_gpu_hour"]) for r in K.rows("gpu_prices.csv") if r["provider"] == p and "H100" in r["gpu"].split()); v = [("Support by Red Hat", .40 / 8), ("Support by NVIDIA", 4500 / 8760), ("Rent of the chip at DeepInfra", g("DeepInfra")), ("Rent of the chip at CoreWeave", g("CoreWeave"))]
    fig, ax = K.figure("Support for a free engine is cheap beside the chip", "US dollars for one H100 and one hour", h=3.7, left=.31, bottom=.17, top=.76)
    for i, (n, p) in enumerate(reversed(v)):
        ax.barh(i, p, height=.55, color=M if i > 1 else C.WAIT); ax.text(p + .1, i, f"\\${p:.2f}", va="center", fontweight="bold")
    ax.set_yticks(range(4), [q[0] for q in reversed(v)]); ax.set_xlim(0, 9); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/market-support.svg", "Source: AWS Marketplace, December 2026 (\\$0.40 an hour for a server with eight H100); NVIDIA, \\$4,500 a year for each chip, spread over all hours of a year; rents: list prices on demand, December 2026, data/gpu_prices.csv.", "Price of engine support against chip rent", "; ".join(f"{n} {p:.2f} dollars" for n, p in v))


if __name__ == "__main__":
    market_map(); glance(); spread(); margins(); fates(); fee(); cloud(); labs(); chips(); support()
