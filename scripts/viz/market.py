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
            ("What it runs on", C.MEMORY, [("chip_maker", "AMD, Google, Huawei, Cerebras, Qualcomm; NVIDIA is counted with the engine companies")])]
    h = 88; s = SVG(960, 84 + len(rows) * (h + 12) + 32, "Twelve kinds of company between a user and a chip", "; ".join(f"{lab}: " + ", ".join(f"{name[g]} ({t[g]['alone']} of {t[g]['all']} stand alone)" for g, _ in b) for lab, _, b in rows)); s.heading("Twelve kinds of company between a user and a chip", "Counts: companies in our database that stand alone today, out of all that we found.")
    for i, (lab, c, b) in enumerate(rows):
        y = 80 + i * (h + 12); s.text(28, y + h / 2 - (len(wrap(lab, 13.5, 130, True)) - 1) * 9 + 4, lab, 13.5, bold=True, maxw=130); w = (764 - 10 * (len(b) - 1)) / len(b)
        for k, (g, ex) in enumerate(b):
            x = 168 + k * (w + 10); s.rect(x, y, w, h, C.TINT.get(c, C.PANEL), c); s.text(x + 12, y + 23, name[g], 13.5, bold=True, maxw=w - 20); s.text(x + 12, y + 42, f"{t[g]['alone']} of {t[g]['all']} stand alone", 11.5, C.INK2); s.text(x + 12, y + 60, ex, 11.5, C.INK2, maxw=w - 20)
    s.source("Source: data/companies.csv, 30 December 2026. Rows from the user at the top to the chip at the bottom; the place of each group is our reading."); s.save("svg/market-map.svg")


def glance():
    r = [("1. Inference clouds", "Answers of open models", "Token, or GPU-hour", "Speed, tuning, contracts", 3), ("2. Serverless platforms", "A place for one's own code", "Second", "Code written around it", 3), ("3. Media inference", "Pictures, clips, sound", "Piece or second", "New models first", 3), ("4. Engine companies", "Care for a free engine", "Contract, GPU-year", "The people who write it", 2), ("5. Cache and memory", "A shelf for a model's notes", "Quote; terabyte", "Correct answers from a shared store", 2), ("6. Compilers", "Speed on a given chip", "Contract, tokens", "Chips without good software", 2),
         ("7. Routing", "One door to many sellers", "5.5% of spending, or seats", "Records and rules", 3), ("8. Compression", "Smaller models", "Licence, GPU-hour, tokens".replace("Licence", "License"), "Odd chips, defense, cars", 3), ("9. Large clouds", "The same, on the old bill", "Token", "Contract, data, region", 1), ("10. AI labs", "Their own models", "Token, subscription", "The model, if it is closed", (1, 3)), ("11. Local software", "Mostly nothing", "Free; a cloud behind it", "Privacy, habit", 3), ("12. Chip makers", "Chips; software is a gift", "Chip, rack, tokens", "Software that others build on", (1, 3))]
    h = 40; s = SVG(960, 116 + len(r) * h + 40, "What each kind sells, and how easily it is replaced", "; ".join(f"{a}: {b}, paid by {c}, held by {d}, risk {['', 'low', 'middle', 'high', 'low to high'][e if isinstance(e, int) else 4]}" for a, b, c, d, e in r)); s.heading("What each kind sells, and how easily it is replaced", "Dots: risk that the product becomes the same from every seller. 1 low, 2 middle, 3 high. Pale: it depends on the firm. Our reading.")
    for x, t in ((40, "Category"), (232, "What customers buy"), (438, "Unit of price"), (632, "What keeps a customer"), (872, "Risk")):
        s.text(x, 100, t, 12.5, C.INK2, bold=True)
    for i, (a, b, c, d, e) in enumerate(r):
        y = 110 + i * h
        if i % 2 == 0:
            s.rect(28, y, 904, h, C.PANEL, r=4)
        s.text(40, y + 25, a, 13, bold=True); s.text(232, y + 25, b, 12.5); s.text(438, y + 25, c, 12.5); s.text(632, y + 25, d, 12.5)
        for k in range(3):
            lo, hi = (e, e) if isinstance(e, int) else e; s.circle(878 + k * 17, y + 20, 5.5, B if k < lo else C.TINT[B] if k < hi else C.GRID, B if lo <= k < hi else "none", 1.2)
    s.source("Source: the twelve briefs on this page and data/companies.csv, December 2026; the last column is this repo's judgment."); s.save("svg/market-glance.svg")


