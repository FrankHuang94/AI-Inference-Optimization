"""Pictures for page 4.0, How the industry formed. Data: milestones, deals; data/calc/industry_*.csv, shakeout.csv, price_70b.csv, mixtral_prices.csv, raised_vs_sold.csv."""
import datetime as D
import sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
from company_kit import calc
from svgkit import SVG, wrap
from timeline import column_timeline

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def timeline():
    column_timeline("svg/industry-timeline.svg", "Twelve years, eighteen events", "Blue: a new kind of business. Orange: money and price. Violet: a sale. Red: an end.",
                    "Timeline of the inference industry from August 2014 to December 2026.",
                    [("h8-ms-algorithmia14", "Algorithmia opens a shop for algorithms", N), ("h8-ms-sagemaker17", "Amazon SageMaker: hosting becomes a feature of a cloud", N), ("h-octoml19", "OctoML sells what a free compiler can do", N), ("h8-ms-stablediffusion22", "Stable Diffusion fills rented GPUs", N), ("h8-ms-togetherapi23", "Together sells answers of open models", N), ("h8-ms-anyscaleep23", "Llama 2 for $1 a million tokens", M),
                     ("h-mixtral23", "Mixtral: eight prices within a week", M), ("md8-ms-banana24", "Banana says that it will close", B), ("h-octoai24", "NVIDIA buys OctoAI, once OctoML", X), ("h-r1-25", "DeepSeek R1: an open model that its maker cannot serve alone", N), ("deal_nvidia_groq", "NVIDIA licenses Groq's technology and hires its heads for $17B", X), ("h-agentcross26", "Agents send more tokens than people", N),
                     ("h8-ms-seldon26", "Seldon goes into liquidation", B), ("h8-ms-modular26", "Qualcomm buys Modular for $3.1B", X), ("h8-ms-hfnvidia26", "NVIDIA agrees to buy Hugging Face", X), ("h8-ms-decart26", "Amazon agrees to buy Decart's software", X), ("bt-fund-13", "Baseten raises $3B, the largest round of its kind", M), ("md8-ms-modal-rubin26", "Modal rents chips for five years", M)],
                    "Source: data/milestones.csv and data/funding.csv, 2014 to 2026.")


def waves():
    r = [("1", "Shops and toolboxes", "2013 to 2021", "A place for a trained model of your own", "Algorithmia, Seldon, BentoML, Cortex, FloydHub", "Sold or closed. The clouds gave hosting away with the bill", C.INK2),
         ("2", "Compilers and shrinking", "2015 to 2022", "The same model on fewer chips", "OctoML, Deci, Neural Magic, OmniML, Nod.ai", "Bought, mostly by makers of chips", N),
         ("3", "GPUs by the second", "2019 to 2023", "A GPU that starts when it is needed", "Replicate, Banana, Modal, Beam, Cerebrium, fal", "Few large winners; most were sold", X),
         ("4", "Answers by the token", "2022 to 2024", "One shared copy of an open model", "Together, Fireworks, DeepInfra, Groq, SiliconFlow", "Prices fell by two thirds in 94 days; the large ones stayed", M),
         ("5", "Engines, agents, owners", "2025 to 2026", "Rooms, engines and tuning for agents", "Inferact, RadixArk, Tensormesh, Applied Compute", "Most money ever, and most sales", G)]
    h = 66; s = SVG(960, 118 + len(r) * (h + 8) + 34, "Five waves, and what became of each", "Five waves of companies: " + "; ".join(f"{b}, {c}: {f}" for _, b, c, _, _, f, _ in r)); s.heading("Five waves, and what became of each", "The years say when most firms of a wave began. The waves overlap; the borders are our reading.")
    for x, t in ((44, "Wave"), (262, "What was sold"), (448, "Names"), (690, "What became of them")):
        s.text(x, 100, t, 12.5, C.INK2, bold=True)
    for i, (n, a, y, what, who, end, c) in enumerate(r):
        t = 112 + i * (h + 8); s.rect(28, t, 904, h, "#ffffff", C.GRID, 1.2); s.rect(28, t, 7, h, c, r=3)
        s.text(48, t + 28, a, 14.5, bold=True, maxw=205); s.text(48, t + 50, y, 12.5, C.INK2)
        for x, z, w in ((262, what, 172), (448, who, 226), (690, end, 230)):
            k = len(wrap(z, 12.5, w)); s.text(x, t + h / 2 + 4.5 - (k - 1) * 8.2, z, 12.5, maxw=w)
    s.source("Source: data/calc/company_life.csv and shakeout.csv, December 2026; grouping is this repo's."); s.save("svg/industry-waves.svg")


