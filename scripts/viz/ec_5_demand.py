"""Pictures for page 5.5: demand."""
from datetime import date
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc, esc

W = [r for r in calc("openrouter_weekly.csv") if r["price_usd_per_mtok"]]; d = [date.fromisoformat(r["week_starting"]) for r in W]; p0 = float(W[0]["price_usd_per_mtok"])
S = [("Tokens", [float(r["paid_tokens_index_5jan2026_1"]) for r in W], C.COMPUTE), ("Money", [float(r["spend_index_5jan2026_1"]) for r in W], C.MONEY), ("Price of a token", [float(r["price_usd_per_mtok"]) / p0 for r in W], C.INK2)]
fig, ax = K.figure("Until July money followed the tokens. Then the price fell away", "Paid use on the marketplace OpenRouter by week, first week of January 2026 = 1. Each step up doubles", h=5.0, left=.07, right=.80, bottom=.12, top=.83)
for n, v, c in S:
    ax.plot(d, v, color=c); ax.annotate(f"{n}: {v[-1]:.0f} times" if v[-1] > 10 else f"{n}: {v[-1]:.1f} times" if v[-1] > 1 else f"{n}: {v[-1]:.2f}", (d[-1], v[-1]), xytext=(7, 0), textcoords="offset points", va="center", fontweight="bold", fontsize=10.5)
ax.axvline(date(2026, 7, 13), color=C.INK2, lw=1.2, ls=(0, (5, 4))); ax.text(date(2026, 7, 10), 60, "13 July", ha="right", fontsize=10, color=C.INK2)
ax.set_yscale("log", base=2); ax.yaxis.set_major_locator(K.matplotlib.ticker.FixedLocator([.125, .25, .5, 1, 2, 4, 8, 16, 32, 64])); ax.yaxis.set_major_formatter(lambda v, _: f"{v:g}"); ax.set_ylim(.11, 80); ax.xaxis.set_major_formatter(K.matplotlib.dates.DateFormatter("%b")) if hasattr(K.matplotlib, "dates") else None
K.save(fig, "charts/demand-openrouter.svg", "Source: data file of OpenRouter's State of AI 2026, through the week of 23 November 2026, data/calc/openrouter_weekly.csv, grade C. Paid use only, stored text counted.", "Until July money followed the tokens. Then the price fell away",
       f"Three lines on a doubling scale from January to November 2026. Tokens rise {S[0][1][-1]:.0f} times, money {S[1][1][-1]:.1f} times, the price of a token falls to {S[2][1][-1]:.2f} of its start. Until 13 July tokens and money rise together. After that money grows more slowly.")

# two phases on two panels
V = {r["pv_id"]: r for r in calc("price_volume.csv")}; g = lambda i, k: float(V[i][k])
L = [("OpenRouter, 5 January to 13 July", "dm-pv-or-h1"), ("OpenRouter, 13 July to 23 November", "dm-pv-or-h2"), ("Firms at Ramp, January to July", "dm-pv-ramp-h1"), ("Firms at Ramp, July to November", "dm-pv-ramp-h2"), ("One model, half off, then 90% off", "dm-pv-luna")]
Z.dots("charts/demand-phases.svg", "From July on, the lower price went mostly into more tokens", "How many times as much as at the start of each period. Left of 1 means less", [(n, [(g(i, "price_ratio"), C.INK2, "D", f"{g(i, 'price_ratio'):.2g}"), (g(i, "spend_ratio"), C.MONEY, "s", f"_{g(i, 'spend_ratio'):.2g}" + (f" to {g(i, 'spend_ratio_high'):.2g}" if V[i]["spend_ratio_high"] else "")), (g(i, "tokens_ratio"), C.COMPUTE, "o", f"{g(i, 'tokens_ratio'):.2g}")]) for n, i in L],
       "Source: OpenRouter; Ramp, through a copy of its data by Agentic Assets of 2 December 2026; OpenRouter's test with GPT-5.6 Luna, July and August 2026; data/calc/price_volume.csv, grade C.", "Dot chart. " + "; ".join(f"{n}: price {g(i, 'price_ratio'):.2g}, money {g(i, 'spend_ratio'):.2g}{' to 2.3' if i == 'dm-pv-luna' else ''}, tokens {g(i, 'tokens_ratio'):.2g}" for n, i in L) + ".",
       left=.33, log=True, ticks=[.1, .25, .5, 1, 2, 4, 8, 16], legend=[(C.INK2, "D", "price of a token"), (C.MONEY, "s", "money spent"), (C.COMPUTE, "o", "tokens")])

