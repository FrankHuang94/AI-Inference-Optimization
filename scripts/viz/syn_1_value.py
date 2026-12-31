"""Pictures for page 6.1: which layer captures value."""
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc, esc

M = calc("chain_margins.csv"); V = {r["company"]: r for r in calc("value_capture.csv")}; T = calc("tolls.csv")
row = lambda layer, who, what, col="operating_margin_pct": next(float(r[col]) for r in M if r["layer"] == layer and r["company"] == who and r["what"].startswith(what) and r[col])
rev = lambda layer, who, what: next(float(r["revenue_usd_m"]) for r in M if r["layer"] == layer and r["company"] == who and r["what"].startswith(what) and r["operating_margin_pct"])

# 1 money, not percent
P = [("Three makers of memory", sum(rev(a, b, c) * row(a, b, c) / 1e5 for a, b, c in (("memory", "SK hynix", "whole"), ("memory", "Micron", "whole"), ("foundry", "Samsung", "chip division"))), C.MEMORY), ("NVIDIA, AI chips", rev("AI chips", "NVIDIA", "whole") * row("AI chips", "NVIDIA", "whole") / 1e5, C.COMPUTE),
     ("Microsoft, cloud and Office segment", rev("large cloud", "Microsoft", "segment") * row("large cloud", "Microsoft", "segment") / 1e5, C.INK2), ("TSMC, the factory", rev("foundry", "TSMC", "whole") * row("foundry", "TSMC", "whole") / 1e5, C.COMPUTE), ("Broadcom, chips and software", rev("AI chips", "Broadcom", "whole") * row("AI chips", "Broadcom", "whole") / 1e5, C.COMPUTE), ("AWS, a large cloud", rev("large cloud", "Amazon AWS", "whole") * row("large cloud", "Amazon AWS", "whole") / 1e5, C.INK2), ("Google Cloud", rev("large cloud", "Google Cloud", "whole") * row("large cloud", "Google Cloud", "whole") / 1e5, C.INK2), ("Design software, two leaders", sum(rev("design software", a, "whole") * row("design software", a, "whole") / 1e5 for a in ("Synopsys", "Cadence")), C.NETWORK),
     ("CoreWeave, a chip cloud", rev("chip cloud", "CoreWeave", "whole") * row("chip cloud", "CoreWeave", "whole") / 1e5, C.MONEY), ("Anthropic, a model maker", 17.0 * -3.3 / 100, C.BAD)]
Z.bars("charts/value-pool.svg", "The money is made in memory and in the AI chip", "Operating profit in the last quarter reported, in billions of dollars. All sales of each firm, not only those for AI", [(a, max(v, 0.001), c, f"${v:.1f} billion" if v >= 0 else f"minus ${-v:.1f} billion") for a, v, c in P],
       "Source: quarterly accounts, July to December 2026, data/calc/chain_margins.csv, grades A to E; the products are ours. Memory: SK hynix, Micron and Samsung's chip division, which also makes other chips.", "Bars. " + "; ".join(f"{a} {v:.1f} billion dollars" for a, v, _ in P) + ".", left=.33)

# 2 three tests
# The rule for the marks stands on the page: scarce = buyers wait or pay more today; gate = a buyer cannot go round it; rival = one maker, two to four, more or a free one
Y, N, H = ("yes", C.GOOD), ("no", C.BAD), ("in part", C.DRAFT); cell = lambda k, t: (k[0], t, k[1])
Z.grid("svg/value-tests.svg", "Three things have kept a margin in chips. Who has them today?", "Our reading of the facts in Parts 3 to 5", "Grid of eight layers and three tests. Memory, the leading AI chip and the newest factory are scarce. Only design software is a full gate. No layer is without a rival; four have two to four large ones. Hosts of open models and free engines pass none.",
       ["Is it scarce today?", "Can a buyer not go round it?", "Is there no rival?"], [
           ("Memory", "keeps 72 to 83 of 100", [cell(Y, "short; prices still rise"), cell(N, "three make the same part"), cell(H, "three large makers")]),
           ("The leading AI chip", "67", [cell(Y, "more orders than chips"), cell(H, "its closed kernels"), cell(H, "large ones: AMD, Google, Amazon")]),
           ("The newest factory", "59", [cell(Y, "demand far above supply"), cell(H, "for the fastest chips"), cell(H, "Samsung, Intel, soon Rapidus")]),
           ("Design software", "13 to 26", [cell(N, "a copy costs nothing"), cell(Y, "factories accept few tools"), cell(H, "three hold 85%")]),
           ("Chip cloud", "5 to 6 *", [cell(H, "passes on a shortage"), cell(N, "any of them will do"), cell(N, "80 rent out the H100")]),
           ("Host of open models", "not published", [cell(N, "prices fall"), cell(N, "standard interface"), cell(N, "48 sell one model")]),
           ("Engine and tools", "mostly free", [cell(N, "a copy costs nothing"), cell(N, "changed within weeks"), cell(N, "two good ones are free")]),
           ("Closed model", "a loss, so far", [cell(H, "only the best of the day"), cell(H, "for the hardest jobs"), cell(N, "free ones do many jobs")])],
       "Source: this repo's judgment, December 2026; figures from pages 3.9, 4.5.4, 4.6.5, 5.3 and 5.6. Operating profit of each 100 dollars of sales, last quarter; Anthropic for nine months. * A third of Nebius' sales was a one-off.", first=196, rowh=46)

