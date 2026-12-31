"""Pictures for business case 4.6.3, the compiler startups. Data: data/calc/raised_vs_sold.csv, nvidia_purchase_cash.csv; dates from data/milestones.csv and data/deals.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc, esc
from timeline import when

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def day(i):
    """Month and year of a milestone or a deal, read from the data."""
    for f, k in (("milestones.csv", "milestone_id"), ("deals.csv", "deal_id")):
        for r in K.rows(f):
            if r[k] == i:
                return when(r["date"][:7])
    raise SystemExit(f"speed-turns: {i} is not in the data")


def turns():
    rows = [("OctoAI (OctoML)", [("Tool", f"{day('mo9-ms-octomizer20')}: a faster file", N), ("Hosting", "June 2023: runs the models itself", N), ("Package", f"{day('mo9-ms-octostack24')}: for the customer's machines", N), ("NVIDIA", f"{day('deal_nvidia_octoai')}", X)]),
            ("Deci", [("Tool", "2021: finds a model shape for a chip", N), ("Models", "May 2023: models of its own", N), ("Hosting", f"{day('mo9-ms-deciplat24')}: sells tokens", N), ("NVIDIA", f"{day('deal_nvidia_deci')}", X)]),
            ("CentML", [("Tool", "October 2023: shows what slows a training run", N), ("Hosting", "October 2024: runs models for customers", N), ("NVIDIA", f"{day('deal_nvidia_centml')}", X)]),
            ("Modular", [("Engine", f"{day('mo9-ms-launch23')}: for processors", N), ("Engine", f"{day('mo9-ms-maxgpu24')}: language models on chips", N), ("Hosting", f"{day('deal_modular_bentoml')}: buys a cloud", N), ("Qualcomm", f"{day('deal_qualcomm_modular')}", X)])]
    Z.layers("svg/speed-turns.svg", "Four firms went from the tool to the service, and then to a chip maker", "Left to right: what each one sold, and to whom it went", "; ".join(n + ": " + ", ".join(f"{a}, {b}" for a, b, _ in p) for n, p in rows), rows,
             "Source: data/milestones.csv and data/deals.csv; company posts, package dates and press, 2020 to 2026.", first=140)


def prices():
    q = [r for n in ("OctoAI", "Deci", "CentML", "Modular") for r in calc("raised_vs_sold.csv") if r["company"].startswith(n)]; H = 4.2; fig, ax = K.figure("What was put in, and what came out", "Millions of dollars. Gray: raised from investors. Orange: price, from the lower to the higher report", h=H, left=.05, right=.97, top=.78, bottom=.2); alt = []
    for i, r in enumerate(q):
        a, lo, hi = (float(r[k]) for k in ("raised_usd_m", "price_low_usd_m", "price_high_usd_m")); ax.plot([i - .14, i + .14], [a, (lo + hi) / 2], color=C.GRID, lw=3, zorder=1); ax.scatter([i - .14], [a], s=120, color=C.WAIT, zorder=3, edgecolors="white"); ax.plot([i + .14] * 2, [lo, hi], color=M, lw=6, alpha=.45, solid_capstyle="round", zorder=2); ax.scatter([i + .14] * 2, [lo, hi], s=120, color=M, zorder=3, edgecolors="white")
        ax.text(i - .14, a / 1.3, f"{a:g}" if a < 100 else f"{a:,.0f}", ha="center", va="top", fontweight="bold"); ax.text(i + .14, hi * 1.28, f"{lo:,.0f}" if lo == hi else f"{lo:,.0f} to {hi:,.0f}", ha="center", va="bottom", fontweight="bold"); alt.append(f"{r["company"]}: raised {a:g}, price {lo:,.0f} to {hi:,.0f}")
    ax.set_yscale("log"); ax.set_ylim(15, 9000); ax.set_xlim(-.5, len(q) - .5); ax.set_yticks([]); ax.yaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.grid(False); ax.spines["left"].set_visible(False)
    ax.set_xticks(range(len(q)), [f"{r['company']}, {r['year']}\n{float(r['price_over_raised_low']):g} times" if r["price_over_raised_low"] == r["price_over_raised_high"] else f"{r['company']}, {r['year']}\n{float(r['price_over_raised_low']):g} to {float(r['price_over_raised_high']):g} times" for r in q])
    K.save(fig, "charts/speed-prices.svg", "Source: data/calc/raised_vs_sold.csv. Prices of the first three from the press, grade E; Modular from filings, grade A: value in the books and value on the day of closing. Each step up multiplies.", "Money raised and price of four compiler startups", "; ".join(alt))


def cash():
    q = calc("nvidia_purchase_cash.csv"); mark = {"Q2 FY2025": "with Deci", "Q3 FY2025": "with OctoAI", "Q4 FY2025": "with Run:ai", "Q2 FY2026": "with CentML"}
    items = [(f"{K.MONTH(r['quarter_end'][:7])}\n{mark.get(r['quarter'], '')}", float(r["cash_for_purchases_usd_m"]), M if r["quarter"] in ("Q2 FY2025", "Q3 FY2025", "Q2 FY2026") else C.WAIT) for r in q]
    Z.columns("charts/speed-cash.svg", "All the cash that NVIDIA paid for purchases, quarter by quarter", "Millions of dollars, by the month in which the quarter ended", items, "Source: NVIDIA, results of eight quarters, line \"Acquisitions, net of cash acquired\", grade A. Shares, pay for staying and later payments are not in it. The license of Groq is booked apart.", "; ".join(f"{r['quarter']}: {r['cash_for_purchases_usd_m']}" + (f" ({mark[r['quarter']]})" if r["quarter"] in mark else "") for r in q), h=3.9)


def quotes():
    Z.layers("svg/speed-quotes.svg", "Four remarks of founders, read as parts of one wall", "The words are theirs. That they explain why speed alone is hard to sell is our reading", "Deci, 2021: then they're starting to scale and see the costs. OctoML, 2022: AI/ML deployment is still too hard. CentML, 2024: very important not to become another service company. Modular, 2025: it turns out CUDA is already free.",
             [("The cost comes late", [("Yonatan Geifman, Deci, 2021", "\"then they're starting to scale and see the costs\"", M)]), ("Speed is not the pain", [("Luis Ceze, OctoML, 2022", "\"AI/ML deployment is still too hard\"", N)]),
              ("Each customer needs hands", [("Gennady Pekhimenko, CentML, 2024", "\"very important not to become another service company\"", C.WAIT)]), ("The rival costs nothing", [("Chris Lattner, Modular, 2025", "\"it turns out CUDA is already free\"", B)])],
             "Source: Practical AI, September 2021; press, June 2022; Machine Learning Street Talk, November 2024; Latent Space, June 2025.", first=210)


def after():
    rows = [("OctoAI", "NVIDIA, 2024", [("Closed on 31 October 2024", "", B), ("Founders lead software teams at NVIDIA", "", G)]), ("Deci", "NVIDIA, 2024", [("Platform gone", "no notice found", B), ("Its method shapes NVIDIA's own models", "the papers on Puzzle", G)]),
            ("CentML", "NVIDIA, 2025", [("Closed on 17 July 2025", "", B), ("Its platform is back, free, as CCluster", "our reading of a renamed program", G)]), ("Modular", "Qualcomm, 2026", [("Goes on", "BentoCloud is to be phased out", G), ("Runs its own unit inside the buyer", "Mojo opened", G)])]
    Z.grid("svg/speed-after.svg", "The customers lost the service, the buyer kept the method", "State on 31 December 2026", "; ".join(f"{a}: {p[0][0]} {p[0][1]}; {p[1][0]} {p[1][1]}" for a, _, p in rows), ("Service for customers", "People and methods"), rows,
           "Source: letters to customers, papers, code and staff pages, 2024 to 2026; data/calc/chipmaker_buys.csv.", legend=[(G, "goes on or lives on"), (B, "ended")], first=150)


if __name__ == "__main__":
    turns(); prices(); cash(); quotes(); after()
