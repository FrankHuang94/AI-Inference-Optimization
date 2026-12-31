"""Pictures for page 5.3: where the margin goes."""
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc, esc

M = calc("chain_margins.csv"); S = calc("chain_margin_series.csv")


def op(company, start=""):
    q = [r for r in M if r["company"] == company and r["what"].startswith(start) and r["operating_margin_pct"]]
    return float(q[0]["operating_margin_pct"])


# 1 the chain today
L = [("Micron, memory", op("Micron", "whole"), C.MEMORY), ("SK hynix, memory", op("SK hynix"), C.MEMORY), ("Samsung, chip division", op("Samsung"), C.MEMORY), ("NVIDIA, AI chips", op("NVIDIA", "whole"), C.COMPUTE), ("TSMC, chip factory", op("TSMC"), C.INK2), ("ASML, machines for factories", op("ASML"), C.INK2),
     ("AWS, large cloud", op("Amazon AWS"), C.NETWORK), ("Google Cloud", op("Google Cloud"), C.NETWORK), ("AMD, whole company", op("AMD", "whole"), C.COMPUTE), ("Supermicro, servers", op("Supermicro"), C.INK2), ("CoreWeave, rents out AI chips", op("CoreWeave"), C.MONEY), ("Nebius, rents out AI chips *", op("Nebius"), C.MONEY), ("Anthropic, model maker", op("Anthropic", "revenue less \"cost"), C.BAD)]
L = L[::-1]; TITLE = "Memory and the leading AI chip keep the most, landlords the least"; n = len(L); fig, ax = K.figure(TITLE, "From the model maker at the top down to memory. Operating profit left of 100 dollars of sales, autumn 2026", h=6.6, left=.33, bottom=.09, top=.87)
for i, (lab, v, c) in enumerate(reversed(L)):
    ax.barh(i, v, height=.62, color=c); ax.text(max(v, 0) + 1.2, i, f"{v:.0f}" if abs(v) >= 10 else f"{v:.1f}", va="center", fontweight="bold", fontsize=10.8)
ax.axvline(0, color=C.INK2, lw=1); ax.set_yticks(range(n), [q[0] for q in reversed(L)]); ax.set_xticks([]); ax.grid(False); ax.set_xlim(-6, 96); [ax.spines[k].set_visible(False) for k in ("bottom", "left")]
ax.text(95, n - 1.1, "Baseten, Fireworks, Together, DeepInfra,\nModal and fal publish no margin.", ha="right", va="center", fontsize=10, color=C.INK2)
K.save(fig, "charts/margin-chain.svg", "Source: company accounts, periods from July to December 2026, data/calc/chain_margins.csv. Before interest and taxes. Anthropic: nine months. * A third of Nebius' sales was a one-off; without it about minus 42 (ours). Left out: Microsoft, Broadcom, Arista, Oracle, Dell, in the same table.", TITLE,
       "Bar chart of operating margins: " + ", ".join(f"{a} {v:g}%" for a, v, _ in L) + ". The best-known hosts of open models publish none.")

# 2 one firm, several margins
B = lambda subj, name: float(next(r["figure_pct"] for r in calc("margin_conflicts.csv") if r["subject"] == subj and r["name_of_the_figure"].startswith(name)))
rows = [("OpenAI, one month of 2025", [(B("OpenAI", "compute margin"), C.GOOD, "o", "70")]), ("OpenAI, the year 2025", [(42.6, C.DRAFT, "s", "43"), (33, C.MONEY, "D", "33")]), ("Anthropic, nine months of 2026", [(85.5, C.DRAFT, "s", "_85"), (43.4, C.MONEY, "D", "_43"), (-3.8, C.BAD, "X", "_-4")]),
        ("CoreWeave, third quarter 2026", [(67.7, C.DRAFT, "s", "68"), (21, C.MONEY, "D", "21"), (5.7, C.BAD, "X", "6"), (-17.5, C.INK, "v", "-17.5")]), ("Nebius, third quarter 2026", [(77.6, C.DRAFT, "s", "78"), (41.4, C.MONEY, "D", "41"), (5.1, C.BAD, "X", "5")]),
        ("Cerebras' cloud, third quarter 2026", [(46.9, C.GOOD, "o", "47"), (24.3, C.DRAFT, "s", "24")])]
Z.dots("charts/margin-names.svg", "One firm, up to four margins", "Percent of sales that is left. In each row a mark counts more costs than the one to its right", rows, "Source: accounts, prospectuses and press, 2025 and 2026, data/calc/margin_conflicts.csv, grades A to E. OpenAI's 70 is of October 2025, from one source. Its operating loss of 2025 (minus 160) is off the chart. A third of Nebius' sales was a one-off.",
       "Dot chart. OpenAI: 70 for paying users only in October 2025, 43 by its accounts for the year and 33 by a leak. Anthropic, nine months of 2026: 85 by its line cost of revenue, 43 after all computing, minus 4 after all operating costs. CoreWeave: 68 before the wear of chips, 21 after it, 6 after all operating costs, minus 17.5 after interest. Nebius 78, 41 and 5. Cerebras' cloud 47 by its own count, 24 by the rules.",
       left=.33, ticks=[-25, 0, 25, 50, 75, 100], fmt=lambda v: f"{v:g}%", legend=[(C.GOOD, "o", "own rule"), (C.DRAFT, "s", "line \"cost of revenue\""), (C.MONEY, "D", "main cost added"), (C.BAD, "X", "all operating costs"), (C.INK, "v", "interest too")])