def spread():
    q = calc("openrouter_sellers_per_model.csv"); lab = {"deepseek-v4.1-flash-1214": "DeepSeek V4.1 Flash 1214", "deepseek-v4.1-flash-1017": "DeepSeek V4.1 Flash 1017", "glm-5.3-flash": "GLM-5.3-Flash", "kimi-k3.1-pro": "Kimi K3.1 Pro", "glm-5.3": "GLM-5.3", "glm-5.4": "GLM-5.4", "qwen3.8-27b": "Qwen3.8 27B", "gpt-oss-120b": "gpt-oss-120b", "llama-3.3-70b-instruct": "Llama 3.3 70B"}; n = len(q)
    fig, ax = K.figure("One model, up to 38 times the price", "Price of new input text at all sellers of a model on one marketplace, dollars for a million tokens", h=5.2, left=.33, bottom=.17)
    for i, r in enumerate(reversed(q)):
        a, b, c = (float(r[f"input_{k}"]) for k in ("min", "median", "max")); ax.plot([a, c], [i, i], color=C.TINT[M], lw=9, solid_capstyle="round", zorder=1); ax.scatter([a, c], [i, i], s=26, color=M, zorder=2); ax.scatter([b], [i], s=95, marker="D", color=M, edgecolors="white", linewidths=1.3, zorder=3); ax.text(c * 1.18, i, f"{c / a:.0f} times", va="center", fontsize=10)
    ax.set_xscale("log"); ax.set_xlim(.02, 12); ax.set_xticks([.03, .1, .3, 1, 3], ["3 cents", "10 cents", "30 cents", "\\$1", "\\$3"]); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.set_yticks(range(n), [f"{lab[r['model'].split('/')[1]]} ({r['sellers']} sellers)" for r in reversed(q)]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/market-spread.svg", "Source: OpenRouter, public list, 30 December 2026; data/calc/openrouter_sellers_per_model.csv. Small dots: cheapest and dearest offer; the dearest is often a fast tier, the cheapest a version in 4 bits. Diamond: the middle offer.",
           "Spread of input prices by model", "; ".join(f"{lab[r['model'].split('/')[1]]}: {r['sellers']} sellers, {r['input_min']} to {r['input_max']}, middle {r['input_median']}" for r in q))


