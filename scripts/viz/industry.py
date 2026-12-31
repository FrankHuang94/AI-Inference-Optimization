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
                    [("h8-ms-algorithmia14", "Algorithmia opens a shop for algorithms", N), ("h8-ms-sagemaker17", "Amazon SageMaker: hosting becomes a feature of a cloud", N), ("h-octoml19", "OctoML sells what a free compiler can do", N), ("h8-ms-stablediffusion22", "Stable Diffusion fills rented GPUs", N), ("h8-ms-togetherapi23", "Together opens an interface to open models", N), ("di8-ms-llama2", "DeepInfra asks $1 for a million tokens of Llama 2", M),
                     ("h-mixtral23", "Mixtral: eight prices within a week", M), ("md8-ms-banana24", "Banana says that it will close", B), ("h-octoai24", "NVIDIA buys OctoAI, once OctoML", X), ("h-r1-25", "DeepSeek R1: more demand than its maker can serve", N), ("deal_nvidia_groq", "NVIDIA licenses Groq's technology and hires its heads for $17B", X), ("h-agentcross26", "On OpenRouter agents send more tokens than people", N),
                     ("h8-ms-seldon26", "Seldon goes into liquidation", B), ("h8-ms-modular26", "Qualcomm buys Modular for $3.1B", X), ("h8-ms-hfnvidia26", "NVIDIA agrees to buy Hugging Face", X), ("h8-ms-decart26", "Amazon agrees to buy Decart's software", X), ("bt-fund-13", "Baseten raises $3B, the largest round of its kind", M), ("md8-ms-modal-rubin26", "Modal rents chips for five years", M)],
                    "Source: data/milestones.csv and data/funding.csv, 2014 to 2026.")


