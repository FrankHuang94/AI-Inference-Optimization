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
        m = float(s[c]["income_at_the_makers_price"]); ax.annotate(f"at the maker's price,\ncheap hours: \\${m:.2f}", (min(range(len(v)), key=lambda i: abs(v[i] - m)), m), xytext=(30, 33), fontsize=10, ha="center", arrowprops=dict(arrowstyle="-", color=C.INK2, lw=1)); alt.append(f"{c}: rent {rent} dollars, {up} of {len(v)} offers bring more, {m} at the maker's price")
    K.save(fig, "charts/pricewar-income.svg", "Source: offers of DeepSeek V4.1 Flash 1214 on OpenRouter, 31 December 2026; work of each chip from InferenceX, December 2026, nine of ten users get about 150 tokens a second or more; rent at DeepInfra. Our calculation, scripts/calc/price_war.py: a chip that is never idle. Bars above \\$60 are cut.",
           "Income of a full chip-hour at 72 list prices", "; ".join(alt))


def sellers():
    q = calc("price_war_sellers.csv"); rows = []; order = (("independent", "Still independent, still sell the models of others", G), ("maker", "Maker that now also sells the models of others", N), ("cloud", "Part of a large cloud, goes on", N), ("bought", "Bought, or emptied by a license", X), ("left", "Left this trade from 2024 on, came back in 2026", C.WAIT), ("silent", "No sign of life", C.WAIT))
    for k, name, c in order:
        z = [r for r in q if r["fate_kind"] == k]
        for i in range(0, len(z), 3):
            rows.append((f"{name} ({len(z)})" if i == 0 else " ", [(r["seller"], r["short"], c) for r in z[i:i + 3]]))
    Z.layers("svg/pricewar-sellers.svg", f"Of {len(q)} sellers of 2023 three have done the same thing without a break", "Everybody who sold Llama 2 70B or Mixtral by the token or the second to the public in 2023, by our three lists", "; ".join(f"{r['seller']}: {r['short']}" for r in q), rows,
             "Source: data/calc/price_war_sellers.csv, with a link for each; lists of October 2023 to January 2024. State: 31 December 2026.", first=214)


def margin():
    q = calc("price_war_margin.csv"); H = 4.2; v = [float(r["gross_margin_pct"]) for r in q]; fig, ax = K.figure("One seller's books: the margin came back above zero, not to where it was", "What was left of 100 yuan of sales after the direct costs: Zhipu, models sold through its interface", h=H, left=.05, bottom=.2, top=.78, right=.98)
    for i, x in enumerate(v):
        ax.bar(i, x, width=.6, color=G if x > 0 else B); ax.text(i, x + (3 if x >= 0 else -3), f"{x:g}", ha="center", va="bottom" if x >= 0 else "top", fontweight="bold")
    ax.axhline(0, color=C.INK, lw=1.2); ax.axvspan(2.5, 4.5, color=C.PANEL, zorder=0); ax.text(3.5, 62, "after the cuts\nof May 2024", ha="center", fontsize=10, color=C.INK2)
    ax.set_xticks(range(len(q)), [r["period"].replace("first half of ", "1st half\n").replace("second half of ", "2nd half\n") for r in q], fontsize=9.8); ax.set_yticks([]); ax.set_ylim(-26, 90); ax.grid(False); ax.spines["left"].set_visible(False); ax.spines["bottom"].set_visible(False); ax.tick_params(axis="x", pad=4)
    K.save(fig, "charts/pricewar-margin.svg", "Source: Zhipu (today Z.ai), prospectus of 30 December 2025, annual results of 31 March 2026 and half-year results of 31 August 2026, grade A; the two second halves are our subtraction, data/calc/price_war_margin.csv. It sells its own models, and sales were small until 2025.", "Gross margin of one seller of tokens, 2022 to 2026", "; ".join(f"{r['period']}: {r['gross_margin_pct']}" for r in q))


