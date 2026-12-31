"""Pictures for page 6.4: one hundred diligence questions."""
import palette as C
import chartkit as K
import mini_kit as Z

Z.flow("svg/dd-five.svg", "Five questions that cannot be answered with a slogan", "If there is time for only five",
       "Five boxes from left to right. What do customers pay for that a free engine will not do? Which paid hours earn money? Which costs are in the margin? How do you notice worse answers? What would customers use instead?",
       [("1. The free engine", "What do customers pay you for that it will not do within six months?", C.COMPUTE), ("2. Paid hours", "Which share of them makes tokens that somebody pays for?", C.MONEY), ("3. The margin", "Which costs are in it, and which are not?", C.MONEY),
        ("4. Worse answers", "How do you notice them before your customers do?", C.BAD), ("5. The need", "What would customers use if you closed tomorrow?", C.GOOD)],
       "Source: this repo, our choice, December 2026.")
Z.grid("svg/dd-evasive.svg", "Five ways not to answer, and the way back", "The examples are in our own words",
       "Grid with five patterns. The best case: up to ten times faster; ask for the middle case. A share without its base: 90% use; ask of what. A word instead of a number: software-like margins; ask which month and what percentage. The answer to another question: we have great investors; repeat the question. A number without a date: 200 customers; ask since when and how many pay.",
       ["It sounds like", "Bring it back with"],
       [("The best case", "", [("\"Up to ten times faster\"", "", C.BAD), ("What is the middle of all your tests?", "", C.GOOD)]), ("A share without its base", "", [("\"90% use\"", "", C.BAD), ("90% of what, and who paid for it?", "", C.GOOD)]),
        ("A word, not a number", "", [("\"Software-like margins\"", "", C.BAD), ("What percentage, in which quarter?", "", C.GOOD)]), ("Another question's answer", "", [("\"We have excellent investors\"", "", C.BAD), ("The same question again, slowly", "", C.GOOD)]),
        ("A number without a date", "", [("\"200 customers\"", "", C.BAD), ("Since when, and how many pay today?", "", C.GOOD)])],
       "Source: patterns from the claims checked in this repo, December 2026.", first=235)
Z.grid("svg/dd-before.svg", "Eight public traces", "Much of the work can be done before the talk",
       "Table of eight traces. Status page: what broke, as far as the firm reports it. List of subcontractors: clouds and rivals behind the service. Price list and its history: price cuts and rises. Code of the open engines: who really contributes. Package index: use and age of versions. Public speed tests: strong and weak models. Job advertisements: what is being built. Filings of customers and suppliers: contracts, rents and shares of sales.",
       ["What it shows", "What it hides"],
       [("Status page", "", [("what broke, and how often", "", C.GOOD), ("what the firm did not report", "", C.WAIT)]), ("List of subcontractors", "", [("clouds and rivals behind the service", "", C.GOOD), ("who does how much", "", C.WAIT)]),
        ("Price list and its history", "", [("cuts, rises, discounts", "", C.GOOD), ("what large customers pay", "", C.WAIT)]), ("Code of the open engines", "", [("who really contributes", "", C.GOOD), ("private copies", "", C.WAIT)]),
        ("Package index", "", [("downloads and the age of versions", "", C.GOOD), ("how many people stand behind them", "", C.WAIT)]), ("Public speed tests", "", [("strong and weak models", "", C.GOOD), ("firms that are not in them", "", C.WAIT)]),
        ("Job advertisements", "", [("what is being built, on what", "", C.GOOD), ("how many people work there", "", C.WAIT)]), ("Filings of others", "", [("contracts, rents, shares of sales", "", C.GOOD), ("everything that is small for them", "", C.WAIT)])],
       "Source: the methods used for the company pages of this repo, December 2026.", first=215, rowh=34)
Q = K.rows("diligence.csv"); T = list(dict.fromkeys(r["company_type"] for r in Q)); H = ["Money", "Advantage", "Service and quality", "Risk and rules", "People and code"]
N = [[sum(r["company_type"] == t and r["theme"] == h for r in Q) for h in H] for t in T]; top = max(map(max, N))
fig, ax = K.figure("Money and advantage make up most of the list", f"{len(Q)} questions by kind of company and subject", h=5.7, left=.41, bottom=.09, top=.80, right=.97)
for i, t in enumerate(reversed(T)):
    for j, v in enumerate(N[len(T) - 1 - i]):
        ax.add_patch(K.plt.Rectangle((j + .03, i + .06), .94, .88, color=C.COMPUTE, alpha=.08 + .82 * v / top if v else .03, lw=0)); ax.text(j + .5, i + .5, str(v) if v else "", ha="center", va="center", fontweight="bold", fontsize=11, color="white" if v / top > .75 else C.INK)
for j, h in enumerate(H):
    ax.text(j + .5, len(T) + .62, h.replace(" and ", " and\n"), ha="center", va="center", fontsize=9.8, color=C.INK2); ax.text(j + .5, -.35, str(sum(n[j] for n in N)), ha="center", va="center", fontweight="bold", fontsize=11)
ax.set_yticks([i + .5 for i in range(len(T))], [t.replace(", code written by AI", ", AI code") for t in reversed(T)], fontsize=10); ax.set_xticks([]); ax.set_xlim(0, len(H)); ax.set_ylim(-.7, len(T) + 1.05); ax.grid(False); [s.set_visible(False) for s in ax.spines.values()]
K.save(fig, "charts/dd-map.svg", "Source: data/diligence.csv, December 2026.", "Money and advantage make up most of the list", "Heat map. " + "; ".join(f"{t}: " + ", ".join(f"{h.lower()} {v}" for h, v in zip(H, n) if v) for t, n in zip(T, N)) + ".")
