"""Pictures for the fal deep dive. Data: milestones, funding, benchmarks; data/calc/fal_price_ratio.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import company_kit as Q
from timeline import column_timeline

ME = "fal"
N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def timeline():
    column_timeline("svg/fal-timeline.svg", "From tools for data teams to pictures, then to versions of its own", "Blue: product. Orange: money. Violet: partner. Red: trouble.",
                    "Timeline of fal from March 2021 to November 2026.",
                    [("fal8-ms-firstpkg", "First program, a tool for data teams", N), ("fal8-ms-serverless", "Runs any Python function on rented machines", N), ("fal8-ms-realtime", "Pictures that redraw while the user types", N), ("fal8-ms-sunset", "Gives up its first product", B),
                     ("fal8-ms-flux", "FLUX.1 on the day of its release", X), ("fund_fal_2025-07-31_16", "Series C, $125M at $1.5B", M), ("fund_fal_2025-12-09_17", "Series D, $140M at $4.5B", M), ("fal8-ms-outage", "Down for 4 hours and 14 minutes", B),
                     ("c214-ms-h3max", "H3 Max: trains a rival's open model further and sells it", N), ("fal8-ms-flux3max", "Tunes a closed model for its maker", X), ("fund_fal_2026-11-03_19", "Series F, $1.3B at $16B (press)", M), ("fal8-ms-chips", "Has begun to buy chips of its own (press)", M)],
                    "Source: data/milestones.csv and data/funding.csv; company posts and press, 2021 to 2026.")


def doors():
    Q.doors("svg/fal-doors.svg", "Pay for the picture, not for the chip", "List prices of 30 December 2026",
            [("Models", "1,457 ways to make a picture, a clip or a sound, behind one interface", "Pay per picture or second", "MiniMax H3: $0.06 a second. Nano Banana 3: $0.04 a picture"), ("Serverless", "The customer's own model on fal's machines", "Pay per GPU-second", "H100 at $4.50 an hour, from $2.49 with a commitment"),
             ("Compute", "Whole clusters for training", "By contract", "Usually 16 machines or more"), ("Shop window", "A maker shows its model at fal and is paid for each use", "The maker sets the price with fal", "50 names besides fal's own")],
            "Source: fal.ai, 30 December 2026; count from its public list of models, 31 December 2026.")


def stack():
    Q.stack("svg/fal-stack.svg", "A private engine, and models that belong to others", "Only parts that fal names in public", "Customers: Canva, Quora, Perplexity, Genspark, Facetune",
            [("Private", "own code", C.COMPUTE, [("Falcon", "the engine: kernels, number formats, compiling"), ("Scheduler", "spreads work over many data centers"), ("Own versions", "H3 Max, FLUX 3 Max")]),
             ("Open source", "anyone can use it", C.INK2, [("SGLang", "writes better prompts before the picture starts"), ("PyTorch's compiler", "base of its own"), ("FlashPack", "its loader, given away")]),
             ("Rented", "and some bought", C.MONEY, [("About 35 data centers", "its count of late 2025; AWS preferred since May 2026"), ("NVIDIA chips only", "from H100 to GB200")])],
            "Source: fal posts and founders' interviews, September 2025 to December 2026.",
            "Private: the engine Falcon, a scheduler, own versions. Open source: SGLang, PyTorch's compiler, FlashPack. Rented and partly bought: about 35 data centers, NVIDIA chips only.")


def work():
    t = [("a text answer\nof 200 tokens", 1), ("a picture", 100), ("a clip of\n5 seconds", 10000)]
    fig, ax = K.figure("One clip is as much work as ten thousand answers", "Computing work, a text answer = 1. Each step on the scale is ten times the one before.", h=4.3, bottom=.2)
    for i, (n, v) in enumerate(t):
        ax.plot([i, i], [.4, v], color=C.GRID, lw=2, zorder=1); ax.scatter([i], [v], s=230, color=N, zorder=3); ax.text(i, v * 1.9, f"{v:,}", ha="center", va="bottom", fontweight="bold", fontsize=13)
    ax.set_yscale("log"); ax.set_ylim(.4, 60000); ax.set_yticks([1, 10, 100, 1000, 10000], ["1", "10", "100", "1,000", "10,000"]); ax.yaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.set_xticks(range(3), [q[0] for q in t], fontsize=11); ax.grid(axis="x", visible=False)
    K.save(fig, "charts/fal-work.svg", "Source: a founder of fal on the podcast of an investor, December 2025; orders of magnitude, not a measurement (grade C).", "Computing work of three kinds of output", "Text answer 1, picture about 100, five-second clip about 10,000.")


def ratio():
    q = Q.calc("fal_price_ratio.csv"); cl = sorted((r for r in q if r["weights"] == "closed"), key=lambda r: (float(r["ratio"]), r["model"])); op = sorted((r for r in q if r["weights"] == "open"), key=lambda r: float(r["ratio"])); par = [r for r in cl if float(r["ratio"]) < 1.02]; up = [r for r in cl if float(r["ratio"]) >= 1.02]
    items = [(r["model"], float(r["ratio"]), M) for r in reversed(up)] + [(f"{len(par)} more closed models", 1.0, C.INK2)] + [(r["model"], float(r["ratio"]), G if float(r["ratio"]) < .98 else C.INK2) for r in reversed(op)]
    n = len(items); H = 1.7 + .33 * n
    fig, ax = K.figure("Closed models: at list price never cheaper than at the maker", "fal's list price divided by the maker's list price, 30 December 2026. 1 = the same price.", h=H, left=.24, bottom=.09, top=1 - .95 / H)
    for i, (t, v, c) in enumerate(reversed(items)):
        ax.plot([1, v], [i, i], color=c, lw=4, solid_capstyle="round", zorder=2); ax.scatter([v], [i], s=80, color=c, edgecolors="white", linewidths=1.2, zorder=3); ax.text(v + (.05 if v >= 1 else -.05), i, f"{v:.2f}", va="center", ha="left" if v >= 1 else "right", fontweight="bold", fontsize=10)
    ax.axvline(1, color=C.INK, lw=1.4); k = len(op) - .5; ax.axhline(k, color=C.INK2, lw=1, ls=(0, (6, 4))); ax.text(2.72, k + .12, "closed models above", ha="right", va="bottom", fontsize=9.5, color=C.INK2); ax.text(2.72, k - .14, "models with public weights below", ha="right", va="top", fontsize=9.5, color=C.INK2)
    ax.set_yticks(range(n), [t for t, *_ in reversed(items)], fontsize=9.8); ax.set_xlim(.1, 2.75); ax.set_ylim(-.7, n - .3); ax.set_xticks([.5, 1, 1.5, 2, 2.5], ["0.5", "1", "1.5", "2", "2.5"]); ax.grid(axis="y", visible=False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/fal-ratio.svg", "Source: price pages of fal and of the makers, 30 December 2026; data/media_prices.csv and data/calc/fal_price_ratio.csv. 24 models that fal and the maker both sell. Prices for large customers are not public.", "fal's price against the maker's price", "; ".join(f"{t} {v:.2f}" for t, v, _ in items))


def rounds():
    f = sorted((r for r in K.rows("funding.csv") if r["company_id"] == ME and r["status"] != "reported"), key=lambda r: r["date"]); v = [float(r["valuation_usd_m"]) / 1000 for r in f]
    fig, ax = K.figure("From $45 million to $16 billion in 52 months".replace("$", "\\$"), "Value after each round, billions of dollars. Each step on the scale is ten times the one before.", h=4.6, bottom=.22)
    ax.plot(range(len(f)), v, color=M, lw=2.2, zorder=2); ax.scatter(range(len(f)), v, s=90, color=M, edgecolors="white", linewidths=1.4, zorder=3)
    for i, (r, a) in enumerate(zip(f, v)):
        ax.text(i, a * 1.45, Q.esc(f"${a:.2g}B" if a >= 1 else f"${round(a * 1000):g}M") if a < 10 else Q.esc("$16B"), ha="center", fontweight="bold", fontsize=11)
    ax.set_yscale("log"); ax.set_ylim(.02, 60); ax.set_yticks([.1, 1, 10], ["\\$100M", "\\$1B", "\\$10B"]); ax.yaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.set_xlim(-.5, len(f) - .5)
    ax.set_xticks(range(len(f)), [f"{r['round']}\n{K.MONTH(r['date'])}\n" + Q.esc(Q.usd(f"{float(r['amount_usd_m']):g}")) for r in f], fontsize=9.6); ax.grid(axis="x", visible=False)
    K.save(fig, "charts/fal-rounds.svg", "Source: company posts and press; the values of the first three rounds are estimates by Forge from the company's certificates (grade E); data/funding.csv. In Series E the first $150M paid 23% less for a share.", "fal's value after each funding round", "; ".join(f"{r['round']} {r['date'][:7]}: raised {r['amount_usd_m']} million, value {a:g} billion dollars" for r, a in zip(f, v)))


def clip():
    b = lambda i: float(K.bench(i)); t = [("H3 Max, fal's own figure", 3.0, C.TINT[M], "under 3"), ("H3 at Nunchux, labeled as modified", b("c214-bm-aa-h3-nunchux-turbo"), C.WAIT, None), ("H3 at MachGen, as published", b("c214-bm-aa-h3-machgen"), C.WAIT, None), ("H3 Max bought through Runware", b("fal8-bm-runware-h3max"), M, None), ("H3 at its maker", b("c214-bm-aa-h3-minimax"), C.WAIT, None), ("H3 at fal, run by a partner", b("c214-bm-aa-h3-fal"), M, None)]
    fig, ax = K.figure("One model, 4 seconds or 3 minutes: it depends on the seller", "Seconds of waiting for a clip of 5 seconds of MiniMax H3, 2026. Orange: sold by fal.", h=4.4, left=.36, bottom=.14)
    for i, (n, v, c, s) in enumerate(reversed(t)):
        ax.barh(i, v, height=.56, color=c, edgecolor=M if c == C.TINT[M] else "none", lw=1.4); ax.text(v + 2, i, s or (f"{v:.0f}" if v % 1 != .5 else f"{v:.1f}"), va="center", fontweight="bold")
    ax.set_yticks(range(len(t)), [q[0] for q in reversed(t)]); ax.set_xlim(0, 200); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/fal-clip.svg", "Source: Artificial Analysis, December 2026 (Nunchux, MachGen, the maker, H3 at fal; four of nine measured offers; grade B); one example run on Runware's page (grade D); fal, August 2026, time on a machine that is already running (grade D). The word partner is our reading of the mark \"proxy\" in fal's catalog. Sizes and routes differ.", "Seconds for a five-second clip of MiniMax H3", "; ".join(f"{n} {s or round(v)} seconds" for n, v, _, s in t))


def facetune():
    r = [("Object removal", 1.00, "vanish"), ("Skin", .78, "skin"), ("Hair color", 1.81, "hair"), ("Lighting", 2.88, "light")]
    fig, ax = K.figure("Between a tenth and four tenths less waiting", "Seconds for one edit in Facetune, before and after the move to fal", h=4.4, bottom=.15)
    for i, (n, a, k) in enumerate(r):
        v = float(K.bench("fal8-bm-facetune-" + k)); ax.bar(i - .18, a, width=.32, color=C.WAIT); ax.bar(i + .18, v, width=.32, color=M); ax.text(i - .18, a + .05, f"{a:.2f}", ha="center", fontsize=10.5); ax.text(i + .18, v + .05, f"{v:.2f}", ha="center", fontsize=10.5, fontweight="bold"); ax.text(i, max(a, v) + .32, f"{(1 - v / a) * 100:.0f}% less", ha="center", fontsize=10.5, color=C.INK2)
    ax.set_xticks(range(4), [q[0] for q in r], fontsize=11); ax.set_ylim(0, 3.7); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=t) for t, c in (("own machines", C.WAIT), ("fal", M))], loc="upper right", bbox_to_anchor=(.97, .83), ncols=2, fontsize=10)
    K.save(fig, "charts/fal-facetune.svg", "Source: fal, case Facetune, read 30 December 2026, grade D. Chips, load, prices and dates are not stated; four of nearly 70 features are shown.", "Four features of Facetune before and after", "; ".join(f"{n} {a} to {K.bench('fal8-bm-facetune-' + k)} seconds" for n, a, k in r))


def advantage():
    Q.advantage("charts/fal-advantage.svg", ME, "fal", "Clear strengths, and none that rivals could not copy")


if __name__ == "__main__":
    timeline(); doors(); stack(); work(); ratio(); rounds(); clip(); facetune(); advantage()
