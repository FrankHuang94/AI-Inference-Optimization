"""Pictures for the Modular deep dive. Data: milestones, funding, deals; data/calc/modelrun_places_openrouter.csv, modelrun_openrouter_daily.csv, profile_facts.csv, advantage_scores.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import company_kit as Q
import mini_kit as Z
from timeline import column_timeline

ME = "modular"
N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def doors():
    Q.doors("svg/modular-doors.svg", "The tools are free. Running the models is what it sells", "Prices of 31 December 2026", [
        ("Mojo and MAX", "Language and engine on the customer's own machines", "No charge", "Any number of chips, since August 2026"),
        ("Modular Cloud", "Tokens of open models on its own site", "By the token", "GLM-5.3: $4.40 for a million written tokens"),
        ("ModelRun on OpenRouter", "The same service under another name", "By the token", "GLM-5.3: $1.80 for a million written tokens"),
        ("Reserved machines", "For one customer, or in the customer's own cloud", "By contract", "No price printed")],
        "Source: Modular, prices and documentation; OpenRouter; 31 December 2026.")


def stack():
    Q.stack("svg/modular-stack.svg", "The language is open source, the engine is only readable", "Source tree of version 26.8.0 and the firm's list of suppliers", "Customers: buyers of tokens, builders of voices and assistants",
            [("Open source", "Apache 2.0, 75% of the lines", C.INK2, [("Mojo", "the language and its compiler"), ("Kernels", "1.26 million lines for several chips"), ("Models and tools", "in Python")]),
             ("Readable", "own license, 22%", N, [("Mach", "new core of the engine, in Rust"), ("Graph compiler", "joins the steps of a model"), ("Runtime", "runs the compiled model")]),
             ("Rented", "paid to others", M, [("Cirrascale, HydraHost", "machines with chips"), ("TensorWave", "AMD chips"), ("Google Cloud", "TPUs"), ("AWS", "the base")])],
            "Source: github.com/modular/modular at 10bc34d0, our count of lines; trust.modular.com; December 2026. 3% of the lines carry no license note.", "Open source: Mojo, kernels, models and tools. Readable: Mach, graph compiler, runtime. Rented: Cirrascale, HydraHost, TensorWave, Google Cloud, AWS.")


def places():
    q = Q.calc("modelrun_places_openrouter.csv"); q = sorted(q, key=lambda r: int(r["price_place"]) / int(r["offers_in_use"])); H = 4.6; n = len(q); alt = []
    fig, ax = K.figure("Cheap with five of seven models, and slow where the volume is", "Place of ModelRun among all offers of the same model. Left: first. Right: last", h=H, left=.25, right=.96, top=.77, bottom=.12)
    for i, r in enumerate(reversed(q)):
        a, b = (int(r["price_place"]), int(r["offers_in_use"])), (int(r["speed_place"]), int(r["offers_with_speed"])); pos = lambda p: (p[0] - 1) / (p[1] - 1); ax.plot([0, 1], [i, i], color=C.GRID, lw=5, zorder=1, solid_capstyle="round")
        near = abs(pos(a) - pos(b)) < .1
        for p, o, c, m in ((a, b, M, "o"), (b, a, N, "D")):
            ax.scatter([pos(p)], [i], color=c, marker=m, s=95, zorder=3, edgecolors="white", linewidths=1.2); ax.annotate(f"{p[0]} of {p[1]}", (pos(p), i), xytext=(0 if not near else 7 if pos(p) < pos(o) else -7, 10), textcoords="offset points", ha="center" if not near else "right" if pos(p) < pos(o) else "left", fontsize=9.6, fontweight="bold")
        alt.append(f"{r['model']}: price {a[0]} of {a[1]}, speed {b[0]} of {b[1]}")
    ax.set_yticks(range(n), [r["model"] for r in reversed(q)]); ax.set_xlim(-.06, 1.06); ax.set_ylim(-.6, n - .4); ax.set_xticks([0, 1], ["first", "last"]); ax.grid(False)
    fig.legend(handles=[K.plt.Line2D([], [], marker="o", color=M, ls="", ms=9, label="by price of an agent's call"), K.plt.Line2D([], [], marker="D", color=N, ls="", ms=8, label="by speed of writing")], loc="upper left", bbox_to_anchor=(.02, .865), ncols=2, fontsize=10)
    K.save(fig, "charts/modular-places.svg", "Source: OpenRouter, model pages, half an hour on 31 December 2026, between 03:37 and 04:08 UTC, our count, grade A for prices and B for speeds. Offers that answered somebody in that time.", "Places of ModelRun on OpenRouter by price and by speed", "; ".join(alt))


def volume():
    tot = {r["date"]: float(r["tokens_b"] or 0) for r in Q.calc("modelrun_openrouter_daily.csv")}; k = sorted(x for x in tot if x < "2026-12-31"); y = [tot[x] / 1000 for x in k]; fig, ax = K.figure("Two weeks at a trillion tokens a day, after two quiet months", "Tokens a day that ModelRun answered on OpenRouter in 2026, trillions", h=3.7, left=.07, right=.97, top=.8, bottom=.17)
    ax.bar(range(len(k)), y, width=.85, color=N); ax.set_ylim(0, max(y) * 1.15); ax.set_xticks([i for i, x in enumerate(k) if x.endswith("-01") or i == 0], [f"{int(x[8:])} {K.MONTH(x[:7]).split()[0]}" for i, x in enumerate(k) if x.endswith("-01") or i == 0]); ax.set_yticks([0, .5, 1, 1.5]); ax.grid(axis="x", visible=False); zero = [x for x, v in zip(k, y) if v == 0]
    if [zero[0], zero[-1], len(zero)] != ["2026-11-11", "2026-12-07", 8]:
        raise SystemExit("modular-volume: the empty days have changed, read the chart again")
    for a, b, t in (("2026-11-11", "2026-11-15", "nothing from 11 to 15 November"), ("2026-12-05", "2026-12-07", "and from 5 to 7 December")):
        i, j = k.index(a), k.index(b); ax.axvspan(i - .5, j + .5, color=C.TINT[B], zorder=0); ax.text(j + .5, .3 if a < "2026-12" else .7, t, ha="right", fontsize=10)
    K.save(fig, "charts/modular-volume.svg", "Source: OpenRouter, page of the seller ModelRun, read on 31 December 2026, grade A; data/calc/modelrun_openrouter_daily.csv.", "Tokens a day of ModelRun on OpenRouter", f"From {k[0]} to {k[-1]}: highest day {max(y):.2f} trillion; zero from 11 to 15 November and from 5 to 7 December")


def price():
    q = Z.facts(ME, "price"); items = [(r["label"], float(r["value"]), M, f"${float(r['value']):.1f}B") for r in q]
    Z.columns("charts/modular-price.svg", "One purchase, four prices, all of them right", "What Qualcomm paid for Modular, billions of dollars, by the day of the count", items, "Source: Reuters, June 2026 (grade E); Qualcomm's quarterly report, prospectus and annual report, July to September 2026 (grade A). Paid mostly in shares, whose price fell.", "; ".join(f"{a}: {t}" for a, _, _, t in items), h=3.6)


def advantage():
    Q.advantage("charts/modular-advantage.svg", ME, "Modular", "The people are the asset. The rest has to be shown")


TIMELINE = [("mo9-ms-firstcode22", "First line of code", N), ("mo9-ms-launch23", "Engine for processors, and Mojo, shown", N), ("fund_modular_2023-08-24_26", "$100M", M), ("mo9-ms-maxgpu24", "MAX runs language models on NVIDIA chips", N), ("mo9-ms-kernels25", "Kernels opened, 450,000 lines", G), ("mo9-ms-amd25", "AMD's chips in the same container", N),
            ("fund_modular_2025-09-24_27", "$250M at $1.6B", M), ("deal_modular_bentoml", "Buys BentoML", X), ("deal_qualcomm_modular", "Qualcomm completes the purchase", X), ("mo9-ms-cloudga26", "Mojo's compiler opened; the cloud opens to all", G), ("mo9-ms-bentocloud26", "BentoCloud to be phased out", B), ("mo9-ms-maxsource26", "MAX readable under its own license", N),
            ("mo9-ms-dark26", "Three days without an answer on the marketplace", B), ("mo9-ms-plugins26", "First plug-in for a new chip: the owner's", N), ("mo9-ms-surge26", "A trillion tokens a day", N)]


def timeline():
    column_timeline("svg/modular-timeline.svg", "From one line of code to a part of a chip maker", "Blue: product. Orange: money. Green: opened to everybody. Violet: purchase. Red: trouble or an end.", "Timeline of Modular from January 2022 to December 2026.", TIMELINE,
                    "Source: data/milestones.csv, data/funding.csv and data/deals.csv; code history, company posts and filings, 2022 to 2026.")


if __name__ == "__main__":
    doors(); stack(); places(); volume(); price(); advantage(); timeline()