def margins():
    q = calc("market_margins.csv"); g = list(dict.fromkeys(r["group"] for r in q)); col = dict(zip(g, (M, X, C.INK2, N, G)))
    fig, ax = K.figure("Margins differ more within a group than between the groups", "What is left of 100 of revenue after direct costs (gross margin, percent). Pale: an estimate, a leak or a press report.", h=6.8, left=.44, bottom=.12, top=.87)
    y, ticks, names, heads = 0, [], [], []
    for k in g:
        heads.append(len(ticks)); ticks.append(-y); names.append(k[0].upper() + k[1:]); y += .95
        for r in sorted((r for r in q if r["group"] == k), key=lambda r: float(r["gross_margin_pct"])):
            v, soft = float(r["gross_margin_pct"]), r["evidence"] == "E"
            ax.barh(-y, v, height=.7, color=C.TINT.get(col[k], C.PANEL) if soft else col[k], edgecolor=col[k], lw=1.2); ax.text(v + (2 if v > 0 else -2), -y, f"{v:g}%".replace("-", "−"), va="center", ha="left" if v > 0 else "right", fontweight="bold", fontsize=9.6); ticks.append(-y); names.append(f"{r['company']}: {r['what']}"); y += 1
        y += .35
    ax.axvline(0, color=C.INK, lw=1.2); ax.set_yticks(ticks, names, fontsize=9.2); [z.set(fontweight="bold", color=C.INK, fontsize=10) for i, z in enumerate(ax.get_yticklabels()) if i in heads]; ax.tick_params(axis="y", length=0); ax.set_xlim(-150, 105); ax.set_ylim(-y + .4, .7); ax.set_xticks([]); ax.grid(False); [z.set_visible(False) for z in ax.spines.values()]
    K.save(fig, "charts/market-margins.svg", "Source: filings, releases and press, 2025 to the third quarter of 2026; data/calc/market_margins.csv with a period, a grade and a link for each. The firms do not cut their accounts in the same way: do not rank single bars.",
           "Gross margins that are public", "; ".join(f"{r['company']}, {r['what']}, {r['period']}: {r['gross_margin_pct']} percent" for r in q))


def fates():
    t = counts(); cols = (("alone", G, "stands alone"), ("part", C.WAIT, "part of a firm, or sale agreed"), ("sold", X, "sold or team hired away"), ("closed", B, "closed")); g = sorted(GROUPS, key=lambda q: t[q[0]]["alone"] / t[q[0]]["all"]); n = len(g)
    fig, ax = K.figure("Many platforms and toolmakers were sold, few token sellers", f"State of the {sum(t[k]['all'] for k, _ in GROUPS)} companies in our list at the end of 2026, by category", h=5.9, left=.24, bottom=.10, top=.81)
    for i, (k, name) in enumerate(g):
        x = 0; a = t[k]["all"]
        for s, c, _ in cols:
            v = t[k][s]; ax.barh(i, 100 * v / a, left=x, height=.66, color=c, edgecolor=C.SURFACE, lw=2)
            if v:
                ax.text(x + 50 * v / a, i, str(v), ha="center", va="center", color="white" if c != C.WAIT else C.INK, fontweight="bold", fontsize=10 if v / a > .06 else 8)
            x += 100 * v / a
    ax.set_yticks(range(n), [f"{name.split('. ')[1]} ({t[k]['all']})" for k, name in g]); ax.set_xticks([]); ax.set_xlim(0, 100.5); ax.grid(False); [z.set_visible(False) for z in ax.spines.values()]
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for _, c, l in cols], loc="upper left", bbox_to_anchor=(.02, .885), ncols=4, fontsize=10)
    K.save(fig, "charts/market-fates.svg", "Source: data/companies.csv, 31 December 2026. We searched for firms that had left above all among platforms, compilers and compression, and many of these are older. So this is a picture of our list and no rate of survival.", "State of companies by category",
           "; ".join(f"{name.split('. ')[1]}: {t[k]['alone']} alone, {t[k]['part']} part or agreed, {t[k]['sold']} sold, {t[k]['closed']} closed" for k, name in reversed(g)))


def fee():
    v = [(r["week"], int(r["cents_per_million_paid_tokens"]), float(r["fee_cents"])) for r in calc("market_fee.csv")]
    fig, ax = K.figure("A fee in percent falls with the average price", "What a million paid tokens cost on OpenRouter on average, US cents, and what its fee of 5.5% leaves of that", h=4.4, bottom=.19)
    for i, (d, p, f) in enumerate(v):
        ax.bar(i, p, width=.5, color=C.TINT[M], edgecolor=M, lw=1.3); ax.bar(i, f, width=.5, color=M); ax.text(i, p + 2, f"{p}¢", ha="center", fontweight="bold", fontsize=12); ax.text(i + .29, f / 2 + 1.5, f"{f:.1f}¢", va="center", fontweight="bold", color=C.INK, fontsize=11)
    ax.set_xticks(range(4), [q[0] for q in v], fontsize=11); ax.set_ylim(0, 102); ax.set_xlim(-.5, 3.6); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/market-fee.svg", "Source: OpenRouter, State of AI, December 2026, and its price page; data/calc/market_fee.csv. The average fell because more text was cached and more of it went to open models, not because price lists were cut. The fee in cents is our multiplication.",
           "Average token price and marketplace fee", "; ".join(f"{d}: {p} cents, fee {f:.1f} cents" for d, p, f in v))


