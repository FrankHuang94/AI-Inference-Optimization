"""Pictures for business case 4.6.1, the high values of inference clouds. Data: data/funding.csv; data/calc/valuation_multiples.csv, valuation_growth.csv, valuation_needs.csv, valuation_totals.csv, valuation_listed.csv, profile_facts.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc, usd, esc

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD
MARK = {"Fireworks AI": ("o", M), "Modal": ("s", N), "fal": ("D", X), "Together AI": ("^", C.INK2), "Baseten": ("v", G)}


def month(d):
    y, m = d.split("-"); return int(y) + (int(m) - 1) / 12


def multiples():
    q = calc("valuation_multiples.csv"); H = 5.0; fig, ax = K.figure("Since autumn 2025 investors pay 14 to 25 dollars for a dollar of sales", "Value divided by yearly run rate, by month of the round. The exception is Together, which also rents out clusters", h=H, left=.07, right=.86, bottom=.14, top=.84); alt = []
    for c, (m, col) in MARK.items():
        z = [r for r in q if r["company"] == c]; x = [month(r["date"]) for r in z]; y = [float(r["multiple"]) for r in z]
        ax.plot(x, y, color=col, lw=2, zorder=2); ax.scatter(x, y, marker=m, color=col, s=80, edgecolors="white", linewidths=1.2, zorder=3); alt.append(f"{c}: " + ", ".join(f"{K.MONTH(r['date'])} {r['multiple']}" for r in z))
        ax.annotate(f"{c} {y[-1]:g}", (x[-1], y[-1]), xytext=(9, {"fal": 3, "Fireworks AI": -1, "Modal": -9, "Baseten": 7}.get(c, -3)), textcoords="offset points", fontsize=10, fontweight="bold", color=C.INK)
    ax.axhspan(14, 25, color=C.TINT[M], zorder=0); ax.set_ylim(0, 45); ax.set_xlim(2024.05, 2026.95); ax.set_xticks([2024, 2025, 2026][1:] + [2024.5, 2025.5, 2026.5], ["Jan 2025", "Jan 2026", "Jul 2024", "Jul 2025", "Jul 2026"]); ax.set_yticks([0, 10, 20, 30, 40], ["0", "10×", "20×", "30×", "40×"]); ax.grid(axis="x", visible=False)
    K.save(fig, "charts/value-multiples.svg", "Source: data/calc/valuation_multiples.csv, with the rows of funding.csv and revenue.csv behind each point; grades D and E. Run rates are said to be \"above\" a figure, so the true multiple is a little lower. Together's sales include whole clusters of chips.", "Value divided by yearly run rate, five hosts", "; ".join(alt))


def growth():
    q = sorted(calc("valuation_growth.csv"), key=lambda r: -float(r["value_times"])); n = len(q); H = 1.75 + .86 * n; fig, ax = K.figure("The values rose mostly because sales rose", "How many times larger at the last round with known sales than about a year before", h=H, left=.24, right=.95, bottom=.5 / H, top=1 - 1.2 / H); alt = []
    for i, r in enumerate(reversed(q)):
        for k, (key, c, off) in enumerate((("value_times", M, .26), ("sales_times", G, 0), ("multiple_times", C.WAIT, -.26))):
            v = float(r[key]); ax.barh(i + off, v, height=.22, color=c); ax.text(max(v, 1) * 1.06 if .5 < v < 1 else v * 1.06, i + off, f"{v:g}×", va="center", fontsize=10, fontweight="bold" if k < 2 else "normal")
        alt.append(f"{r['company']}, {r['first']} to {r['last']}: value {r['value_times']} times, sales {r['sales_times']}, price for a dollar of sales {r['multiple_times']}")
    ax.set_yticks(range(n), [f"{r['company']}\n{K.MONTH(r['first'])} to {K.MONTH(r['last'])}" for r in reversed(q)], fontsize=9.8); ax.set_xscale("log"); ax.set_xlim(.1, 90); ax.axvline(1, color=C.INK, lw=1.2); ax.set_xticks([]); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.grid(False); ax.spines["bottom"].set_visible(False); ax.set_ylim(-.5, n - .5)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=t) for c, t in ((M, "value"), (G, "yearly run rate"), (C.WAIT, "price for a dollar of sales"))], loc="upper left", bbox_to_anchor=(.02, 1 - .76 / H), ncols=3, fontsize=10)
    K.save(fig, "charts/value-growth.svg", "Source: data/calc/valuation_growth.csv, from the last pair of each company and its last one of 2025 (Baseten: January 2026). The line marks 1, no change; bars to its left mean less than before. Scale: each step to the right multiplies.", "Growth in value taken apart", "; ".join(alt))


def values():
    ids = {"fireworks_ai": "Fireworks AI", "modal": "Modal", "fal": "fal", "together_ai": "Together AI", "baseten": "Baseten"}; H = 4.7; alt = []
    fig, ax = K.figure("From $15 billion to $88 billion in one year".replace("$", "\\$"), "Value of each host after its funding rounds. Each step on the scale is ten times the one before", h=H, left=.08, right=.79, bottom=.13, top=.84)
    for k, c in ids.items():
        z = sorted((r for r in K.rows("funding.csv") if r["company_id"] == k and r["valuation_usd_m"] and r["status"] != "reported" and r["date"] >= "2023-06"), key=lambda r: r["date"]); m, col = MARK[c]; x = [int(r["date"][:4]) + (int(r["date"][5:7]) - 1) / 12 for r in z]; y = [float(r["valuation_usd_m"]) / 1000 for r in z]
        ax.plot(x, y, color=col, lw=2, zorder=2); ax.scatter(x, y, marker=m, color=col, s=80, edgecolors="white", linewidths=1.2, zorder=3); alt.append(f"{c}: " + ", ".join(f"{K.MONTH(r['date'][:7])} {float(r['valuation_usd_m']) / 1000:.3g} billion" for r in z))
        at = {"Baseten": 34, "Fireworks AI": 21, "fal": 13.4, "Modal": 8.6, "Together AI": 5.5}[c]; ax.scatter([2027.12], [at], marker=m, color=col, s=70, clip_on=False, zorder=4); ax.text(2027.2, at, esc(f"{c.replace(' AI', '')} ${y[-1]:.3g}B"), va="center", fontsize=10, fontweight="bold", color=C.INK)
    ax.set_yscale("log"); ax.set_ylim(.07, 60); ax.set_yticks([.1, 1, 10], [esc("$100M"), esc("$1B"), esc("$10B")]); ax.yaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.set_xlim(2024, 2027.0); ax.set_xticks([2024, 2025, 2026], ["Jan 2024", "Jan 2025", "Jan 2026"]); ax.grid(axis="x", visible=False)
    K.save(fig, "charts/value-rounds.svg", "Source: data/funding.csv, company posts and press, grades C to E. Only rounds that were closed or announced; talks are left out. A value is the price of the newest shares times all shares.", "Value of five hosts after each round", "; ".join(alt))


def listed():
    q = {r["ticker"]: r for r in calc("valuation_listed.csv")}; t = {r["what"]: float(r["usd_m"]) for r in calc("valuation_totals.csv")}; host = t["value for one dollar of run rate at those rounds"]
    items = [(f"{q[k]['company']}: {n}", float(q[k]["enterprise_value_to_last_quarter_x4"]), c) for k, n, c in (("NET", "network, owns Replicate", N), ("CBRS", "chips and a cloud", M), ("SNOW", "software for data", N), ("DDOG", "software for monitoring", N), ("NBIS", "rents out chips", M), ("DOCN", "small cloud", M), ("CRWV", "rents out chips", M))] + [("The five hosts, private rounds", host, G)]
    items = [(a, v, c, f"{v:.1f}") for a, v, c in sorted(items, key=lambda r: -r[1])]
    Z.bars("charts/value-listed.svg", "Investors price the five hosts like software, not like chip rental", "Dollars paid for one dollar of yearly sales. Green: hosts. Blue: software and networks. Orange: chips and clouds", items,
           "Source: company reports for the quarter to September or October 2026 (grade A), share prices of 30 December 2026, our division: all shares plus debt minus cash, by four times the last quarter. Hosts: their last rounds with known sales.", "; ".join(f"{a} {v:.1f}" for a, v, *_ in items), left=.36)


def dollar():
    v = {r["label"]: float(r["value"]) for r in Z.facts("coreweave", "dollar")}; s = v["sales"]; p = lambda k: round(100 * v[k] / s)
    wear, rest, left, debt = p("wear of chips and machines"), p("everything else it costs to run"), p("left before interest"), p("interest on loans")
    Z.share("charts/value-dollar.svg", f"Chips that wear out take {wear} cents of each dollar at CoreWeave", f"One dollar of sales in cents, third quarter of 2026. Interest on its loans takes {debt} cents more, so it loses money", [("One dollar", [("wear of chips and machines", wear, M), ("everything else it costs to run", rest, C.WAIT), ("left before interest", left, G)])],
            "Source: CoreWeave, results of the third quarter of 2026, copy of the release, grade D; our division by sales of $3,661 million.", f"Wear {wear} cents, everything else {rest}, left before interest {left}; interest {debt}", left=.12, small=.04)


def needs():
    q = calc("valuation_needs.csv"); H = 4.1; fig, ax = K.figure("What five more years must bring", "Yearly sales in billions of dollars that would give the investors of the newest round 25% a year", h=H, left=.24, right=.95, bottom=.14, top=.74); alt = []; q = sorted(q, key=lambda r: float(r["sales_at_20_pct_usd_m"])); n = len(q)
    for i, r in enumerate(q):
        lo, mid, hi, now = (float(r[k]) / 1000 for k in ("sales_at_30_pct_usd_m", "sales_at_20_pct_usd_m", "sales_at_10_pct_usd_m", "run_rate_usd_m"))
        ax.plot([lo, hi], [i, i], color=C.TINT[M], lw=13, solid_capstyle="round", zorder=1); ax.scatter([mid], [i], s=110, color=M, zorder=3); ax.scatter([now], [i], s=90, color=G, marker="s", zorder=3); ax.text(mid, i + .27, f"{mid:.1f}", ha="center", fontweight="bold", fontsize=10); ax.text(now, i + .27, f"{now:g}", ha="center", fontweight="bold", fontsize=10)
        alt.append(f"{r['company']}, round of {K.MONTH(r['round'])}: last known run rate {now:g} billion, needed {mid:.1f} billion at a margin of 20 percent, {lo:.1f} at 30 and {hi:.1f} at 10")
    ax.set_yticks(range(n), [f"{r['company']}, {K.MONTH(r['round'])}" for r in q]); ax.set_ylim(-.5, n - .35); ax.set_xscale("log"); ax.set_xlim(.45, 70); ax.set_xticks([.5, 1, 2, 5, 10, 20, 50], ["0.5", "1", "2", "5", "10", "20", "50"]); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.grid(axis="y", visible=False)
    L = K.plt.Line2D; fig.legend(handles=[L([], [], marker="s", color=G, ls="", ms=8, label="last known run rate"), L([], [], marker="o", color=M, ls="", ms=9, label="needed at a margin of 20%"), L([], [], color=C.TINT[M], lw=9, label="between 30% and 10%")], loc="upper left", bbox_to_anchor=(.02, .845), ncols=3, fontsize=10)
    K.save(fig, "charts/value-needs.svg", "Source: our model, scripts/calc/valuations.py: value times 3.05, worth 20 times its operating profit in five years, no new shares. A calculation, no forecast. Baseten's run rate is of March 2026.", "Sales needed in five years for a return of 25 percent a year", "; ".join(alt))


if __name__ == "__main__":
    values(); multiples(); growth(); listed(); dollar(); needs()
