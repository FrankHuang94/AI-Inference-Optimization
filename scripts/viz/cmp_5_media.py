"""Pictures for comparison 4.5.5, fal and other media sellers. Data: data/calc/media_seller_ratio.csv, media_rank_summary.csv, media_who_runs.csv."""
import statistics as st
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD
SELL = (("runware", "Runware"), ("replicate", "Replicate"), ("wavespeedai", "WaveSpeedAI"), ("deepinfra", "DeepInfra"), ("prodia", "Prodia"), ("fal", "fal"))


def ratio():
    q = [r for r in calc("media_seller_ratio.csv") if r["weights"] == "closed"]; H = 4.7; fig, ax = K.figure("For closed models fal is the dearest shop of the six", "List price divided by the maker's own price, eleven closed models for pictures and video. 1 = same price", h=H, left=.18, bottom=.17, top=.82, right=.95); alt = []
    for i, (k, name) in enumerate(reversed(SELL)):
        v = [float(r[k + "_ratio"]) for r in q if r[k + "_ratio"]]; ax.plot([min(v), max(v)], [i, i], color=C.GRID, lw=5, zorder=1, solid_capstyle="round"); seen = {}; same = sum(.98 <= x <= 1.02 for x in v)
        ax.scatter([1], [i], s=330, color=C.WAIT, edgecolors="white", linewidths=1, zorder=4); ax.text(1, i - .015, str(same), ha="center", va="center", fontsize=10.5, fontweight="bold", zorder=5)
        for x in sorted(x for x in v if not .98 <= x <= 1.02):
            b = round(x, 1); n = seen.get(b, 0); seen[b] = n + 1; ax.scatter([x], [i + .17 * n + (.27 if 1 < x < 1.08 else 0)], s=70, color=M if x > 1 else G, edgecolors="white", linewidths=.9, zorder=3)
        m = st.median(v); up = sum(x > 1.02 for x in v); ax.text(2.2, i, f"middle {m:g}\n{up} of {len(v)} dearer", va="center", fontsize=9.6, fontweight="bold" if k == "fal" else "normal"); alt.append(f"{name}: {len(v)} models, middle {m:g}, {up} dearer than the maker, highest {max(v):g}")
    ax.axvline(1, color=C.INK2, lw=1.4, ls=(0, (6, 4)), zorder=0); ax.set_yticks(range(len(SELL)), [n for _, n in reversed(SELL)]); ax.set_xlim(.6, 2.75); ax.set_ylim(-.55, len(SELL) - .4); ax.set_xticks([.7, 1, 1.25, 1.5, 2], ["0.7×", "1×", "1.25×", "1.5×", "2×"]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/media-ratio.svg", "Source: price pages of the sellers and the makers, 31 December 2026, data/calc/media_seller_ratio.csv, grade B. Gray: number of models within 2% of the maker's price. Orange: one model above it. WaveSpeedAI also prints sale prices that are 5% to 10% lower. What large customers pay is not public.", "Price of closed media models at six sellers against the maker", "; ".join(alt))


def speed():
    name = {"nunchux_ai": "Nunchux", "prodia": "Prodia", "machgen_ai": "MachGen", "deepinfra": "DeepInfra", "replicate": "Replicate", "fal": "fal", "runware": "Runware", "wavespeedai": "WaveSpeedAI"}; q = {r["seller"]: r for r in calc("media_rank_summary.csv")}
    big = ("fal", "runware", "wavespeedai"); items = [(f"{n} ({q[k]['models']})", 100 * float(q[k]["share_of_rivals_faster_middle"]), M if k in big else N, f"{100 * float(q[k]['share_of_rivals_faster_middle']):.0f}%") for k, n in name.items()]
    Z.bars("charts/media-speed.svg", "The shops with the longest lists are the slowest", "Share of rivals that deliver the same model sooner, middle of all models. In brackets: models measured", items,
           "Source: Artificial Analysis, pictures and video, 31 December 2026, one request at a time; places are our count, data/calc/media_rank_summary.csv, grade B. Orange: the three widest shops. Nunchux is measured with versions that it has altered, Runware with plain ones, the others with a mix. fal's H3 Max is not measured. The test says nothing about heavy load.",
           "; ".join(f"{a}: {t} of rivals faster" for a, _, _, t in items), left=.2, xmax=100)


def runs():
    lines = [(f"{r['seller']}, {'video' if r['kind'].startswith('video') else 'pictures'}", [("runs it itself", int(r["run_by_itself"]), N), ("passes it on", int(r["passed_on"]), M), ("not marked", int(r["not_marked"]), C.WAIT)]) for r in calc("media_who_runs.csv")]
    Z.share("charts/media-runs.svg", "Most video models are passed on to somebody else", "Entries in the sellers' own catalogs, by who runs the model", lines,
            "Source: catalogs of the three sellers, 31 December 2026, our count, data/calc/media_who_runs.csv, grade B. Replicate, WaveSpeedAI and Prodia do not mark it for every model.", "; ".join(f"{a}: " + ", ".join(f"{v} {n}" for n, v, _ in p) for a, p in lines), left=.22, small=.04)


def open_model():
    r = next(x for x in calc("media_seller_ratio.csv") if x["model"].startswith("FLUX.2 [klein] 4B")); v = sorted([("Black Forest Labs, the maker", float(r["maker_usd"]))] + [(n, float(r[k + "_usd"])) for k, n in SELL if r[k + "_usd"]], key=lambda t: t[1])
    Z.bars("charts/media-open.svg", "For an open model the order turns round", "Cents for one picture of one megapixel with FLUX.2 [klein] 4B, a model that anybody may run", [(n, 100 * p, M if n == "fal" else C.INK2 if "maker" in n else C.WAIT, f"{100 * p:g}") for n, p in v],
           "Source: price pages, 31 December 2026, data/calc/media_seller_ratio.csv, grade B. Runware bills computing time; its figure is from two runs printed on its page.", "; ".join(f"{n} {100 * p:g} cents" for n, p in v), left=.32)


if __name__ == "__main__":
    ratio(); speed(); runs(); open_model()
