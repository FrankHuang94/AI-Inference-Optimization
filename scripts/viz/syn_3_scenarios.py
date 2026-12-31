"""Pictures for page 6.3: scenarios to 2030."""
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc, esc

P = {r["signpost_id"].replace("fu10-sp-", ""): r for r in calc("signposts.csv")}; F = {r["forecast_id"].replace("fu10-fc-", ""): r for r in calc("forecasts.csv")}
G, Y, B, N = C.GOOD, C.DRAFT, C.BAD, None

# 1 four scenarios
Z.grid("svg/sc-four.svg", "Four ways it could go. None excludes the others", "What happens, what speaks for and against it today, and one number to watch", "Grid of four scenarios. A: the free engine wins and hosts become landlords of chips. B: chip makers with their own software take the margin. C: a few labs with their own engine and chip take most of the money. D: AI writes the engine for each chip and optimization as a business ends.",
       ["For it today", "Against it today", "The number to watch"], [
           ("A. Free engine wins", "hosts rent out chips", [("7% to 62% of tokens", "at Vercel; over 75% in September", G), ("1.2 to 2.4 times ahead", "TileRT, one test, high speed", B), ("private against free", "1.2 times or less, end of 2027", N)]),
           ("B. Chip makers win", "with software of their own", [("74.8 of 100", "NVIDIA's gross margin", G), ("70% to 39% of fast memory", "NVIDIA's share, forecast for 2027", B), ("NVIDIA's margin", "72 or more, year to January 2028", N)]),
           ("C. A few labs win", "own engine, own chip", [("best kernel writers", "stay inside the labs", G), ("92% to 61% of dollars", "three labs at Vercel, list prices", B), ("the same share", "60% or more, December 2027", N)]),
           ("D. AI writes the engine", "tuning ends as a business", [("an engine in 4 to 22 days", "Claude Code, the authors' own test", G), ("18 of 20 kernels failed", "at least once, in contests", B), ("one outside repeat", "1.5 times the best free, June 2027", N)])],
       "Source: this repo's choice of scenarios; figures from Vercel, InferenceX, NVIDIA, DIGITIMES and others, 2026, data/calc/signposts.csv and ai_code_evidence.csv, grades A to E.", first=200, rowh=54)

# 2 older forecasts
Z.grid("svg/sc-forecasts.svg", "On clean tests and in sales AI ran ahead of the forecasts", "Seven of the ten forecasts in our table that can be checked at least in part", "Grid of seven forecasts. Task length doubles every 7 months, came 3.6. Best score on a hard coding test 14 percent, came 53.8. Yearly sales rate of the largest AI firm, which is Anthropic, 16 to 25 billion dollars, came about 100. Share of rides without a driver 7.3 percent, 2.5 by the projection of a language model. 90 percent of code by AI in six months, reached inside Anthropic by its chief executive's word, not shown for others. An automated research intern by September 2026, reached by OpenAI's own word. A superhuman coder in March 2027, open: at 65 to 75 percent of the pace until July 2026, five months ahead by their estimate of November.",
       ["What was said", "What came", "Verdict"], [
           ("Length of tasks AI can do", "METR, March 2025", [("doubles in 7 months", "", N), ("in 3.6 months", "November 2026", N), ("too slow", "", G)]),
           ("Score on a hard coding test", "experts, 2025", [("14% at the end of 2026", "", N), ("53.8%", "May 2026", N), ("far too low", "", G)]),
           ("Sales rate of the largest AI firm", "experts, 2025; it is Anthropic", [("$16 to $25 billion a year", "end of 2026", N), ("about $100 billion", "September 2026", N), ("far too low", "", G)]),
           ("Rides without a driver", "experts, August 2025", [("7.3% in the US", "by 2027", N), ("2.5% by a projection", "made by a language model", N), ("probably too high", "", B)]),
           ("Share of code by AI", "head of Anthropic, March 2025", [("90% in 3 to 6 months", "", N), ("reached inside his firm", "by his word; not shown for others", N), ("not shown in time", "", Y)]),
           ("An automated intern", "OpenAI, October 2025", [("by September 2026", "", N), ("declared reached", "by its own measure", N), ("only its own word", "", Y)]),
           ("A superhuman coder", "AI 2027, April 2025", [("March 2027", "in the story", N), ("behind in July 2026", "ahead in November, they say", N), ("open", "", Y)])],
       "Source: METR, Forecasting Research Institute, AI Futures Project, Anthropic and OpenAI, 2025 and 2026, data/calc/forecasts.csv, grades B and E.", first=246, rowh=46)

