"""Pictures for page 5.6: build, rent or buy."""
import sys
from pathlib import Path
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc, esc
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "calc"))
import token_cost as T  # noqa: E402

I, p, h = T.inputs(), T.point(), T.example(); own = sum(h.values()) - h["people"]; mid = T.middle_seller(); per = 1000 / T.calls_per_hour(p); B = {r["way"]: r for r in calc("breakeven.csv")}
WAY = [("Own chip, five years", own, C.MEMORY), ("Rented for three years", I["contract"], C.MONEY), ("Rented for one year", I["contract_one_year"], C.DRAFT), ("By the hour, never given back", I["hourly"], C.NETWORK)]
fig, ax = K.figure("A chip of your own pays once it does a quarter of its full work", "Dollars for 1,000 calls of a coding agent, engineers not counted", h=5.2, left=.08, right=.95, bottom=.145, top=.83); xs = [x / 100 for x in range(8, 101)]
for n, usd, c in WAY:
    ax.plot([100 * x for x in xs], [usd / x * per for x in xs], color=c, label=n)
ax.axhline(I["hourly"] * per, color=C.NETWORK, lw=1.8, ls=(0, (1.5, 2.5)), label="By the hour, given back unless full"); ax.text(9.5, I["hourly"] * per + .05, f"${I['hourly'] * per:.2f} if every rented hour is full", fontsize=9.8, color=C.INK)
for n, v, dy, x in ((f"middle of {mid['sellers']} sellers", mid["middle"] * per, 5, 99), ("DeepSeek, cheap hours", T.by_price(1, p)["bill"] * per, 5, 99), ("cheapest without a discount", mid["steady_lowest"] * per, -13, 9.5)):
    ax.axhline(v, color=C.INK2, lw=1.3, ls=(0, (5, 4))); ax.annotate(f"{n}: ${v:.2f}", (x, v), xytext=(0, dy), textcoords="offset points", ha="right" if x > 50 else "left", fontsize=9.8, color=C.INK)
for i, (n, usd, c) in enumerate(WAY):
    x = 100 * usd / mid["middle"]; ax.scatter([x], [mid["middle"] * per], s=66, color=c, edgecolors="white", zorder=5); ax.annotate(f"{x:.0f}%", (x, mid["middle"] * per), xytext=((-18, -14), (0, 10), (20, 8), (18, 8))[i], textcoords="offset points", ha="center", fontweight="bold", fontsize=10.5, bbox=dict(fc=C.SURFACE, ec="none", pad=.8))
ax.set_ylim(0, 3.7); ax.set_xlim(8, 100); ax.set_xlabel("share of its full work that the chip does for you"); ax.xaxis.set_major_formatter(lambda v, _: f"{v:g}%"); ax.yaxis.set_major_formatter(lambda v, _: f"${v:g}"); ax.legend(loc="upper right", bbox_to_anchor=(1, .985), fontsize=9.8)
K.save(fig, "charts/buy-breakeven.svg", "Source: our calculation, scripts/calc/token_cost.py, December 2026. Work: DeepSeek V4.1 Flash, first version of 10 September, on eight B200, InferenceX, 17 December. Prices of version 1214 at OpenRouter, 30 and 31 December. Rents: American Compute.", "A chip of your own pays once it does a quarter of its full work",
       "Falling curves of the cost of 1,000 agent calls against the share of its full work that a chip does, with dashed lines for three token prices. Against the middle of 48 sellers: " + "; ".join(f"{n.lower()} from {r['against_the_middle_seller_pct']}%" for n, r in B.items()) + f". A chip by the hour that is given back whenever it is not full costs ${I['hourly'] * per:.2f}.")

# against volume
V = {r["way"].split(",")[0].split(" for")[0]: r for r in calc("breakeven_volume.csv")}; month = I["person_usd_year"] / 12; one = mid["middle"] / T.calls_per_hour(p); xs = [10 ** (6 + .02 * i) for i in range(175)]; W = {k: [] for k in ("api", "hourly", "contract", "own")}
for x in xs:
    r = T.ways(x, p, (0, 0, 0), peak=I["peak"], spare=I["spare"], least=8, hourly=I["hourly"], contract=I["contract"], own=own, people=3 * month, more=I["people_machines"] * I["machine_person_usd_year"] / 12); r["api"] = x * one
    for k in W:
        W[k].append(r[k])
m = lambda v: f"{v / 1e9:g} bn" if v >= 1e9 else f"{v / 1e6:g} m" if v >= 1e6 else f"{v / 1e3:g} k"; at = {k: (lambda v: round(v, -8 if v >= 1e9 else -7))(float(V[n]["calls_a_month"])) for k, n in (("hourly", "by the hour"), ("own", "own chips"), ("contract", "on contract"))}
fig, ax = K.figure(f"With engineers, chips pay from about {at['hourly'] / 1e6:.0f} million calls a month", "Dollars a month. Busiest hour 2.5 times the average, a quarter kept free, at least eight chips", h=5.2, left=.09, right=.95, bottom=.145, top=.83)
for k, n, c in (("api", "by the token", C.COMPUTE), ("hourly", "by the hour, given back when empty", C.NETWORK), ("contract", "on contract for three years", C.MONEY), ("own", "own chips", C.MEMORY)):
    ax.plot(xs, W[k], color=c, label=n)
    if k != "api":
        ax.scatter([at[k]], [at[k] * one], s=66, color=c, edgecolors="white", zorder=5); ax.annotate(m(at[k]), (at[k], at[k] * one), xytext=(-9, 7), textcoords="offset points", ha="right", fontweight="bold", fontsize=10.5)
