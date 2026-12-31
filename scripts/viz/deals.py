"""Pictures for page 4.8 (deals). Data: data/deals.csv, data/calc/deal_results.csv, deal_accounts.csv; counts from scripts/calc/deal_results.py."""
import sys
from collections import Counter
from pathlib import Path
from statistics import median
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parents[1] / "calc"))
import palette as C
import chartkit as K
import mini_kit as Z
import deal_results as D

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD
SHORT = {"Anysphere (Cursor)": "Cursor", "Weights & Biases": "Weights & Biases"}
usd = lambda m: f"${m / 1000:.1f}B" if m >= 1000 else f"${m:.0f}M"


def prices():
    books = {r["deal_id"]: float(r["price_usd_m"]) for r in D.read("deal_accounts.csv") if r["price_usd_m"]}; items = []; small = []
    for r in D.priced():                                                     # the price in the buyer's books where a filing gives one
        v = books.get(r["deal_id"], float(r["price"])); name = SHORT.get(r["target"], r["target"].split(" (")[0]); (items if v >= 100 else small).append((f"{r['buyer'].split(' (')[0]}: {name}, {r['day'][:4]}", v, M if r["deal_id"] in books else C.WAIT, ("up to " if name in ("OctoAI", "Taalas") else "") + usd(v)))
    items.sort(key=lambda t: -t[1]); small.sort(key=lambda t: -t[1]); low = min(v for _, v, *_ in small)
    Z.dots("charts/deals-prices.svg", f"{len(items)} purchases above $100 million, one of them far above all others", "Price in dollars. Each line to the right is ten times as much", [(a, [(v, c, "o", t)]) for a, v, c, t in items], f"Source: data/deals.csv and data/calc/deal_accounts.csv, completed purchases of 2023 to 2026. Orange: in the buyer's books or its filing. Gray: from the press or the firm. Not drawn: {len(small)} smaller ones, down to ${low:g} million.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.33, log=True, ticks=[100, 1000, 10000], fmt=lambda v: f"${v / 1000:g}B" if v >= 1000 else f"${v:g}M", h=1.6 + .37 * len(items))


def license_():
    Z.flow("svg/deals-license.svg", "The company is not bought. Its core moves", "NVIDIA and Groq, December 2025 to 2027", "NVIDIA pays 17.0 billion dollars for a license; the founder and many engineers move; Groq keeps name, cloud and customers and raises 1 billion; NVIDIA sells racks with the technology and Groq plans to buy them.",
           [("1. NVIDIA pays", "$17.0B for a license, no shares", M), ("2. People move", "founder, president, many engineers", X), ("3. Groq stays", "name, cloud, customers, a new chief", N), ("4. Groq raises money", "$1.0B in 2026, NVIDIA plans to take part", M), ("5. The circle closes", "Groq plans to buy NVIDIA's racks with its own old technology", N)],
           "Source: NVIDIA's annual report (grade A); Groq's releases of 2026 (grade D); press on the people (grade E).", size=12.5, body=11.5, gap=20)


def open_():
    rows = [("NVIDIA, Hugging Face", "signed 2 September 2026", [("Agreed", "European Commission must allow it", M), ("$11.9B", "", None)]), ("Amazon, Decart's software", "signed 23 November 2026", [("Agreed", "needs approvals", M), ("about $7.5B", "press", None)]), ("Palo Alto, Applied Compute", "signed 18 November 2026", [("Agreed", "expected February to April 2027", M), ("$4.5B", "in shares", None)]), ("Mistral, Koyeb", "signed 17 February 2026", [("Agreed", "no notice of closing found", M), ("not given", "", None)]),
            ("NVIDIA, Inception", "November 2026", [("Only reported", "Inception ended its service", X), ("over $500M", "press", None)]), ("Nscale, Anyscale", "9 December 2026", [("Failed", "134 days after signing", B), ("$1.65B", "press", None)]), ("Anthropic, MatX", "August 2026", [("Talks ended", "press", B), ("about $7B", "press", None)]), ("Anthropic, Decart", "September 2026", [("Talks ended", "press", B), ("about $6B", "press", None)])]
    Z.grid("svg/deals-open.svg", "Reported is not closed", "The large deals without a closing, state of 31 December 2026", "; ".join(f"{a}, {b}: {p[0][0]}, {p[0][1]}, {p[1][0]}" for a, b, p in rows), ("State", "Price"), rows, "Source: filings, notices and press to 31 December 2026, rows in data/deals.csv.", legend=[(M, "agreed, not closed"), (X, "only reported"), (B, "ended")], first=230)


def fates():
    k = D.known(); l = D.known("license"); h = D.known("hire"); groups = ["chip makers", "clouds and hosts", "other buyers", "AI labs"]; col = {"kept": G, "folded_in": N, "closed": B, "opened": X}; lab = {"kept": "still on offer", "folded_in": "folded into the buyer's own", "closed": "ended", "opened": "given away"}; H = 3.7
    fig, ax = K.figure("Still on offer: a third at chip makers, nearly half at clouds", "Products after a purchase, by kind of buyer, number of purchases", h=H, left=.24, right=.96, top=.7, bottom=.13); desc = []
    for i, g in enumerate(reversed(groups)):
        c = Counter(r["result_kind"] for r in k if r["group"] == g); x = 0
        for kind in ("kept", "folded_in", "closed", "opened"):
            v = c[kind]
            if v:
                ax.barh(i, v, left=x, height=.6, color=col[kind], edgecolor="white", linewidth=2); ax.text(x + v / 2, i, str(v), ha="center", va="center", color="white", fontweight="bold", fontsize=11); x += v
        ax.text(x + .4, i, f"{sum(c.values())} purchases", va="center", fontsize=10, color=C.INK2); desc.append(f"{g}: " + ", ".join(f"{lab[a]} {b}" for a, b in c.items()))
    ax.set_yticks(range(4), list(reversed(groups))); ax.set_xlim(0, 30); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=col[a], label=lab[a]) for a in lab], loc="upper left", bbox_to_anchor=(.02, .815), ncols=4, fontsize=10)
    K.save(fig, "charts/deals-fates.svg", f"Source: our look at {len(k)} products on 31 December 2026, completed purchases of 2023 to 2026, data/calc/deal_results.csv, grades A to E. Counted apart: {len(l)} licenses with hiring, of which {sum(r['result_kind'] == 'closed' for r in l)} products ended, and {len(h)} hires without a known license, of which {sum(r['result_kind'] == 'closed' for r in h)} ended.", "What became of products after a sale", "; ".join(desc))


