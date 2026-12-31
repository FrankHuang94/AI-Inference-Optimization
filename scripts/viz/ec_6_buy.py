"""Pictures for page 5.6: build, rent or buy."""
import sys
from pathlib import Path
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc, esc
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "calc"))
import token_cost as T  # noqa: E402

I, p, h = T.inputs(), T.point(), T.example(); own = sum(h.values()) - h["people"]; WAY = [("Own chips", own, C.MEMORY), ("Rented for three years", I["contract"], C.MONEY), ("Rented by the hour, always on", I["hourly"], C.NETWORK)]; mid = T.middle_seller(); per = 1000 / T.calls_per_hour(p)
fig, ax = K.figure("A chip of your own pays once it is busy a quarter of the time", "Dollars for 1,000 calls of a coding agent, engineers not counted", h=4.9, left=.08, right=.95, bottom=.15, top=.82); xs = [x / 100 for x in range(8, 101)]
for n, usd, c in WAY:
    ax.plot([100 * x for x in xs], [usd / x * per for x in xs], color=c, label=n)
for n, v, dy in (("middle of 48 sellers", mid["middle"] * per, -13), ("DeepSeek, cheap hours", T.by_price(1, p)["bill"] * per, 6), ("cheapest seller", mid["lowest"] * per, -13)):
    ax.axhline(v, color=C.INK2, lw=1.3, ls=(0, (5, 4))); ax.annotate(f"{n}: ${v:.2f}", (99, v), xytext=(0, dy), textcoords="offset points", ha="right", fontsize=10, color=C.INK)
for (n, usd, c) in WAY:
    x = 100 * usd / mid["middle"]; ax.scatter([x], [mid["middle"] * per], s=70, color=c, edgecolors="white", zorder=5); ax.annotate(f"{x:.0f}%", (x, mid["middle"] * per), xytext=(5, 7), textcoords="offset points", ha="left", fontweight="bold", fontsize=11)
ax.set_ylim(0, 4.2); ax.set_xlim(8, 100); ax.set_xlabel("share of the hours that make tokens you need"); ax.xaxis.set_major_formatter(lambda v, _: f"{v:g}%"); ax.yaxis.set_major_formatter(lambda v, _: f"${v:g}"); ax.legend(loc="upper right", bbox_to_anchor=(1, .985), fontsize=10)
B = calc("breakeven.csv")
K.save(fig, "charts/buy-breakeven.svg", "Source: our calculation, scripts/calc/token_cost.py, December 2026: DeepSeek V4.1 Flash 1214 on eight B200, InferenceX, 17 December; prices of 48 sellers at OpenRouter; rents by American Compute.", "A chip of your own pays once it is busy a quarter of the time",
       "Falling curves of the cost of 1,000 agent calls against the share of hours in use, with dashed lines for three token prices. Against the middle of 48 sellers: " + "; ".join(f"{r['way'].lower()} from {r['against_the_middle_seller_pct']}%" for r in B) + ".")

# with a team, against volume
people = 3 * I["person_usd_year"] / 12; one = mid["middle"] / T.calls_per_hour(p); xs = [10 ** (4.8 + .04 * i) for i in range(111)]; W = {k: [] for k in ("api", "hourly", "contract", "own")}
for x in xs:
    r = T.ways(x, p, (0, 0, 0), peak=2.5, spare=.25, least=8, hourly=I["hourly"], contract=I["contract"], own=own, people=people); r["api"] = x * one
    for k in W:
        W[k].append(r[k])
cross = {k: next((x for x, a, b in zip(xs, W["api"], W[k]) if b < a), None) for k in ("hourly", "contract", "own")}
fig, ax = K.figure("With a team of three, chips pay from about 200 million calls a month", "Dollars a month. Busiest hour 2.5 times the average, a quarter kept free, at least eight chips", h=4.9, left=.09, right=.95, bottom=.15, top=.82); m = lambda v: f"{v / 1e9:g} bn" if v >= 1e9 else f"{v / 1e6:g} m" if v >= 1e6 else f"{v / 1e3:g} k"
for k, n, c, dy in (("api", "by the token", C.COMPUTE, 9), ("hourly", "by the hour", C.NETWORK, -14), ("contract", "on contract", C.MONEY, 23), ("own", "own chips", C.MEMORY, -2)):
    ax.plot(xs, W[k], color=c, label=n)