def cloud():
    p = {r["price_id"]: r for r in K.rows("prices.csv")}; mix = lambda i: (3 * float(p[i]["input_usd_per_mtok"]) + float(p[i]["output_usd_per_mtok"])) / 4
    new = [(n, mix(i), w) for n, i, w in (("AWS, data stays in the US", "rt8-price-aws-glm53-us", 1), ("Microsoft, by Fireworks", "rt8-price-ms-glm53-fw", 1), ("AWS, global", "rt8-price-aws-glm53-g", 1), ("Microsoft, by Baseten", "rt8-price-ms-glm53-bt", 1), ("Its maker, Z.ai", "w-pr-zp-02", 2), ("Together AI", "w-pr-to-01", 0), ("DeepInfra", "w-pr-di-01", 0))]
    big = {"Google Vertex": "Google", "Amazon Bedrock": "AWS"}; day = "2026-12-30"
    old = [(big.get(r["seller"], r["seller"]), (3 * float(r[day + " input"]) + float(r[day + " output"])) / 4, int(r["seller"] in big)) for r in calc("fixed_model_gpt_oss_120b.csv") if r[day + " input"]] + [("IBM", mix("rt8-price-ibm-oss120"), 1), ("Microsoft", mix("rt8-price-ms-oss120"), 1)]
    old.sort(key=lambda q: -q[1]); fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 6.3)); fig.subplots_adjust(top=.79, bottom=.11, left=.22, right=.97, wspace=.62)
    fig.text(.03, .95, "For a new model large clouds do not undercut. For an old one Google does", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, .905, "Dollars for a million tokens, three parts in and one part out. Orange: large clouds. Dark: the maker. Gray: other sellers.", fontsize=10.5, color=C.INK2, va="center"); alt = []
    for ax, t, items in zip(axs, ("GLM-5.3 (2026)", f"gpt-oss-120b (2025), {len(old)} sellers"), (new, old)):
        top = max(v for _, v, _ in items)
        for k, (n, v, w) in enumerate(reversed(items)):
            ax.barh(k, v, height=.62, color=(C.WAIT, M, C.INK2)[w]); ax.text(v + top * .02, k, f"\\${v + 1e-9:.2f}", va="center", fontweight="bold", fontsize=9.4); alt.append(f"{t} at {n} {v:.2f}")
        ax.set_yticks(range(len(items)), [n for n, *_ in reversed(items)], fontsize=9.4); ax.set_title(t, fontsize=11.2, loc="left", fontweight="bold", pad=8); ax.set_xlim(0, top * 1.24); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/market-cloud.svg", "Source: list prices of 29 and 30 December 2026, data/prices.csv and data/calc/fixed_model_gpt_oss_120b.csv. Cached text left out. Speed, number format and guarantees differ. OpenAI publishes the weights of gpt-oss-120b; we found no price of its own.", "Price of two open models at large clouds and other sellers", "; ".join(alt))