def entry_exit():
    q = [r for r in calc("industry_by_year.csv") if int(r["year"]) >= 2016]; fig, ax = K.figure("Most came in 2023. Since 2024 more left than came", "Companies that run, speed up or route models of others. Up: founded. Down: sold, closed or team hired away.", h=5.0, bottom=.17)
    for i, r in enumerate(q):
        a, b = int(r["founded"]), int(r["left"]); late = r["year"] == "2026"
        ax.bar(i, a, width=.66, color=N if not late else C.TINT[N], edgecolor=N, lw=1.2); ax.text(i, a + .5, str(a), ha="center", va="bottom", fontweight="bold")
        if b:
            z = 0
            for k, c in (("sold", X), ("team_hired_away", C.TINT[X]), ("closed", B)):
                v = int(r[k]); ax.bar(i, -v, bottom=-z, width=.66, color=c, edgecolor=X if k != "closed" else B, lw=1.2 if v else 0); z += v
            ax.text(i, -b - .5, str(b), ha="center", va="top", fontweight="bold")
    ax.axhline(0, color=C.INK, lw=1.2); ax.set_xticks(range(len(q)), [r["year"] for r in q]); ax.set_ylim(-30, 31); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.spines["bottom"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, fc=c, ec=e, label=t) for t, c, e in (("founded", N, N), ("sold", X, X), ("team hired away", C.TINT[X], X), ("closed", B, B))], loc="upper left", bbox_to_anchor=(.02, .845), ncols=4, fontsize=10)
    n = sum(int(r["founded"]) for r in calc("industry_by_year.csv")); g = sum(int(r["left"]) for r in calc("industry_by_year.csv"))
    K.save(fig, "charts/industry-entry-exit.svg", f"Source: data/calc/industry_by_year.csv, 30 December 2026. 170 companies, of which {n} have a known founding year and {g} have left. We searched for leavers, so this is no survival rate. Pale bar: young firms of 2026 are mostly still unknown.",
           "Companies founded and companies that left, by year", "; ".join(f"{r['year']}: {r['founded']} founded, {r['left']} left" for r in q))


def fates():
    q = [r for r in calc("industry_fates.csv") if r["founded"] != "not known"]; fig, ax = K.figure("The older the firm, the rarer it still stands alone", "Companies that run, speed up or route models of others, by founding years. State at the end of 2026.", h=4.4, left=.17, bottom=.12, top=.75)
    cols = (("independent", G, "stands alone"), ("part_or_agreed", C.WAIT, "part of a firm, or sale agreed"), ("bought", X, "sold or team hired away"), ("closed", B, "closed"))
    for i, r in enumerate(reversed(q)):
        x = 0; t = int(r["companies"])
        for k, c, _ in cols:
            v = int(r[k]); ax.barh(i, 100 * v / t, left=x, height=.6, color=c, edgecolor=C.SURFACE, lw=2)
            if v / t > .045:
                ax.text(x + 50 * v / t, i, str(v), ha="center", va="center", color="white" if c != C.WAIT else C.INK, fontweight="bold")
            x += 100 * v / t
    ax.set_yticks(range(len(q)), [f"{r['founded']}\n({r['companies']} firms)" for r in reversed(q)]); ax.set_xticks([]); ax.set_xlim(0, 100.5); ax.grid(False); [z.set_visible(False) for z in ax.spines.values()]
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=t) for _, c, t in cols], loc="upper left", bbox_to_anchor=(.02, .85), ncols=4, fontsize=10)
    K.save(fig, "charts/industry-fates.svg", "Source: data/calc/industry_fates.csv, 30 December 2026. 40 more companies have no founding year that we could find. We searched for companies that had left, so the shares of sold and closed firms are too high.", "State of companies by founding period",
           "; ".join(f"founded {r['founded']}: {r['companies']} firms, {r['independent']} alone, {r['bought']} sold, {r['closed']} closed" for r in q))