def waves():
    r = [("1", "Shops and toolboxes", "2013 to 2021", "A place for a trained model of your own", "Algorithmia, Seldon, BentoML, Cortex, FloydHub", "Sold or closed. For the clouds hosting was one more line on the bill", C.INK2),
         ("2", "Compilers and shrinking", "2015 to 2022", "The same model on fewer chips", "OctoML, Deci, Neural Magic, OmniML, Nod.ai", "Bought, mostly by makers of chips", N),
         ("3", "GPUs by the second", "2019 to 2023", "A GPU that starts when it is needed", "Replicate, Banana, Modal, Beam, Cerebrium, fal", "A few large winners; others were sold or closed", X),
         ("4", "Answers by the token", "2022 to 2024", "One shared copy of an open model", "Together, Fireworks, DeepInfra, Anyscale, SiliconFlow", "Prices fell fast. The large ones stayed, some small ones left", M),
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
    q = [r for r in calc("industry_by_year.csv") if int(r["year"]) >= 2016]; fig, ax = K.figure("The largest class came in 2023, the most exits in 2026", "Companies that run, speed up or route models of others. Up: founded. Down: sold, closed or team hired away.", h=5.0, bottom=.17)
    for i, r in enumerate(q):
        a, b = int(r["founded"]), int(r["left"]); late = r["year"] == "2026"
        ax.bar(i, a, width=.66, color=N if not late else C.TINT[N], edgecolor=N, lw=1.2); ax.text(i, a + .7, str(a), ha="center", va="bottom", fontweight="bold")
        if b:
            z = 0
            for k, c in (("sold", X), ("team_hired_away", C.TINT[X]), ("closed", B)):
                v = int(r[k]); ax.bar(i, -v, bottom=-z, width=.66, color=c, edgecolor=X if k != "closed" else B, lw=1.2 if v else 0); z += v
            ax.text(i, -b - .7, str(b), ha="center", va="top", fontweight="bold")
    ax.axhline(0, color=C.INK, lw=1.2); ax.set_xticks(range(len(q)), [r["year"] for r in q]); ax.set_ylim(-30, 46); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.spines["bottom"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, fc=c, ec=e, label=t) for t, c, e in (("founded", N, N), ("sold", X, X), ("team hired away", C.TINT[X], X), ("closed", B, B))], loc="upper left", bbox_to_anchor=(.02, .845), ncols=4, fontsize=10)
    z = {r["founded"]: int(r["companies"]) for r in calc("industry_fates.csv")}; g = sum(int(r["left"]) for r in calc("industry_by_year.csv"))
    K.save(fig, "charts/industry-entry-exit.svg", f"Source: data/calc/industry_by_year.csv, 31 December 2026. {sum(z.values())} companies; {g} have left. {z['not known']} have no founding year that we could find; nearly half of the years rest on directories or the press. We searched for leavers, so this is no survival rate. Pale bar: most firms of 2026 are still unknown to us.",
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
    m = next(r["companies"] for r in calc("industry_fates.csv") if r["founded"] == "not known")
    K.save(fig, "charts/industry-fates.svg", f"Source: data/calc/industry_fates.csv, 31 December 2026. {m} more companies have no founding year that we could find. We searched for companies that had left, so the shares of sold firms are too high. Closings are quieter than sales, so we miss more of them.", "State of companies by founding period",
           "; ".join(f"founded {r['founded']}: {r['companies']} firms, {r['independent']} alone, {r['bought']} sold, {r['closed']} closed" for r in q))


def ideas():
    r = [("2018", "A compiler for any chip (TVM)", "OctoML", "OctoML's own first product (our reading)"), ("2022", "Continuous batching (Orca)", "FriendliAI; every seller of tokens since", "Servers that fill a batch before they start"), ("Aug 2022", "Open weights for pictures", "Replicate, fal", "Banana's private copies (our reading)"),
         ("Jun 2023", "A free engine (vLLM)", "Dozens of sellers without an engine of their own; later Inferact", "DeepSparse, TGI and Infire: their owners turned to the free engines"), ("Jul 2023", "Open weights for text (Llama 2)", "Goods for DeepInfra, Fireworks, Anyscale and others within four months", "None that we could prove"), ("2018", "Small locked machines (Firecracker, gVisor)", "Seven years later: E2B, Daytona, Modal's rooms", "Cloud desktops for programmers"),
         ("Jan 2025", "Large open models that think (R1)", "Demand for DeepInfra, SiliconFlow and others", "Small sellers without margin, such as Luchen"), ("Feb 2025", "Kernels written by AI", "Standard Kernel, Wafer, Gimlet Labs", "None that we could prove")]
    h = 62; s = SVG(960, 120 + len(r) * (h + 8) + 34, "An idea seldom stays a product. It makes room for a service", "Eight ideas, which companies they made and what they made pointless: " + "; ".join(f"{b} made {c}, hurt {d}" for _, b, c, d in r)); s.heading("An idea seldom stays a product. It makes room for a service", "Middle: the idea and its date. Left: what it made. Right: what it made pointless.")
    s.text(172, 102, "Made", 13.5, bold=True, anchor="middle"); s.text(480, 102, "The idea", 13.5, bold=True, anchor="middle"); s.text(788, 102, "Made pointless", 13.5, bold=True, anchor="middle")
    for i, (d, idea, a, b) in enumerate(r):
        t = 114 + i * (h + 8); s.box(28, t, 288, h, "", a, G, body_size=12.5, fill=C.TINT.get(G, "#ffffff")); s.box(352, t, 256, h, idea, d, C.INK, size=13, body_size=12); s.box(644, t, 288, h, "", b, B, body_size=12.5, fill=C.TINT.get(B, "#ffffff"))
        s.line(350, t + h / 2, 320, t + h / 2, G, 1.8, arrow=True); s.line(610, t + h / 2, 640, t + h / 2, B, 1.8, arrow=True)
    s.source("Source: data/calc/breakthrough_business.csv, December 2026, with a link for what each idea made. The right column is mostly our reading; the file says where."); s.save("svg/industry-ideas.svg")


def price():
    a = [r for r in calc("price_70b.csv") if r["date"] < "2025"]; b = [r for r in calc("mixtral_prices.csv") if r["order"] != "9"]
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.7), gridspec_kw=dict(width_ratios=[1, 1.05])); fig.subplots_adjust(top=.72, bottom=.2, left=.07, right=.98, wspace=.42)
    fig.text(.03, .94, "Within months the same model had many sellers and falling prices", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, .88, "List price in dollars for a million written tokens", fontsize=10.5, color=C.INK2, va="center")
    ax = axs[0]; col = {"Together AI": M, "DeepInfra": N, "Anyscale": X, "MosaicML": C.INK2}; a = [r for r in a if r["seller"] in col and r["date"] < "2024"]
    for s, c in col.items():
        z = [(D.date.fromisoformat(r["date"]), float(r["usd_per_million_tokens"])) for r in a if r["seller"] == s]; ax.scatter(*zip(*z), s=70, color=c, edgecolors="white", zorder=3)
    for day, y, t, c, ha in ((D.date(2023, 8, 14), 3.12, "Together \\$3.00", M, "left"), (D.date(2023, 8, 26), .70, "DeepInfra \\$1.00", N, "center"), (D.date(2023, 9, 20), 1.15, "Anyscale \\$1.00", X, "center"), (D.date(2023, 10, 20), 2.12, "MosaicML \\$2.00", C.INK2, "center"), (D.date(2023, 11, 13), .60, "Together \\$0.90", M, "center")):
        ax.text(day, y, t, fontsize=9.8, color=C.INK, ha=ha, fontweight="bold")
    ax.set_title("Models of the 70-billion class, 2023", fontsize=11.5, loc="left", fontweight="bold", pad=10); ax.set_ylim(0, 3.5); ax.set_yticks([0, 1, 2, 3], ["0", "\\$1", "\\$2", "\\$3"]); ax.set_xlim(D.date(2023, 8, 1), D.date(2023, 12, 6)); ax.set_xticks([D.date(2023, m, 1) for m in (8, 9, 10, 11, 12)], ["Aug", "Sep", "Oct", "Nov", "Dec"]); ax.grid(axis="x", visible=False)
    ax = axs[1]
    for i, r in enumerate(reversed(b)):
        v = float(r["usd_output"]); ax.barh(i, v, height=.6, color=M if r["seller"] != "Mistral" else C.INK2); ax.text(v + .03, i, f"\\${v:.2f}" if v else "free", va="center", fontweight="bold", fontsize=10)
    ax.set_yticks(range(len(b)), [r["seller"] + (" (maker)" if r["seller"] == "Mistral" else "") for r in reversed(b)], fontsize=10); ax.set_title("Mixtral, a week after its release", fontsize=11.5, loc="left", fontweight="bold", pad=10); ax.set_xlim(0, 2.4); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/industry-price-2023.svg", "Source: left, price posts of the sellers and two price lists by others, 2023 (number formats differ; dots are days with a proven price, and the day of a cut is mostly unknown); right, SemiAnalysis, 18 December 2023, grade E; read tokens cost less at some. data/calc/price_70b.csv, mixtral_prices.csv.", "Falling prices of open models in 2023",
           "70-billion class: " + "; ".join(f"{r['date']} {r['seller']} {r['usd_per_million_tokens']}" for r in a) + ". Mixtral output: " + "; ".join(f"{r['seller']} {r['usd_output']}" for r in b))