# 3 memory
H = calc("hbm_share.csv"); fig, ax = K.figure("If this forecast holds, Google nearly catches up with NVIDIA in 2027", "Share of the fast memory (HBM) that goes into the chips of each firm, in percent of bits", h=4.4, left=.07, right=.80, bottom=.12, top=.80)
for who, c in (("NVIDIA", C.COMPUTE), ("Google", C.MONEY), ("AMD", C.NETWORK), ("Amazon", C.INK2)):
    q = [(int(r["year"]), float(r["share_of_hbm_bits_pct"])) for r in H if r["buyer"] == who]; ax.plot(*zip(*q), color=c, marker="o", ms=7); ax.annotate(f"{who} {q[-1][1]:g}%", q[-1], xytext=(10, {"AMD": 6, "Amazon": -7}.get(who, 0)), textcoords="offset points", va="center", fontweight="bold", fontsize=11)
    if len(q) > 2:
        for x, y in q[:-1]:
            ax.annotate(f"{y:g}%", (x, y), xytext=(0, 9), textcoords="offset points", ha="center", fontsize=10.5)
ax.set_xticks([2025, 2026, 2027], ["2025", "2026", "2027, forecast"]); ax.set_ylim(0, 78); ax.set_xlim(2024.85, 2027.1); ax.yaxis.set_major_formatter(lambda v, _: f"{v:g}%")
K.save(fig, "charts/sc-hbm.svg", "Source: DIGITIMES, December 2026, data/calc/hbm_share.csv, grade E. Bits of memory, not chips or money.", "If this forecast holds, Google nearly catches up with NVIDIA in 2027", "Lines from 2025 to 2027. " + "; ".join(f"{r['buyer']} {r['year']}: {r['share_of_hbm_bits_pct']} percent" for r in H) + ". 2027 is a forecast.")

# 4 debts of one landlord
D = [r for r in calc("debt_due.csv") if r["borrower"] == "CoreWeave"]
Z.columns("charts/sc-debt.svg", "The first large bill of the landlords comes in 2027", "Loans that CoreWeave must repay or renew, billions of dollars", [(r["period"].replace("Q4 2026", "end of 2026").replace(" and later", " on"), float(r["principal_due_usd_bn"]), C.BAD if r["period"] == "2027" else C.MONEY) for r in D],
          "Source: table of future payments in the report of 30 September 2026, seen through ccir.io, data/calc/debt_due.csv, grade C. Interest not included.", "Columns. " + "; ".join(f"{r['period']}: {r['principal_due_usd_bn']} billion dollars" for r in D) + ".", fmt="${:g} bn", h=3.5)

# 5 calendar
due = {r["period"]: f"${float(r['principal_due_usd_bn']):.2f} billion" for r in D}; t = lambda a, b="", c=None: (a, b, c)
Z.grid("svg/sc-calendar.svg", "Dates that are already set, or promised", "What is due by year. A plan of a firm is a promise and not a fact", "Grid of five subjects and five periods. Chips: Rubin Ultra, MI500 and Trainium4 in 2027, Feynman and MI600 in 2028, 10 gigawatts of OpenAI's own chips by the end of 2029. Memory: HBM4E in 2027, HBM5 in 2028, HBM5E in 2029, HBM6 in 2030. Contracts: OpenAI at Oracle starts in 2027, at Cerebras gets its last part in 2028, Anthropic at SpaceXAI to 2029, OpenAI at CoreWeave to October 2030, Meta at CoreWeave to 2031 and 2032. Debt of CoreWeave by year. Law: an American law on chips for China on 1 January and a license rule on 17 February 2027, the EU's AI Act for products in August 2028 and for public systems in 2030.",
       ["2027", "2028", "2029", "2030", "2031 on"], [
           ("Chips", "", [t("Rubin Ultra, MI500", "Trainium4", C.COMPUTE), t("Feynman, MI600", "", C.COMPUTE), t("10 GW of OpenAI's chip", "goal, end of year", C.COMPUTE), t(""), t("")]),
           ("Memory", "", [t("HBM4E", "in volume", C.MEMORY), t("HBM5", "Micron's plan", C.MEMORY), t("HBM5E", "", C.MEMORY), t("HBM6", "", C.MEMORY), t("")]),
           ("Contracts", "", [t("OpenAI at Oracle", "starts", C.NETWORK), t("OpenAI at Cerebras", "last part delivered", C.NETWORK), t("Anthropic at SpaceXAI", "ends", C.NETWORK), t("OpenAI at CoreWeave", "first part ends", C.NETWORK), t("Meta at CoreWeave", "ends 2031, 2032", C.NETWORK)]),
           ("Loans due", "CoreWeave", [t(due["2027"], "", C.BAD), t(due["2028"], "", C.MONEY), t(due["2029"], "", C.MONEY), t(due["2030"], "", C.MONEY), t(due["2031 and later"], "", C.MONEY)]),
           ("Law", "", [t("US rules on chips", "1 January, 17 February", C.DRAFT), t("EU AI Act: products", "2 August", C.DRAFT), t(""), t("EU AI Act: public", "2 August, 31 December", C.DRAFT), t("")])],
       "Source: companies' plans, filings and press, 2025 and 2026, data/calc/signposts.csv and debt_due.csv, grades B to E.", first=104, rowh=58)