# why the price of a token fell
P = calc("price_fall_openrouter.csv"); Z.bars("charts/demand-why.svg", "On OpenRouter the average token became another, cheaper token", "Points of the January price, January to 9 November 2026. In all it fell from 88 to 17 cents a million", [(r["driver"], abs(float(r["points_of_the_january_price"])), C.MONEY if float(r["points_of_the_january_price"]) < 0 else C.WAIT, (f"{float(r['points_of_the_january_price']):+.1f}" if abs(float(r["points_of_the_january_price"])) < 1 else f"{float(r['points_of_the_january_price']):+.0f}") + (f"   {r['what_changed']}" if r["what_changed"] else "")) for r in P],
       "Source: OpenRouter, State of AI 2026, its own division of the fall, data/calc/price_fall_openrouter.csv, grade C.", "Bars: " + "; ".join(f"{r['driver'].lower()} {float(r['points_of_the_january_price']):+.1f} points" for r in P) + ".", left=.33, xmax=47)

# a good that had both phases
E = [(int(r["decade"]), -float(r["price_elasticity"])) for r in calc("light_elasticity.csv") if r["price_elasticity"]]
fig, ax = K.figure("The same good can have both phases, a century apart", "Light in Britain: how strongly use answered to a price 1% lower, in percent", h=4.3, left=.08, right=.95, bottom=.13, top=.80)
ax.axhspan(0, 1, color=C.TINT[C.WAIT], zorder=0); ax.plot(*zip(*E), color=C.DRAFT, marker="o", ms=4.5); ax.axhline(1, color=C.INK2, lw=1.2, ls=(0, (5, 4)))
ax.text(1752, 1.88, "above 1: cheaper light, more money spent on light", fontsize=10.5); ax.text(1752, .12, "below 1: cheaper light, less money spent", fontsize=10.5); ax.set_ylim(0, 2.1); ax.set_xlim(1745, 2012)
K.save(fig, "charts/demand-light.svg", "Source: Fouquet and Pearson, 2012, table 3, moving windows of 50 years, data/calc/light_elasticity.csv, grade B.", "The same good can have both phases, a century apart",
       f"Line by decade from {E[0][0]} to {E[-1][0]}. The answer to price lies above 1 for most of the time until about 1890, peaks at {max(v for _, v in E):.1f}, and stays below 1 after 1900.")

# China
T = [r for r in calc("tokens_over_time.csv") if r["organization"] == "China, all firms" and r["scope"] == "National total"]
lab = ["early 2024", "early 2025", "mid-2025", "end of 2025", "March 2026", "June 2026", "Nov. 2026"]; v = [float(r["trillion_per_day"]) for r in T]; assert len(v) == 7; when = [date(2024, 1, 31), date(2025, 1, 31), date(2025, 6, 30), date(2025, 12, 31), date(2026, 3, 31), date(2026, 6, 15), date(2026, 11, 30)]; other = next(float(r["trillion_per_day"]) for r in calc("tokens_over_time.csv") if r["token_id"] == "dm-tok-cnr-2606")
fig, ax = K.figure("China's official count, with a break in 2026", "Trillion tokens a day. Each step up is ten times as much. Dashed: the rule may have changed", h=4.2, left=.08, right=.97, bottom=.17, top=.82); ax.plot(when[:5], v[:5], color=C.COMPUTE, marker="o", ms=7); ax.plot(when[4:6], v[4:6], color=C.COMPUTE, ls=(0, (4, 3))); ax.plot(when[5:], v[5:], color=C.COMPUTE, marker="o", ms=7); ax.scatter([when[5]], [other], s=70, facecolors="white", edgecolors=C.INK2, linewidths=1.8, zorder=4); ax.annotate(f"{other:g}, state radio for June", (when[5], other), xytext=(9, -9), textcoords="offset points", fontsize=10, color=C.INK)
for i, x in enumerate(v):
    ax.annotate(f"{x:,g}", (when[i], x), xytext=(-4 if i > 3 else 0, 9), textcoords="offset points", ha="right" if i > 3 else "center", fontweight="bold", fontsize=11)
ax.set_yscale("log"); ax.set_ylim(.05, 6000); ax.set_xlim(date(2023, 12, 1), date(2027, 1, 15)); ax.set_xticks([date(y, 1, 1) for y in (2024, 2025, 2026, 2027)], ["2024", "2025", "2026", "2027"]); ax.yaxis.set_major_formatter(lambda y, _: f"{y:,g}"); ax.yaxis.set_minor_locator(K.matplotlib.ticker.NullLocator())
K.save(fig, "charts/demand-china.svg", "Source: National Data Administration of China, survey of April 2026 and later statements, data/calc/tokens_over_time.csv, grade B. State radio gives 175 for June 2026, so the rule may have become wider during that year.", "China's official count, with a break in 2026",
       "Line on a multiplying scale: " + ", ".join(f"{a} {b:,g}" for a, b in zip(lab, v)) + f" trillion tokens a day. A second count for June 2026 gives {other:g}.")
