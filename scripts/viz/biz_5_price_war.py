"""Pictures for business case 4.6.5, a price war. Data: data/calc/price_war_offers.csv, price_war_summary.csv, mixtral_prices.csv, price_war_sellers.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def income():
    q = calc("price_war_offers.csv"); s = {r["chip"]: r for r in calc("price_war_summary.csv")}; H = 4.9; fig, axs = K.plt.subplots(1, 2, figsize=(9.6, H), sharey=True); fig.subplots_adjust(top=.74, bottom=.14, left=.07, right=.98, wspace=.06); alt = []
    fig.text(.03, 1 - .32 / H, "The same price list feeds the new chip and starves the old one", fontsize=14.5, fontweight="bold", va="center")
    fig.text(.03, 1 - .62 / H, "Dollars that one full hour of a chip brings at each of 72 offers of one model, cheapest offer on the left", fontsize=10.5, color=C.INK2, va="center")
    for ax, c in zip(axs, ("B200", "H200")):
        v = sorted(float(r[f"{c.lower()}_income_usd_per_hour"]) for r in q); rent = float(s[c]["rent_usd_per_hour"]); up = sum(x > rent for x in v)
        ax.bar(range(len(v)), [min(x, 60) for x in v], width=.8, color=[M if x > rent else C.WAIT for x in v]); ax.axhline(rent, color=C.INK, lw=1.6, ls=(0, (5, 3))); ax.annotate(f"rent \\${rent:.2f}", (1, rent), xytext=(4.5, 21), fontsize=10.5, fontweight="bold", ha="center", arrowprops=dict(arrowstyle="-", color=C.INK, lw=1.2))
        ax.set_title(f"{c}: {up} of {len(v)} offers bring more than the rent", loc="left", fontsize=11, fontweight="bold"); ax.set_xticks([]); ax.set_ylim(0, 62); ax.set_yticks([0, 20, 40, 60], ["0", "\\$20", "\\$40", "\\$60"]); ax.grid(axis="x", visible=False)
        m = float(s[c]["income_at_the_makers_price"]); ax.annotate(f"at the maker's price\n\\${m:.2f}", (min(range(len(v)), key=lambda i: abs(v[i] - m)), m), xytext=(30, 33), fontsize=10, ha="center", arrowprops=dict(arrowstyle="-", color=C.INK2, lw=1)); alt.append(f"{c}: rent {rent} dollars, {up} of {len(v)} offers bring more, {m} at the maker's price")
    K.save(fig, "charts/pricewar-income.svg", "Source: offers of DeepSeek V4.1 Flash 1214 on OpenRouter, 31 December 2026; work of each chip from InferenceX, December 2026, about 190 tokens a second for each user; rent at DeepInfra. Our calculation, scripts/calc/price_war.py: a chip that is never idle. Bars above \\$60 are cut.",
           "Income of a full chip-hour at 72 list prices", "; ".join(alt))


if __name__ == "__main__":
    income()