ax.legend(loc="lower right", bbox_to_anchor=(1, .02), fontsize=10.5)
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(xs[0], xs[-1]); ax.xaxis.set_major_formatter(lambda v, _: m(v)); ax.yaxis.set_major_formatter(lambda v, _: "$" + m(v)); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.yaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.set_xlabel("calls of an agent in a month")
if cross["own"]:
    ax.axvline(cross["own"], color=C.INK2, lw=1.2, ls=(0, (5, 4))); ax.text(cross["own"] * .93, W["api"][0] * 1.6, f"own chips win from\nabout {m(round(cross["own"], -7))}", ha="right", fontsize=10, color=C.INK)
print({k: v and round(v) for k, v in cross.items()})
K.save(fig, "charts/buy-volume.svg", "Source: our calculation, scripts/calc/token_cost.py, December 2026; the price for tokens is that of the middle of 48 sellers. Rent by the hour is assumed to follow the load exactly.", "With a team of three, chips pay from about 200 million calls a month",
       f"Lines on multiplying scales. Buying by the token grows with use. The three ways with chips are flat until about ten million calls and then rise. Own chips become cheaper than tokens from about {m(round(cross['own'], -7)) if cross['own'] else 'nowhere'} calls a month.")

# the bill that a team needs
R = [r for r in calc("breakeven_team.csv") if r["way"] == "rented for one year"]; fig, ax = K.figure(esc("Three engineers need an API bill of about $2 to $3 million a year"), "Smallest yearly bill for tokens at which rented chips with a team of one's own cost less", h=4.1, left=.17, bottom=.12, top=.72, right=.95)
for i, n in enumerate((5, 3, 1)):
    for use, c, mk in ((75, C.GOOD, "o"), (50, C.MONEY, "s")):
        v = float(next(r["api_bill_usd_year"] for r in R if r["people"] == str(n) and r["use_pct"] == str(use))) / 1e6; ax.scatter([v], [i], s=110, color=c, marker=mk, edgecolors="white", zorder=3); ax.annotate(f"${v:.1f} m", (v, i), xytext=(0, 10 if mk == "s" else -19), textcoords="offset points", ha="center", fontweight="bold", fontsize=10.5)
ax.set_yticks(range(3), ["Five engineers", "Three engineers", "One engineer"]); ax.set_ylim(-.5, 2.7); ax.set_xlim(0, 6); ax.xaxis.set_major_formatter(lambda v, _: f"${v:g} m"); ax.grid(axis="y", visible=False)
fig.legend(handles=[K.plt.Line2D([], [], marker=mk, color=c, ls="", ms=9, label=t) for c, mk, t in ((C.GOOD, "o", "chips busy 75% of the time"), (C.MONEY, "s", "busy 50%"))], loc="upper left", bbox_to_anchor=(.02, .845), ncols=3, fontsize=10)
ax.text(5.95, 2.45, "busy 25%: never", ha="right", fontsize=10.5, color=C.BAD, fontweight="bold")
K.save(fig, "charts/buy-team.svg", "Source: our calculation, data/calc/breakeven_team.csv, December 2026: chips rented for one year at $4.67 an hour, tokens at the price of the middle of 48 sellers, $324,000 a year for each engineer (our assumption).".replace("$", "\\$"), "Three engineers need an API bill of about $2 to $3 million a year",
       "Dot chart of the smallest yearly token bill. " + "; ".join(f"{r['people']} engineers, chips busy {r['use_pct']}%: {'$%.1f million' % (float(r['api_bill_usd_year']) / 1e6) if r['api_bill_usd_year'] else 'never'}" for r in R) + ".")

# five questions
Z.grid("svg/buy-questions.svg", "Five questions, before any arithmetic", "One clear answer on the right can decide the matter", "Grid of five questions with the answer that speaks for buying tokens and the one that speaks for chips. Do many sell your model? Is the load steady? How large is the bill? May the text leave the house? Who gets up at night?",
       ["Speaks for tokens", "Speaks for chips"],
       [("Who else sells your model?", "", [("many sellers, falling prices", "", C.COMPUTE), ("nobody: you tuned it yourself", "", C.MEMORY)]), ("How even is the load?", "", [("office hours, bursts", "", C.COMPUTE), ("day and night, or work that can wait", "", C.MEMORY)]), ("How large is the yearly bill?", "", [("below about $1 million", "", C.COMPUTE), ("several million", "", C.MEMORY)]),
        ("May the text leave the house?", "", [("yes, with a contract", "", C.COMPUTE), ("no, by law or by choice", "", C.MEMORY)]), ("Who gets up at night?", "", [("nobody", "", C.COMPUTE), ("a team that is there anyway", "", C.MEMORY)])],
       "Source: our reading of the calculation and of case 4.6.6, December 2026.", first=235)