# 3 tolls
L = [("Design software, blocks, services", "of world chip sales", [1.37, 2.67], C.INK2), ("Arm's royalty, core to block", "of a chip's price", [5, 10], C.INK2), ("Red Hat, Linux to whole platform", "of an H100-hour at Amazon", [.7, 10.8], C.COMPUTE), ("NVIDIA's software license", "of an H100-hour at Amazon", [7.5, 14.5], C.COMPUTE), ("OpenRouter", "of the money paid in", [5.5], C.NETWORK), ("Large clouds, for selling Claude", "of sales on the shelf", [16], C.MONEY), ("Anyscale, in the customer's cloud", "of the machine's price", [25], C.NETWORK)]
for *_, v, _c in L:
    assert all(any(abs(float(t["toll_pct"]) - x) < .05 for t in T) for x in v), v
fig, ax = K.figure("A toll for software is small, in chips and in inference", "What the seller of software, a design or a shelf takes, in percent", h=5.0, left=.40, right=.95, bottom=.10, top=.84); n = len(L)
for i, (a, b, v, c) in enumerate(L):
    y = n - 1 - i
    if len(v) > 1:
        ax.plot(v, [y, y], color=C.GRID, lw=7, solid_capstyle="round", zorder=1)
    ax.scatter(v, [y] * len(v), s=95, color=c, edgecolors="white", zorder=3); ax.text(v[-1] + .8, y, " to ".join(f"{x:g}" for x in v) + "%", va="center", fontweight="bold", fontsize=11)
    ax.text(-.01, y + .14, a, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=11.5, fontweight="bold"); ax.text(-.01, y - .24, b, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=10, color=C.INK2)
ax.set_yticks([]); ax.set_xlim(-.6, 30); ax.set_ylim(-.6, n - .4); ax.grid(axis="y", visible=False); ax.xaxis.set_major_formatter(lambda v, _: f"{v:g}%")
K.save(fig, "charts/value-tolls.svg", "Source: price lists, accounts and press, 2025 and 2026, data/calc/tolls.csv, grades A to E; shares by our division. Arm: an example of its finance chief, license fees come on top. The bases differ, so compare the size and not the rank.", "A toll for software is small, in chips and in inference", "Ranges of tolls in percent. " + "; ".join(f"{a}: {' to '.join(map(str, v))} percent {b}" for a, b, v, _ in L) + ".")

# 4 what the stock market pays
fig, ax = K.figure("The market does not take today's margin as a promise", "Value of all shares for one dollar of sales at the pace of the last quarter, against the operating margin", h=5.4, left=.09, right=.97, bottom=.17, top=.84)
place = {"NVIDIA": (9, -3, "left"), "SK hynix": (-9, 2, "right"), "Micron": (0, 11, "center"), "TSMC": (-9, -4, "right"), "Broadcom": (9, 0, "left"), "AMD": (9, 0, "left"), "Anthropic": (10, 0, "left"), "CoreWeave": (9, -3, "left"), "Nebius": (-9, 0, "right"), "Synopsys": (9, 0, "left"), "Cadence": (9, -4, "left"), "Arm": (10, 0, "left"), "GlobalFoundries": (9, -3, "left")}
for who, (dx, dy, ha) in place.items():
    r = V[who]; x, y = float(r["operating_margin_pct"]), float(r["value_to_sales"]); c = {"memory": C.MEMORY, "AI chips": C.COMPUTE, "AI chips and software": C.COMPUTE, "chips": C.COMPUTE, "foundry": C.COMPUTE, "chip cloud": C.MONEY, "model maker": C.BAD}.get(r["kind_of_business"], C.INK2)
    ax.scatter([x], [y], s=95, color=c, edgecolors="white", zorder=3); ax.annotate(f"{who} {y:g}", (x, y), xytext=(dx, dy), textcoords="offset points", ha=ha, va="center" if dx else "bottom", fontsize=10.8, fontweight="bold")
ax.axvline(0, color=C.INK2, lw=1); ax.set_yscale("log"); ax.set_ylim(1.5, 55); ax.set_xlim(-9, 92); ax.yaxis.set_major_locator(K.matplotlib.ticker.FixedLocator([2, 5, 10, 20, 50])); ax.yaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.yaxis.set_major_formatter(lambda v, _: f"{v:g}"); ax.set_xlabel("operating profit of each 100 dollars of sales", fontsize=10.5)
K.save(fig, "charts/value-market.svg", "Source: The Motley Fool, close of 30 December 2026, and accounts, data/calc/value_capture.csv, grade E. Sales: last quarter times four; debt is not added; a third of Nebius' sales was a one-off. Synopsys, Cadence, Arm and GlobalFoundries: values of December seen in search results only.", "The market does not take today's margin as a promise", "Scatter on a multiplying scale. " + "; ".join(f"{w}: margin {V[w]['operating_margin_pct']}, value {V[w]['value_to_sales']} times sales" for w in place) + ".")

# 5 how three sellers of design software were left
D = calc("design_software_history.csv"); Z.strip("svg/value-design-software.svg", "Design software: forty years, and three sellers hold 85%", "Together the three made about 150 purchases, by the count of EEJournal", "Six dated events. " + "; ".join(f"{r['date'][:4]}: {r['event']}" for r in D) + ".",
        [(r["date"][:4], r["event"] + (f" for ${r['price_usd_bn']} billion" if r["price_usd_bn"] else ""), C.NETWORK if i < 2 else C.INK2) for i, r in enumerate(D)], "Source: EEJournal, FundingUniverse, Siemens and SemiAnalysis, data/calc/design_software_history.csv, 1986 to 2025, grades D and E.",
        note="Three firms hold more than 85% of the market. By the same account more than 95% of contracts are renewed, at prices that rise 3% to 7% a year.")