def ideas():
    r = [("2018", "A compiler for any chip (TVM)", "OctoML", "OctoML's own first product, for the compiler was free"), ("2021", "Shared batches (Orca)", "FriendliAI; every seller of tokens since", "Servers that fill a batch before they start"), ("Aug 2022", "Open weights for pictures", "Replicate, fal", "Banana: a copy of one's own cost more than a shared one"),
         ("Jun 2023", "A free engine (vLLM)", "Dozens of sellers without an engine of their own; later Inferact", "DeepSparse, TGI and Infire: their owners turned to the free engines"), ("Jul 2023", "Open weights for text (Llama 2)", "Seven sellers in four months", "None that we could prove"), ("2018", "Small locked machines (Firecracker, gVisor)", "Seven years later: E2B, Daytona, Modal's rooms", "Cloud desktops for programmers"),
         ("Jan 2025", "Large open models that think (R1)", "Demand for DeepInfra, SiliconFlow and others", "Small sellers without margin, such as Luchen"), ("Feb 2025", "Kernels written by AI", "Standard Kernel, Wafer, Gimlet Labs", "The hand-written kernel as a lasting secret")]
    h = 62; s = SVG(960, 120 + len(r) * (h + 8) + 34, "An idea seldom stays a product. It makes room for a service", "Eight ideas, which companies they made and what they made pointless: " + "; ".join(f"{b} made {c}, hurt {d}" for _, b, c, d in r)); s.heading("An idea seldom stays a product. It makes room for a service", "Middle: the idea and its date. Left: what it made. Right: what it made pointless.")
    s.text(172, 102, "Made", 13.5, bold=True, anchor="middle"); s.text(480, 102, "The idea", 13.5, bold=True, anchor="middle"); s.text(788, 102, "Made pointless", 13.5, bold=True, anchor="middle")
    for i, (d, idea, a, b) in enumerate(r):
        t = 114 + i * (h + 8); s.box(28, t, 288, h, "", a, G, body_size=12.5, fill=C.TINT.get(G, "#ffffff")); s.box(352, t, 256, h, idea, d, C.INK, size=13, body_size=12); s.box(644, t, 288, h, "", b, B, body_size=12.5, fill=C.TINT.get(B, "#ffffff"))
        s.line(350, t + h / 2, 320, t + h / 2, G, 1.8, arrow=True); s.line(610, t + h / 2, 640, t + h / 2, B, 1.8, arrow=True)
    s.source("Source: data/calc/breakthrough_business.csv, December 2026, with a link for each row; it also says which links are the companies' own words and which are our reading."); s.save("svg/industry-ideas.svg")


def price():
    a = [r for r in calc("price_70b.csv") if r["date"] < "2025"]; b = [r for r in calc("mixtral_prices.csv") if r["order"] != "9"]
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.7), gridspec_kw=dict(width_ratios=[1, 1.05])); fig.subplots_adjust(top=.72, bottom=.2, left=.07, right=.98, wspace=.42)
    fig.text(.03, .94, "1. Running a model became a commodity in half a year", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, .88, "Dollars for a million tokens", fontsize=10.5, color=C.INK2, va="center")
    ax = axs[0]; d = [D.date.fromisoformat(r["date"]) for r in a]; p = [float(r["usd_per_million_tokens"]) for r in a]; ax.plot(d, p, color=M, lw=2.2, drawstyle="steps-post", zorder=2)
    lab = {"2023-08-11": ("Together", 46, .1, "top"), "2023-09-18": ("Anyscale", 6, .12, "bottom"), "2023-11-13": ("Together", 6, -.1, "top"), "2024-08-27": ("Cerebras", -8, -.1, "top")}
    for x, y, r in zip(d, p, a):
        ax.scatter([x], [y], s=55, color=M, edgecolors="white", zorder=3)
        if r["date"] in lab:
            t, dx, dy, va = lab[r["date"]]; ax.text(x + D.timedelta(days=dx), y + dy, f"{t}\n\\${y:.2f}", fontsize=9.8, va=va, ha="left" if dx > 0 else "center")
    ax.set_title("Models of the 70-billion class", fontsize=11.5, loc="left", fontweight="bold", pad=10); ax.set_ylim(0, 3.4); ax.set_yticks([0, 1, 2, 3], ["0", "\\$1", "\\$2", "\\$3"]); ax.set_xlim(D.date(2023, 7, 20), D.date(2024, 10, 20)); ax.set_xticks([D.date(2023, 8, 1), D.date(2024, 1, 1), D.date(2024, 8, 1)], ["Aug 2023", "Jan 2024", "Aug 2024"]); ax.grid(axis="x", visible=False)
    ax = axs[1]
    for i, r in enumerate(reversed(b)):
        v = float(r["usd_output"]); ax.barh(i, v, height=.6, color=M if r["seller"] != "Mistral" else C.INK2); ax.text(v + .03, i, f"\\${v:.2f}" if v else "free", va="center", fontweight="bold", fontsize=10)
    ax.set_yticks(range(len(b)), [r["seller"] + (" (maker)" if r["seller"] == "Mistral" else "") for r in reversed(b)], fontsize=10); ax.set_title("Mixtral, a week after its release", fontsize=11.5, loc="left", fontweight="bold", pad=10); ax.set_xlim(0, 2.4); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/industry-price-2023.svg", "Source: price posts of the sellers, 2023 and 2024 (left; one price for input and output; models and number formats differ); SemiAnalysis, 18 December 2023 (right, output; grade E). data/calc/price_70b.csv, mixtral_prices.csv.", "Falling prices of open models in 2023",
           "70-billion class: " + "; ".join(f"{r['date']} {r['seller']} {r['usd_per_million_tokens']}" for r in a) + ". Mixtral output: " + "; ".join(f"{r['seller']} {r['usd_output']}" for r in b))