ax.legend(loc="lower right", bbox_to_anchor=(1, .02), fontsize=10); ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(xs[0], xs[-1]); ax.xaxis.set_major_formatter(lambda v, _: m(v)); ax.yaxis.set_major_formatter(lambda v, _: "$" + m(v)); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.yaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.set_xlabel("calls of an agent in a month")
K.save(fig, "charts/buy-volume.svg", "Source: our calculation, scripts/calc/token_cost.py, December 2026: three engineers for the engine, with a contract and with own chips two more people for the machines. Tokens at the price of the middle of 48 sellers.", f"With engineers, chips pay from about {at['hourly'] / 1e6:.0f} million calls a month",
       f"Lines on multiplying scales. Buying by the token grows with use. Contract and own chips are flat until about 18 million calls, chips by the hour until about 44 million, then they rise. Chips by the hour become cheaper than tokens from about {m(at['hourly'])} calls a month, own chips from {m(at['own'])}, a contract of three years from {m(at['contract'])}.")

# the bill that a team needs
R = calc("breakeven_team.csv"); val = lambda way, n, use: next(float(r["api_bill_usd_year"]) / 1e6 for r in R if r["way"] == way and r["engineers"] == str(n) and r["use_pct"] == str(use))
fig, ax = K.figure(esc("Three engineers need a token bill of about $2 to $4 million a year"), "Smallest yearly bill for tokens at which chips with a team of one's own cost less", h=4.6, left=.235, bottom=.125, top=.75, right=.95); y = 0; ticks = []
for n, t in ((5, "Five engineers"), (3, "Three engineers"), (1, "One engineer")):
    for way, c, short in (("own chips, five years", C.MEMORY, "own"), ("rented for one year", C.DRAFT, "rented")):
        a, b = val(way, n, 75), val(way, n, 50); ax.plot([a, b], [y, y], color=c, lw=4, alpha=.45, solid_capstyle="round", zorder=2); ax.scatter([a, b], [y, y], s=70, color=c, edgecolors="white", zorder=3); ax.text(a - .09, y, f"${a:.1f} m".replace("$", "\\$"), ha="right", va="center", fontsize=10); ax.text(b + .09, y, f"${b:.1f} m".replace("$", "\\$"), va="center", fontsize=10); ticks.append((y, f"{t}, {short}")); y += 1
    y += .5
ax.set_yticks([a for a, _ in ticks], [b for _, b in ticks]); ax.set_ylim(-.6, y - .4); ax.set_xlim(0, 7.2); ax.xaxis.set_major_formatter(lambda v, _: f"${v:g} m"); ax.grid(axis="y", visible=False)
fig.legend(handles=[K.plt.Line2D([], [], marker="o", color=c, ls="-", lw=4, ms=8, label=t) for c, t in ((C.DRAFT, "rented for one year"), (C.MEMORY, "own chips"))], loc="upper left", bbox_to_anchor=(.02, .865), ncols=2, fontsize=10)
K.save(fig, "charts/buy-team.svg", "Source: our calculation, data/calc/breakeven_team.csv, December 2026. Left end: chips do 75% of their full work, right end 50%. $324,000 a year for each engineer (our assumption), and two people for the machines at $150,000. Tokens at the price of the middle of 48 sellers.".replace("$", "\\$"), "Three engineers need a token bill of about $2 to $4 million a year",
       "Lines from the bill at 75% to the bill at 50% of full work. " + "; ".join(f"{n} engineers, {way}: ${val(way, n, 75):.1f} to ${val(way, n, 50):.1f} million" for n in (1, 3, 5) for way in ("rented for one year", "own chips, five years")) + ".")

# five questions
Z.grid("svg/buy-questions.svg", "Five questions, before any arithmetic", "One clear answer on the right can decide the matter", "Grid of five questions with the answer that speaks for buying tokens and the one that speaks for chips. Do many sell your model? Is the load steady? How large is the bill? May a seller see the text? Who gets up at night?",
       ["Speaks for tokens", "Speaks for chips"],
       [("Who else sells your model?", "", [("many sellers, falling prices", "", C.COMPUTE), ("nobody: you tuned it yourself", "", C.MEMORY)]), ("How even is the load?", "", [("office hours, bursts", "", C.COMPUTE), ("day and night, or work that can wait", "", C.MEMORY)]), ("How large is the yearly bill?", "", [("below about $1 million", "", C.COMPUTE), ("several million", "", C.MEMORY)]),
        ("May a seller see the text?", "", [("yes, with a contract", "", C.COMPUTE), ("no, by law or by choice", "", C.MEMORY)]), ("Who gets up at night?", "", [("nobody", "", C.COMPUTE), ("a team that is there anyway", "", C.MEMORY)])],
       "Source: our reading of the calculation and of case 4.6.6, December 2026.", first=235)