def labs():
    q = calc("lab_engines.csv"); kind = lambda r: "unknown" if r["base"].startswith("Not stated") else "none" if r["base"].startswith("Own;") else "left" if r["base"].startswith("Own") else "open"
    g = [("On an open engine today", G, "open"), ("Own, after an open one", X, "left"), ("Own, no open base named", N, "none"), ("Not stated today", C.INK2, "unknown")]; n = sum(kind(r) in ("open", "left") for r in q) + sum(r["lab"] == "Moonshot" for r in q)
    t0 = f"{n} of {len(q)} labs name an open engine as a base, today or earlier".replace("8 of 15", "Eight of fifteen")
    h = 74; most = max(sum(kind(r) == k for r in q) for *_, k in g); s = SVG(960, 118 + most * (h + 8) + 34, t0, "; ".join(f"{t}: " + ", ".join(f"{r['lab']} ({r['engine']}, {r['base']})" for r in q if kind(r) == k) for t, _, k in g)); s.heading(t0, "Name of the engine and its origin, as far as the labs say so in public")
    for c, (t, col, k) in enumerate(g):
        x = 28 + c * 229; s.text(x + 108, 102, t, 13.5, bold=True, anchor="middle")
        for i, r in enumerate([z for z in q if kind(z) == k]):
            s.box(x, 114 + i * (h + 8), 217, h, r["lab"], r["engine"] if k == "none" else r["base"] if k == "unknown" else f"{r['engine']}. {r['base']}", col, size=13, body_size=11.5, fill=C.TINT.get(col, C.PANEL))
    s.source("Source: papers, filings, code and job advertisements of the labs, 2023 to 2026; data/calc/lab_engines.csv with a link for each. DeepSeek published the core of its engine in October 2026."); s.save("svg/market-labs.svg")


VERDICT = {"Temporary": "anyscale baseten deepinfra fal fireworks_ai modal nvidia openrouter red_hat siliconflow together_ai", "Unproven": "gimlet_labs inferact modular radixark tensormesh"}


def scores():
    """The nine scores of all sixteen company pages side by side, by verdict and then by name."""
    import matplotlib.colors as mc
    q = calc("advantage_scores.csv"); F = list(dict.fromkeys(r["factor"] for r in q)); head = ["Speed\nor cost", "Lock-in", "Open\nsource", "Chips", "Cus-\ntomers", "Data", "Talent", "Neutral-\nity", "Capital"]; v = {(r["company_id"], r["factor"]): int(r["score"]) for r in q}; name = {r["company_id"]: r["name"] for r in K.rows("companies.csv")}
    order = [(k, c) for k, z in VERDICT.items() for c in z.split()]; assert {c for _, c in order} == {r["company_id"] for r in q}; n = len(order); H = 7.6; ramp = mc.LinearSegmentedColormap.from_list("g", ["#f4f5f7", "#3f3f3f"])
    fig, ax = K.figure("Eleven temporary leads, five unproven, none durable", "Sixteen companies by one rule, 0 to 5 for nine factors. Our judgment; not meant to be added up", h=H, left=.17, right=.985, top=.88, bottom=.075); y = 0; alt = []; last = None
    for k, c in order:
        if k != last:
            y += .6 if last else 0; ax.text(-.1, y - .72, k, fontsize=10.5, fontweight="bold", color=C.INK, va="center", ha="right"); last = k; y += .2
        for i, f in enumerate(F):
            s = v[c, f]; ax.add_patch(K.plt.Rectangle((i + .03, y - .44), .94, .84, color=ramp(s / 5), linewidth=0)); ax.text(i + .5, y - .02, str(s), ha="center", va="center", fontsize=10.5, color="white" if s >= 3 else C.INK, fontweight="bold")
        ax.text(-.1, y - .02, name.get(c, c), ha="right", va="center", fontsize=10.4); alt.append(f"{name.get(c, c)}, {k.lower()}: " + ", ".join(str(v[c, f]) for f in F)); y += 1
    for i, t in enumerate(head):
        ax.text(i + .5, -1.15, t, ha="center", va="center", fontsize=9.8, color=C.INK2)
    ax.set_xlim(-1.65, 9.02); ax.set_ylim(y - .3, -1.7); ax.set_xticks([]); ax.set_yticks([]); ax.axis("off")
    K.save(fig, "charts/market-scores.svg", "Source: this repo's judgment by one written rule, docs/reference/evidence-rules.md; evidence for each score in data/calc/advantage_scores.csv, 31 December 2026.", "Nine scores for sixteen companies", "Order of the factors: " + ", ".join(F) + ". " + "; ".join(alt))