def buyers():
    t = defaultdict(int)
    for r in calc("industry_buyers.csv"):
        t[r["period"], r["buyer"]] += int(r["companies"])
    q = calc("industry_buyers_check.csv")[0]
    kind = [("chip maker", N, "makers of chips"), ("cloud or token host", M, "clouds and token sellers"), ("software, data, security or other firm", C.INK2, "software, data and security firms"), ("model maker", X, "AI labs"), ("phone maker", C.WAIT, "Apple")]
    fig, ax = K.figure("Chip makers bought first. In 2026 the clouds bought most", f"Buyers in {sum(t.values())} sales, licenses and team hires around inference; chip and voice firms are included", h=4.0, left=.13, bottom=.15, top=.66)
    for i, p in enumerate(("2026", "to 2025")):
        s = sum(t[p, k] for k, *_ in kind); x = 0
        for k, c, _ in kind:
            v = t[p, k]
            if v:
                w = 100 * v / s; ax.barh(i, w, left=x, height=.62, color=c, edgecolor=C.SURFACE, lw=2); ax.text(x + w / 2, i, str(v), ha="center", va="center", color="white" if c != C.WAIT else C.INK, fontweight="bold", fontsize=12); x += w
    ax.set_yticks([0, 1], [f"2026\n({sum(t['2026', k] for k, *_ in kind)})", f"2018 to 2025\n({sum(t['to 2025', k] for k, *_ in kind)})"]); ax.set_xlim(0, 100.4); ax.set_xticks([]); ax.grid(False); [z.set_visible(False) for z in ax.spines.values()]
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=n) for _, c, n in kind], loc="upper left", bbox_to_anchor=(.02, .80), ncols=5, fontsize=9.4, columnspacing=1.2, handletextpad=.5)
    K.save(fig, "charts/industry-buyers.svg", f"Source: data/calc/shakeout.csv and industry_buyers.csv, 31 December 2026. {q['agreed_not_closed']} were agreed and not closed; for {q['closing_day_not_found']} more we found no closing day. {q['of_firms_counted_as_left']} of the firms are among the leavers counted on this page, {q['of_others']} are others.", "Who bought inference companies",
           "; ".join(f"{p}: " + ", ".join(f"{n} {t[p, k]}" for k, _, n in kind) for p in ("to 2025", "2026")))


