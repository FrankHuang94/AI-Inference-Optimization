"""Pictures for business case 4.6.1, the high values of inference clouds. Data: data/calc/valuation_multiples.csv, valuation_growth.csv, valuation_needs.csv, valuation_listed.csv."""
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
    q = sorted(calc("valuation_growth.csv"), key=lambda r: -float(r["value_times"])); n = len(q); H = 1.75 + .86 * n; fig, ax = K.figure("The values rose mostly because sales rose", "How many times larger at the last dated round than at the first", h=H, left=.24, right=.95, bottom=.5 / H, top=1 - 1.2 / H); alt = []
    for i, r in enumerate(reversed(q)):
        for k, (key, c, off) in enumerate((("value_times", M, .26), ("sales_times", G, 0), ("multiple_times", C.WAIT, -.26))):
            v = float(r[key]); ax.barh(i + off, v, height=.22, color=c); ax.text(max(v, 1) * 1.06 if .5 < v < 1 else v * 1.06, i + off, f"{v:g}×", va="center", fontsize=10, fontweight="bold" if k < 2 else "normal")
        alt.append(f"{r['company']}, {r['first']} to {r['last']}: value {r['value_times']} times, sales {r['sales_times']}, price for a dollar of sales {r['multiple_times']}")
    ax.set_yticks(range(n), [f"{r['company']}\n{K.MONTH(r['first'])} to {K.MONTH(r['last'])}" for r in reversed(q)], fontsize=9.8); ax.set_xscale("log"); ax.set_xlim(.1, 90); ax.axvline(1, color=C.INK, lw=1.2); ax.set_xticks([]); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.grid(False); ax.spines["bottom"].set_visible(False); ax.set_ylim(-.5, n - .5)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=t) for c, t in ((M, "value"), (G, "yearly run rate"), (C.WAIT, "price for a dollar of sales"))], loc="upper left", bbox_to_anchor=(.02, 1 - .76 / H), ncols=3, fontsize=10)
    K.save(fig, "charts/value-growth.svg", "Source: data/calc/valuation_growth.csv, from the first and the last pair of each company. The line marks 1, no change; bars to its left mean less than before. Scale: each step to the right multiplies.", "Growth in value taken apart", "; ".join(alt))


if __name__ == "__main__":
    multiples(); growth()