# 3 margins by quarter
fig, ax = K.figure("Memory overtook the chip maker, and the landlord stayed near zero", "Operating profit left of 100 dollars of sales, by quarter", h=4.7, right=.80, bottom=.13, top=.83)
from datetime import date
for who, col in (("SK hynix", C.MEMORY), ("NVIDIA", C.COMPUTE), ("CoreWeave", C.MONEY)):
    q = [(date.fromisoformat(r["period_end"]), float(r["operating_margin_pct"])) for r in S if r["company"] == who and r["operating_margin_pct"] and "guidance" not in r["quarter"]]
    ax.plot(*zip(*q), color=col, marker="o", ms=5); ax.annotate(f"{who} {q[-1][1]:.0f}", q[-1], xytext=(9, 0), textcoords="offset points", va="center", fontweight="bold", fontsize=11, color=C.INK)
q = [(date.fromisoformat(r["period_end"]), float(r["after_interest_pct"])) for r in S if r["company"] == "CoreWeave" and r["after_interest_pct"]]; ax.plot(*zip(*q), color=C.MONEY, ls=(0, (2, 3)), lw=1.8); ax.annotate(f"after interest {q[-1][1]:.1f}", q[-1], xytext=(9, 0), textcoords="offset points", va="center", fontsize=10.5, color=C.INK2)
ax.axhline(0, color=C.INK2, lw=1); ax.yaxis.set_major_formatter(lambda v, _: f"{v:g}%"); ax.set_ylim(-40, 92)
K.save(fig, "charts/margin-quarters.svg", "Source: quarterly accounts, January 2025 to October 2026, data/calc/chain_margin_series.csv, grade A. NVIDIA's quarters end about a month later. Its dip in April 2025 is a write-off of chips for China.", "Memory overtook the chip maker, and the landlord stayed near zero",
       "Line chart by quarter from early 2025 to autumn 2026. SK hynix rises from 42% to 80%. NVIDIA goes from 61% over 49% to 67%. CoreWeave stays between minus 7% and 6%, and between minus 33% and minus 17.5% after interest.")

# 4 one dollar
D = calc("one_dollar_model.csv"); P = {"Host": C.INK2, "Inte": C.BAD, "NVID": C.COMPUTE, "Buil": C.NETWORK, "Powe": C.WAIT, "Clou": C.MONEY, "Memo": C.MEMORY, "TSMC": C.INK3, "Othe": C.GRID}
TITLE = "Of a customer's dollar NVIDIA keeps about 12 cents, memory under 2"; n = len(D); fig, ax = K.figure(TITLE, "A sketch for a host that rents its chips. The first nine pieces add up to 100 cents. Lines show the range", h=5.5, left=.47, bottom=.11, top=.855)
for i, r in enumerate(reversed(D)):
    y = i + (.0 if i == 0 else .45); v, a, b = (float(r[k]) for k in ("cents_middle", "cents_low", "cents_high")); ax.barh(y, v, height=.58, color=P[r["who"][:4]], alpha=.55 if i == 0 else 1); ax.plot([a, b], [y, y], color=C.INK, lw=1.6, solid_capstyle="butt"); ax.text(max(b, v) + 1.2, y, f"{v:.0f}" if v >= 3 else f"{v:.1f}", va="center", fontweight="bold", fontsize=11)
ax.set_yticks([i + (.0 if i == 0 else .45) for i in range(n)], [r["who"] + (" (not in the sum)" if i == n - 1 else "") for i, r in enumerate(D)][::-1]); ax.set_xticks([]); ax.grid(False); ax.set_xlim(0, 70); ax.spines["bottom"].set_visible(False)
K.save(fig, "charts/margin-dollar.svg", "Source: our model, scripts/calc/one_dollar.py, from accounts of CoreWeave, NVIDIA, SK hynix and TSMC (2026) and outside estimates for the first step. Grade E.", TITLE,
       "Bars with ranges. " + "; ".join(f"{r['who']}: {r['cents_middle']} cents, {r['cents_low']} to {r['cents_high']}" for r in D) + ".")

# 5 which costs are in a margin
X, O, Q = ("counted", "", C.BAD), ("left out", "", None), ("a part", "", C.DRAFT)
Z.grid("svg/margin-rules.svg", "Read the list of costs before the number", "Which costs each public figure takes off", "Grid of six figures and five kinds of cost. OpenAI's 70 counts paying users only. OpenAI's 33 probably adds free users. Anthropic's 85 counts paying customers. Anthropic's 43 counts all computing with training, but not staff or the cut of the clouds. CoreWeave's 68 leaves out the wear of its chips. An operating margin leaves out interest, taxes and changes in the value of notes and shares.",
       ["Serving those who pay", "Serving for free", "Training", "Staff and the rest", "Wear of own chips"],
       [("OpenAI 70", "October 2025", [X, O, O, O, ("rented", "", None)]), ("OpenAI 33", "2025, not defined", [X, ("probably", "", C.DRAFT), O, O, ("rented", "", None)]), ("Anthropic 85", "nine months of 2026", [X, O, O, Q, ("mostly rented", "", None)]), ("Anthropic 43", "nine months of 2026", [X, X, X, O, ("mostly rented", "", None)]),
        ("CoreWeave 68", "third quarter 2026", [("its customers'", "", None), ("none", "", None), ("its customers'", "", None), Q, O]), ("Operating margin", "any firm", [X, X, X, X, X])],
       "Source: definitions in data/calc/margin_conflicts.csv, 2025 and 2026, grades A to E.", first=175)