def multiples():
    q = sorted(calc("raised_vs_sold.csv"), key=lambda r: float(r["price_over_raised_high"])); n = len(q); H = 1.75 + .36 * n
    fig, ax = K.figure("Fifteen sales: from what had been put in to fifty times as much", "Price of a sale divided by all money raised before. Each step on the scale is ten times the one before.", h=H, left=.38, bottom=.12, top=1 - .95 / H)
    for i, r in enumerate(q):
        a, b = float(r["price_over_raised_low"]), float(r["price_over_raised_high"]); f = "filing" in r["price_basis"] or "company" in r["price_basis"]; o = "not closed" in r["state"]
        ax.plot([1, b], [i, i], color=C.GRID, lw=3, zorder=1); ax.plot([a, b], [i, i], color=M, lw=6, zorder=2, solid_capstyle="round"); ax.scatter([b], [i], s=85, color=M if f else C.SURFACE, edgecolors=M, linewidths=1.8, zorder=3)
        ax.text(b * 1.16, i, (f"{a:.0f}" if a >= 10 else f"{a:g}") + (f" to {b:.0f}" if a != b and b >= 10 else f" to {b:g}" if a != b else "") + (" (not closed)" if o else ""), va="center", fontsize=10, fontweight="bold")
    ax.axvline(1, color=C.INK, lw=1.2); ax.set_xscale("log"); ax.set_xlim(.8, 230); ax.set_xticks([1, 10, 100], ["1", "10", "100"]); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.set_yticks(range(n), [f"{r['company']}, {r['what_it_sold']}" for r in q], fontsize=9.2); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/industry-multiples.svg", "Source: data/calc/raised_vs_sold.csv, 30 December 2026. Full dots: price from a filing or the company. Hollow dots: price from the press. The money raised is often the sum of the rounds that we know, so the true figures may be lower. Clarifai: a license, patents and the team. Decart: software and team, against the money of the whole firm.",
           "Sale price divided by money raised", "; ".join(f"{r['company']} {r['price_over_raised_low']} to {r['price_over_raised_high']}" for r in reversed(q)))