def buyers():
    t = defaultdict(int)
    for r in calc("industry_buyers.csv"):
        t[r["period"], r["buyer"]] += int(r["companies"])
    kind = [("chip maker", N, "makers of chips"), ("cloud or token host", M, "clouds and token sellers"), ("software, data, security or other firm", C.INK2, "software, data and security firms"), ("model maker", X, "AI labs"), ("phone maker", C.WAIT, "Apple")]
    fig, ax = K.figure("Chip makers bought first. In 2026 the clouds bought most", "Buyers of 79 companies and teams that run, speed up or route models", h=4.0, left=.13, bottom=.15, top=.66)
    for i, p in enumerate(("2026", "to 2025")):
        s = sum(t[p, k] for k, *_ in kind); x = 0
        for k, c, _ in kind:
            v = t[p, k]
            if v:
                w = 100 * v / s; ax.barh(i, w, left=x, height=.62, color=c, edgecolor=C.SURFACE, lw=2); ax.text(x + w / 2, i, str(v), ha="center", va="center", color="white" if c != C.WAIT else C.INK, fontweight="bold", fontsize=12); x += w
    ax.set_yticks([0, 1], [f"2026\n({sum(t['2026', k] for k, *_ in kind)})", f"2018 to 2025\n({sum(t['to 2025', k] for k, *_ in kind)})"]); ax.set_xlim(0, 100.4); ax.set_xticks([]); ax.grid(False); [z.set_visible(False) for z in ax.spines.values()]
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=n) for _, c, n in kind], loc="upper left", bbox_to_anchor=(.02, .80), ncols=5, fontsize=9.4, columnspacing=1.2, handletextpad=.5)
    K.save(fig, "charts/industry-buyers.svg", "Source: data/calc/shakeout.csv and industry_buyers.csv, 30 December 2026: sales, teams hired away and one bankrupt firm whose rest was bought. Includes four sales that were agreed and not closed or not confirmed.", "Who bought inference companies",
           "; ".join(f"{p}: " + ", ".join(f"{n} {t[p, k]}" for k, _, n in kind) for p in ("to 2025", "2026")))


def multiples():
    q = sorted(calc("raised_vs_sold.csv"), key=lambda r: float(r["price_over_raised_high"])); n = len(q); H = 1.75 + .36 * n
    fig, ax = K.figure("Hosts sold for what had gone in. Marketplaces and chip software sold for more", "Price of a sale divided by all money raised before. Each step on the scale is ten times the one before.", h=H, left=.38, bottom=.12, top=1 - .95 / H)
    for i, r in enumerate(q):
        a, b = float(r["price_over_raised_low"]), float(r["price_over_raised_high"]); f = "filing" in r["price_basis"] or "company" in r["price_basis"]; o = "not closed" in r["state"]
        ax.plot([1, b], [i, i], color=C.GRID, lw=3, zorder=1); ax.plot([a, b], [i, i], color=M, lw=6, zorder=2, solid_capstyle="round"); ax.scatter([b], [i], s=85, color=M if f else C.SURFACE, edgecolors=M, linewidths=1.8, zorder=3)
        ax.text(b * 1.16, i, (f"{a:.0f}" if a >= 10 else f"{a:g}") + (f" to {b:.0f}" if a != b and b >= 10 else f" to {b:g}" if a != b else "") + (" (not closed)" if o else ""), va="center", fontsize=10, fontweight="bold")
    ax.axvline(1, color=C.INK, lw=1.2); ax.set_xscale("log"); ax.set_xlim(.8, 230); ax.set_xticks([1, 10, 100], ["1", "10", "100"]); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.set_yticks(range(n), [f"{r['company']}, {r['what_it_sold']}" for r in q], fontsize=9.2); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/industry-multiples.svg", "Source: data/calc/raised_vs_sold.csv, 30 December 2026. Full dots: price from a filing or the company. Hollow dots: price from the press. The money raised is often the sum of the rounds that we know, so the true figures may be lower. Prices are of different kinds: read this as an order.",
           "Sale price divided by money raised", "; ".join(f"{r['company']} {r['price_over_raised_low']} to {r['price_over_raised_high']}" for r in reversed(q)))