def notice():
    short = {"Untether AI (engineering team)": "Untether AI", "Ona (formerly Gitpod)": "Ona", "Humanloop (team)": "Humanloop", "Portkey": "Portkey's free plans", "Deno": "Deno's hosting"}; n = D.notice(); m = median(a for a, _ in n); items = [(short.get(t, t), a, B if a < m else N, f"{a} days") for a, t in n]
    Z.bars("charts/deals-notice.svg", f"About six weeks of notice in the middle of {len(n)} cases", "Days from the notice to the end of the service", items, f"Source: notices of the firms, 2024 to 2026, cases with a known date, data/calc/deal_results.csv, grades C to E. Red: less than the middle ({m:.0f} days). For Clarifai counted from the news of the sale.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.22)


def books():
    q, s = D.books(); deal = {r["deal_id"]: r for r in K.rows("deals.csv")}; want = ["Anysphere (Cursor)", "Groq", "Modular", "Weights & Biases", "Eigen AI", "Predibase", "Replicate"]; pick = [next(r for r in q if deal[r["deal_id"]]["target"] == t) for t in want]; H = 4.6
    fig, ax = K.figure(f"In {len(q)} deals {100 * s['goodwill_usd_m'] / s['price_usd_m']:.0f}% of the price is goodwill", "Parts of the price in the buyer's books, in percent. Seven examples", h=H, left=.26, right=.93, top=.78, bottom=.1); desc = []
    for i, r in enumerate(reversed(pick)):
        p = float(r["price_usd_m"]); g, t, o = (100 * float(r[k] or 0) / p for k in ("goodwill_usd_m", "technology_usd_m", "other_intangibles_usd_m")); g2 = min(g, 100); name = deal[r["deal_id"]]["target"]; name = SHORT.get(name, name)
        ax.barh(i, g2, height=.6, color=M); ax.text(g2 / 2, i, f"{g:.0f}%", ha="center", va="center", color="white", fontweight="bold", fontsize=10.5); x = g2
        if g < 100:
            ax.barh(i, min(t, 100 - x), left=x, height=.6, color=N); x += min(t, 100 - x); ax.barh(i, 100 - x, left=x, height=.6, color=C.GRID)
        ax.text(101.2, i, usd(p), va="center", fontsize=10); desc.append(f"{name}: goodwill {g:.0f}, technology {t:.0f} percent of {usd(p)}")
    ax.set_yticks(range(len(pick)), [SHORT.get(t, t) for t in reversed(want)]); ax.set_xlim(0, 112); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=t) for c, t in ((M, "goodwill"), (N, "technology"), (C.GRID, "other things, customers, cash"))], loc="upper left", bbox_to_anchor=(.02, .848), ncols=3, fontsize=10)
    K.save(fig, "charts/deals-books.svg", "Source: filings of the listed buyers, 2023 to 2026, data/calc/deal_accounts.csv, grade A. Debts were taken over with Eigen AI and Replicate, so their parts add up to more than the price.", "Split of the price in the buyers' books", "; ".join(desc))


if __name__ == "__main__":
    prices(); license_(); open_(); fates(); notice(); books()