def money():
    q = [r for r in calc("industry_money.csv") if r["kind"].startswith("inference") and int(r["year"]) >= 2018]; top = calc("industry_top_2026.csv")[:5]; five = sum(float(r["amount_usd_m"]) for r in top) / 1000
    fig, ax = K.figure(f"2026 brought {float(q[-1]['amount_usd_m']) / sum(float(r['amount_usd_m']) for r in calc('industry_money.csv') if r['kind'].startswith('inference') and r['year'] != '2026'):.1f} times as much as all years before", "Money announced by companies that run, speed up or route models of others, billions of dollars", h=4.6, bottom=.17)
    for i, r in enumerate(q):
        v = float(r["amount_usd_m"]) / 1000
        if r["year"] == "2026":
            ax.bar(i, five, width=.6, color=M); ax.bar(i, v - five, bottom=five, width=.6, color=C.TINT[M], edgecolor=M, lw=1.2); ax.text(i - .4, five / 2, f"five firms:\n\\${five:.1f}B", ha="right", va="center", fontsize=10.5); ax.text(i - .4, five + (v - five) / 2, f"all others:\n\\${v - five:.1f}B", ha="right", va="center", fontsize=10.5)
        else:
            ax.bar(i, v, width=.6, color=M)
        ax.text(i, v + .25, f"\\${v:.1f}B" if v >= .1 else f"\\${v * 1000:.0f}M", ha="center", fontweight="bold")
    ax.set_xticks(range(len(q)), [r["year"] for r in q]); ax.set_ylim(0, 16); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/industry-money.svg", "Source: data/funding.csv through scripts/calc/industry.py, 31 December 2026. Rounds with a published amount; without loans, sales of old shares and mere targets. The five: " + ", ".join(r["company"].split(" (")[0] for r in top) + ". Much of the money pays for chips.",
           "Money raised by year", "; ".join(f"{r['year']}: {float(r['amount_usd_m']):.0f} million dollars in {r['rounds']} rounds" for r in q))


def pivots():
    r = [("Baseten", "2019", "a screen editor for building AI apps", "running a customer's models"), ("fal", "2021", "tools for data teams", "pictures, clips and sound by the piece"), ("Modal", "2021", "functions for data teams", "the same functions, now mostly for AI, and rooms for agents"), ("Together AI", "2022", "idle GPUs pooled around the internet", "tokens, tuning and clusters from data centers"), ("Fireworks AI", "2022", "a cloud for every PyTorch model", "tokens and tuning of language models"),
         ("DeepInfra", "2022", "cheap answers from its own machines", "the same, only larger")]
    h = 50; s = SVG(960, 122 + len(r) * (h + 8) + 34, "Four of the five richest hosts replaced their first product", "; ".join(f"{a} ({y}): first {b}, now {c}" for a, y, b, c in r)); s.heading("Four of the five richest hosts replaced their first product", "Modal kept its functions and found new buyers for them. DeepInfra, last row, never changed.")
    s.text(44, 104, "Founded", 12.5, C.INK2, bold=True); s.text(236, 104, "First product", 12.5, C.INK2, bold=True); s.text(610, 104, "What it lives on now", 12.5, C.INK2, bold=True)
    for i, (a, y, b, c) in enumerate(r):
        t = 114 + i * (h + 8); same = a in ("DeepInfra", "Modal"); s.text(44, t + 22, a, 14.5, bold=True); s.text(44, t + 40, y, 12, C.INK2)
        s.box(224, t, 320, h, "", b, C.INK2, body_size=13, fill="#ffffff"); s.box(598, t, 334, h, "", c, G if not same else C.INK2, body_size=13, fill=C.TINT[G] if not same else "#ffffff"); s.line(548, t + h / 2, 594, t + h / 2, C.INK2, 1.8, arrow=True)
    s.source("Source: the companies' own accounts, on the deep-dive pages of Part 4, 2019 to 2026."); s.save("svg/industry-pivots.svg")


if __name__ == "__main__":
    timeline(); pivots(); waves(); entry_exit(); fates(); ideas(); price(); buyers(); multiples(); money()
