"""Pictures for page 5.1: cost per token from first principles."""
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc, esc

NAME = {k: (v, C.MONEY) for k, v in dict(wear="Wear of the machine", interest="Interest", space="Space in a hall", upkeep="Repairs, insurance, hands on site", people="Engineers", electricity="Electricity").items()}
H = sorted(calc("cost_hour.csv"), key=lambda r: -float(r["usd_per_chip_hour"])); T = sum(float(r["usd_per_chip_hour"]) for r in H)
Z.bars("charts/cost-hour.svg", f"One chip-hour costs ${T:.2f}, and nearly two thirds of it is the machine", "An owned B200 in a group of 576, over five years, busy or idle", [(NAME[r["part"]][0], float(r["usd_per_chip_hour"]), NAME[r["part"]][1], f"${float(r['usd_per_chip_hour']):.2f}   {r['share_pct']}%") for r in H],
       "Source: our calculation, scripts/calc/token_cost.py, prices of 2026 with a source for each in data/calc/cost_inputs.csv, grades A to E.", f"Bars for the parts of one chip-hour of ${T:.2f}: " + ", ".join(f"{NAME[r['part']][0].lower()} ${float(r['usd_per_chip_hour']):.2f}" for r in H) + ".", left=.33)

# what others say
Q = {(r["chip"], r["kind"], r["who"]): float(r["usd_per_chip_hour"]) for r in calc("cost_of_a_chip_hour.csv")}; P = {r["term"]: float(r["usd_per_chip_hour"]) for r in calc("rent_by_term.csv") if r["chip"] == "B200"}
b = lambda kind, who: next(v for (c, k, w), v in Q.items() if c == "B200" and k.startswith(kind) and w.startswith(who))
L = [("Owner, volume of a giant cloud", b("owner, volume", "Semi"), C.MEMORY), ("Owner, 5 years, adviser American Compute", b("owner, small, 5", "Amer"), C.MEMORY), ("Owner, 5 years, our example", round(T, 2), C.MEMORY), ("Owner, 3 years, American Compute", b("owner, small, 3", "Amer"), C.MEMORY),
     ("Rented for three years, middle of 5 sellers", P["3 years"], C.MONEY), ("Rented for one year, middle of 5", P["1 year"], C.MONEY), ("By the hour, middle of 39", P["by the hour"], C.MONEY), ("By the hour, dearest bare chip (CoreWeave)", P["by the hour, dearest"], C.MONEY)]
Z.bars("charts/cost-who.svg", f"The same chip-hour costs from ${L[0][1]:.2f} to ${L[-1][1]:.2f}", "One B200 for one hour. Green: what owners reckon. Orange: rents", [(a, v, c, f"${v:.2f}") for a, v, c in L],
       "Source: SemiAnalysis at InferenceX, American Compute, our example; October to December 2026, data/calc/cost_of_a_chip_hour.csv and rent_by_term.csv, grades C to E.", "Bars: " + "; ".join(f"{a} ${v:.2f}" for a, v, _ in L) + ".", left=.42)

# five numbers with one name
U = [("Was the chip busy at all?", "the usual counter", [("Alibaba, single servers: 13% to 34%", "", C.WAIT), ("ByteDance: readers 47%, writers 86%", "", C.WAIT)]), ("How many of its cores worked?", "same chips", [("ByteDance, readers: 37%", "", C.COMPUTE), ("writers: 53%", "", C.COMPUTE)]),
     ("Average against the peak", "", [("Machines in use at DeepSeek, one day: 82%", "", C.NETWORK), ("Load at Azure: chat 59%, coding 36%", "", C.NETWORK)]), ("Hours that are rented out", "", [("Assumed in a public cost model: 80%", "", C.MONEY), ("Real figure of a cloud: not found", "", None)]), ("Tokens sold of all possible", "the one that counts", [("Real figure of a host: not found", "", None), ("Our example assumes 50%", "", C.BAD)])]