def chips():
    q = calc("chip_software.csv"); g = [("main code", "In the main code of vLLM", G), ("plug-in", "A plug-in of its own", N), ("own engine", "Its own engine or cloud", M), ("left", "Sold, closed or changed", B)]; most = max(sum(r["reach"] == k for r in q) for k, *_ in g); n = sum(r["reach"] != "no public code" for r in q)
    h = 62; s = SVG(960, 118 + most * (h + 7) + 34, "Three makers of AI chips sit inside the main engine", "; ".join(f"{t}: " + ", ".join(r["maker"] for r in q if r["reach"] == k) for k, t, _ in g)); s.heading("Three makers of AI chips sit inside the main engine", f"NVIDIA and {n - 1} of the 26 chip makers in our database, by the way in which a customer can run an open model on the chip")
    for c, (k, t, col) in enumerate(g):
        x = 28 + c * 229; s.text(x + 108, 102, t, 13.5, bold=True, anchor="middle")
        for i, r in enumerate([z for z in q if z["reach"] == k]):
            s.box(x, 114 + i * (h + 7), 217, h, r["maker"], r["sells"], col, size=13, body_size=11.5, fill=C.TINT.get(col, C.PANEL))
    s.source("Source: code, filings and releases, December 2026; data/calc/chip_software.csv. Left out: Biren and d-Matrix (no public code found), MatX and Fractile (no chip yet), EnCharge and Mythic (chips for devices)."); s.save("svg/market-chips.svg")


def support():
    price = {}
    for r in calc("support_prices.csv"):                 # the first row of each offer and way is the usual one; longer terms follow
        if r["usd_per_chip_hour"]: price.setdefault((r["offer"].split(",")[0].split(" (")[0], r["way"]), float(r["usd_per_chip_hour"]))
    rent = [(r["what"], float(r["usd_per_h100_hour"]), "rent") for r in calc("market_support.csv") if r["kind"] == "rent"]
    v = [("Red Hat's Linux with the engine, by the hour", price["RHEL AI", "by the hour"], "support"), ("Red Hat's engine, by the year", price["Red Hat AI Inference", "by the year"], "support"), ("Red Hat's full platform, by the hour", price["Red Hat AI Enterprise", "by the hour"], "support"), ("NVIDIA, by the year", price["NVIDIA AI Enterprise", "by the year"], "support"), ("NVIDIA, by the hour", price["NVIDIA AI Enterprise", "by the hour"], "support")] + rent
    fig, ax = K.figure("Support for a free engine is cheap beside the chip", "US dollars for one H100 and one hour", h=4.6, left=.4, bottom=.14, top=.81)
    for i, (n, p, k) in enumerate(reversed(v)):
        ax.barh(i, p, height=.55, color=M if k == "support" else C.WAIT); ax.text(p + .1, i, f"\\${p:.2f}", va="center", fontweight="bold")
    ax.set_yticks(range(len(v)), [q[0] for q in reversed(v)]); ax.set_xlim(0, 9); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/market-support.svg", "Source: AWS Marketplace, CDW and NVIDIA's list, December 2026, a year counted as 8,760 hours, data/calc/support_prices.csv; rents: list prices on demand, data/gpu_prices.csv.", "Price of engine support against chip rent", "; ".join(f"{n} {p:.2f} dollars" for n, p, _ in v))


if __name__ == "__main__":
    market_map(); glance(); spread(); margins(); fates(); fee(); cloud(); labs(); chips(); support(); scores()