def money():
    q = [r for r in calc("industry_money.csv") if r["kind"].startswith("inference") and int(r["year"]) >= 2018]; top = calc("industry_top_2026.csv")[:5]; five = sum(float(r["amount_usd_m"]) for r in top) / 1000
    fig, ax = K.figure("2026 brought nearly three times as much as all years before", "Money announced by companies that run, speed up or route models of others, billions of dollars", h=4.6, bottom=.17)
    for i, r in enumerate(q):
        v = float(r["amount_usd_m"]) / 1000
        if r["year"] == "2026":
            ax.bar(i, five, width=.6, color=M); ax.bar(i, v - five, bottom=five, width=.6, color=C.TINT[M], edgecolor=M, lw=1.2); ax.text(i - .4, five / 2, f"five firms:\n\\${five:.1f}B", ha="right", va="center", fontsize=10.5); ax.text(i - .4, five + (v - five) / 2, f"all others:\n\\${v - five:.1f}B", ha="right", va="center", fontsize=10.5)
        else:
            ax.bar(i, v, width=.6, color=M)
        ax.text(i, v + .25, f"\\${v:.1f}B" if v >= .1 else f"\\${v * 1000:.0f}M", ha="center", fontweight="bold")
    ax.set_xticks(range(len(q)), [r["year"] for r in q]); ax.set_ylim(0, 16); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/industry-money.svg", "Source: data/funding.csv through scripts/calc/industry.py, 30 December 2026. Rounds with a published amount; without loans and sales of old shares. The five: " + ", ".join(r["company"].split(" (")[0] for r in top) + ". Much of the money pays for chips.",
           "Money raised by year", "; ".join(f"{r['year']}: {float(r['amount_usd_m']):.0f} million dollars in {r['rounds']} rounds" for r in q))


def pivots():
    r = [("Baseten", "2019", "a screen editor for building AI apps", "running a customer's models"), ("fal", "2021", "tools for data teams", "pictures, clips and sound by the piece"), ("Modal", "2021", "functions for data teams", "inference, and rooms for agents"), ("Together AI", "2022", "idle GPUs pooled around the internet", "tokens, tuning and clusters from data centers"), ("Fireworks AI", "2022", "a cloud for every PyTorch model", "tokens and tuning of language models"),
         ("DeepInfra", "2022", "cheap answers from its own machines", "the same, only larger")]
    h = 50; s = SVG(960, 122 + len(r) * (h + 8) + 34, "The five richest hosts do not sell what they began with", "; ".join(f"{a} ({y}): first {b}, now {c}" for a, y, b, c in r)); s.heading("The five richest hosts do not sell what they began with", "DeepInfra, last row, is the exception among the large ones.")
    s.text(44, 104, "Founded", 12.5, C.INK2, bold=True); s.text(236, 104, "First product", 12.5, C.INK2, bold=True); s.text(610, 104, "What it lives on now", 12.5, C.INK2, bold=True)
    for i, (a, y, b, c) in enumerate(r):
        t = 114 + i * (h + 8); same = a == "DeepInfra"; s.text(44, t + 22, a, 14.5, bold=True); s.text(44, t + 40, y, 12, C.INK2)
        s.box(224, t, 320, h, "", b, C.INK2, body_size=13, fill="#ffffff"); s.box(598, t, 334, h, "", c, G if not same else C.INK2, body_size=13, fill=C.TINT[G] if not same else "#ffffff"); s.line(548, t + h / 2, 594, t + h / 2, C.INK2, 1.8, arrow=True)
    s.source("Source: the companies' own accounts, on the deep-dive pages of Part 4, 2019 to 2026."); s.save("svg/industry-pivots.svg")


if __name__ == "__main__":
    timeline(); pivots(); waves(); entry_exit(); fates(); ideas(); price(); buyers(); multiples(); money()