def offers():
    q = [r for r in calc("price_round_offers.csv") if r["tokens_per_s"]]; H = 4.9; fig, ax = K.figure("The newest round: one model, 48 sellers, and prices 44 times apart", "Each dot is an offer of DeepSeek V4.1 Flash 1214. The larger the dot, the more requests it got in half an hour", h=H, left=.09, bottom=.17, top=.82); tot = sum(float(r["requests_30min"]) for r in q); alt = []
    name = {"baidu": ("Baidu", -9, -17), "together/spot": ("Together, spare capacity", 34, 17), "morph/fp8": ("Morph", 8, -18), "deepseek": ("the maker, dear hours", 16, -17), "inferact-vllm/fast": ("Inferact, fast lane", -34, 12), "chutes/fp8": ("Chutes", 0, -15), "deepinfra/fp8": ("DeepInfra", 14, -19)}
    for r in q:
        x, y, s = float(r["cents_per_call"]), float(r["tokens_per_s"]), float(r["requests_30min"]) / tot; hot = r["offer"] in name
        ax.scatter([x], [y], s=26 + 5200 * s, color=M if r["offer"] == "deepseek" else N, alpha=.9 if hot else .4, edgecolors="white", linewidths=.8, zorder=3 if hot else 2)
        if hot:
            t, dx, dy = name[r["offer"]]; ax.annotate(t, (x, y), xytext=(dx, dy), textcoords="offset points", fontsize=9.6, fontweight="bold", ha="center"); alt.append(f"{t}: {x:.3f} cents a call, {y:g} tokens a second, {100 * s:.1f}% of requests")
    ax.set_xscale("log"); ax.set_yscale("log"); F = K.matplotlib.ticker; ax.xaxis.set_major_locator(F.FixedLocator([.05, .1, .2, .5, 1, 2])); ax.xaxis.set_major_formatter(lambda v, _: f"{v:g}¢"); ax.xaxis.set_minor_locator(F.NullLocator()); ax.yaxis.set_major_locator(F.FixedLocator([50, 100, 200, 400, 800])); ax.yaxis.set_major_formatter(lambda v, _: f"{v:g}"); ax.yaxis.set_minor_locator(F.NullLocator())
    ax.set_xlabel("price of one agent's call, in cents. The scale multiplies", fontsize=10); ax.set_ylabel("tokens a second", fontsize=10); ax.set_xlim(.033, 2.6); ax.set_ylim(28, 1100)
    K.save(fig, "charts/pricewar-offers.svg", "Source: OpenRouter's page of the model, 31 December 2026, 03:37 UTC, grade A; data/calc/price_round_offers.csv. A call: 94,000 tokens read, 91% of them from a cache, 1,000 written.", "Price and speed of the offers of one model", "; ".join(alt))


def weekly():
    q = calc("price_weekly.csv"); H = 4.0; fig, ax = K.figure("Three of four models got cheaper within weeks. The newest one began cheap", "Middle price of one agent's call, by week, where the first week is 100", h=H, left=.07, bottom=.14, top=.8, right=.78); alt = []; import datetime as D
    d = lambda s: D.date.fromisoformat(s); col = {"DeepSeek V4.1 Flash": C.WAIT, "DeepSeek V4.1 Flash 1017": M, "GLM-5.3-Flash": N, "DeepSeek V4.1 Flash 1214": X}
    for m, c in col.items():
        z = [r for r in q if r["model"] == m]; b = float(z[0]["middle"]); x = [d(r["date"]) for r in z]; y = [100 * float(r["middle"]) / b for r in z]; ax.plot(x, y, color=c, lw=2.4, marker="o", ms=4.5); ax.annotate(f"{m.replace('DeepSeek ', '')}\n{y[-1]:.0f}, {z[-1]['offers']} offers", (x[-1], y[-1]), xytext=(9, {"GLM-5.3-Flash": -14, "DeepSeek V4.1 Flash": -20, "DeepSeek V4.1 Flash 1214": 2}.get(m, -8)), textcoords="offset points", fontsize=9.8, fontweight="bold"); alt.append(f"{m}: {b:.3f} cents on {z[0]['date']} with {z[0]['offers']} offers, {float(z[-1]['middle']):.3f} on {z[-1]['date']} with {z[-1]['offers']}")
    ax.set_ylim(0, 112); ax.set_yticks([0, 50, 100]); ax.xaxis.set_major_locator(K.matplotlib.dates.MonthLocator()); ax.xaxis.set_major_formatter(K.matplotlib.dates.DateFormatter("%b")); ax.grid(axis="x", visible=False)
    K.save(fig, "charts/pricewar-weekly.svg", "Source: price histories on OpenRouter, October to December 2026, data/calc/price_weekly.csv, grade A. Only offers that still stand have a history, so sellers that gave up are missing.", "Middle price of four open models by week", "; ".join(alt))


if __name__ == "__main__":
    income(); margin(); offers(); weekly(); sellers()