Z.grid("svg/cost-use.svg", "\"Use\" has five meanings, and the one that counts is not public", "Ask which one is meant", "Grid of five measures of use. " + "; ".join(f"{a}: {p[0][0]}; {p[1][0]}" for a, _, p in U) + ".", ["One example", "Another"], U, "Source: papers of Alibaba, ByteDance and Microsoft, DeepSeek, American Compute, 2024 to 2026, data/calc/use_rate.csv, grades B to E.", first=245)

# a million tokens
M = {r["way"]: r for r in calc("cost_for_a_million.csv")}; keys = (("written", "Written text"), ("new", "New text"), ("stored", "Stored text")); VL = "the same, with the memory that vLLM reserved"; W = [("by machine time, always full", C.MEMORY, "o"), ("by machine time, 50% use", C.MONEY, "s"), ("DeepSeek's price, cheap hours", C.INK, "D")]
Z.dots("charts/cost-million.svg", "At half use the cost is a twelfth to just over half of the maker's price", "Dollars for a million tokens of DeepSeek V4.1 Flash. Each step to the right is ten times as much", [(n, [(float(M[w][k]), c, m, ("_" if m == "s" else "") + (f"${float(M[w][k]):.2f}" if k != "stored" else f"${float(M[w][k]):.2g}")) for w, c, m in W + ([(VL, C.NETWORK, "^")] if k == "stored" else [])]) for k, n in keys],
       "Source: our calculation from InferenceX, 17 December 2026, scripts/calc/token_cost.py; price list of DeepSeek, December 2026.", "Dot chart on a multiplying scale. " + "; ".join(f"{n}: cost ${float(M[W[0][0]][k]):.2g} always full, ${float(M[W[1][0]][k]):.2g} at half use, price ${float(M[W[2][0]][k]):g}" for k, n in keys) + f". Stored text at half use with the memory that vLLM reserved: ${float(M[VL]['stored']):.2g}.",
       left=.15, log=True, ticks=[.0001, .001, .01, .1, 1], fmt=lambda v: f"${v:g}", legend=[(C.MEMORY, "o", "cost, always full"), (C.MONEY, "s", "cost, half use"), (C.NETWORK, "^", "half use, vLLM's memory"), (C.INK, "D", "maker's price, cheap hours")])

# what moves it
S = calc("cost_sensitivity.csv"); keep = [r for r in S if not r["change"].startswith(("Rented for", "Machine worn out after 6", "Interest 6", "Electricity at 4"))][1:]; keep.sort(key=lambda r: -max(float(r["index"]) / 100, 100 / float(r["index"])))
n = len(keep); fig, ax = K.figure("Speed, engine and use move the cost. Electricity hardly does", "Cost of one call if a single thing changes. The start is 100. Do not multiply the rows", h=6.3, left=.40, bottom=.09, top=.87)
for i, r in enumerate(reversed(keep)):
    v = float(r["index"]); ax.plot([100, v], [i, i], color=C.GRID, lw=5, zorder=1); ax.scatter([v], [i], color=C.BAD if v > 100 else C.GOOD, s=90, zorder=3, edgecolors="white"); ax.text(v * (1.09 if v > 100 else .91), i, f"{v:.0f}", va="center", ha="left" if v > 100 else "right", fontweight="bold", fontsize=10.5)
ax.axvline(100, color=C.INK2, lw=1.2); ax.set_xscale("log"); ax.set_xlim(28, 1500); ax.xaxis.set_major_locator(K.matplotlib.ticker.FixedLocator([50, 100, 200, 400, 800])); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.xaxis.set_major_formatter(lambda v, _: f"{v:g}"); ax.set_yticks(range(n), [r["change"] for r in reversed(keep)]); ax.grid(axis="y", visible=False)
K.save(fig, "charts/cost-moves.svg", "Source: our calculation, scripts/calc/token_cost.py, data/calc/cost_sensitivity.csv, December 2026. Start: owned B200, 50% use, nine of ten users at 148 tokens a second, 96% of the text stored.", "Speed, engine and use move the cost. Electricity hardly does",
       "Dots on a multiplying scale around the start of 100. " + "; ".join(f"{r['change']}: {r['index']}" for r in keep) + ".")
