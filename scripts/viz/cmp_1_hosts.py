"""Pictures for comparison 4.5.1, Baseten, Fireworks and Together. Data: data/calc/host_bill.csv, host_customers.csv, seller_ranks.csv, gpu_prices.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD
HOST = ("baseten", "fireworks", "together")


def bill():
    q = [r for r in calc("host_bill.csv") if r["call"] == "agent"]; rows = []
    q.sort(key=lambda r: float(r["dearest_to_cheapest"]))
    for r in q:
        v = [float(r[h + "_cents"]) for h in HOST]; low = min(v); same = max(v) < low * 1.0001; cells = []
        for x in v:
            up = 100 * (x / low - 1); cells.append((f"{x:.2f} cents", "" if same else "cheapest" if up < .01 else f"+{up:.0f}%", None if same else G if up < .01 else M if up > 5 else None))
        rows.append((r["model"], "", cells))
    n = sum(float(r["dearest_to_cheapest"]) < 1.0001 for r in q)
    Z.grid("svg/hosts-bill.svg", f"{n} of 8 models cost exactly the same at all three hosts", "One call of an agent: 94,000 tokens in, 91% of them read before, 1,000 tokens out. List prices, standard tier",
           "Cost of one agent's call for eight models at Baseten, Fireworks and Together: " + "; ".join(f"{a}: " + ", ".join(t for t, *_ in c) for a, _, c in rows), ("Baseten", "Fireworks", "Together"), rows,
           "Source: price pages of 29 and 30 December 2026, data/prices.csv; calculation in scripts/calc/host_bill.py. Large customers pay less; how much is not public.", legend=[(C.PANEL, "same price, or within 5%"), (G, "cheapest"), (M, "dearer")])


def ranks():
    q = calc("seller_ranks.csv"); name = {"baseten": "B", "fireworks_ai": "F", "together_ai": "T"}
    models = [m for m in dict.fromkeys(r["model"] for r in q) if len({r["company_id"] for r in q if r["model"] == m and r["company_id"] in name}) >= 2]
    models.sort(key=lambda m: -int(next(r["endpoints"] for r in q if r["model"] == m))); n = len(models); H = 1.75 + .72 * n; alt = []
    fig, ax = K.figure("No host is ahead on every model, and most standard tiers sit in the middle", "Place for speed among all measured offers of the same model. 1st is the fastest", h=H, left=.25, bottom=.55 / H, right=.95, top=1 - 1.2 / H)
    for i, m in enumerate(models):
        y = n - 1 - i; z = [r for r in q if r["model"] == m and r["company_id"] in name]; tot = int(z[0]["endpoints"])
        ax.scatter(range(1, tot + 1), [y] * tot, s=18, color=C.GRID, zorder=2); ax.text(tot + .8, y, f"of {tot}", va="center", fontsize=9.5, color=C.INK2)
        for r in z:
            k = int(r["speed_rank"]); std = r["tier"] == "Standard"
            ax.scatter([k], [y], s=290, color=N if std else "white", edgecolors=N, linewidths=1.8, zorder=4 if std else 3); ax.text(k, y - .012, name[r["company_id"]], ha="center", va="center", color="white" if std else N, fontweight="bold", fontsize=10.5, zorder=5)
            alt.append(f"{m.replace(' (max)', '')}, {r['company_id'].split('_')[0]}{'' if std else ' fast tier'}: {k} of {tot}")
    ax.set_yticks(range(n), [m.replace(" (max)", "") for m in reversed(models)]); ax.set_ylim(-.6, n - .4); ax.set_xlim(0, 32.5); ax.set_xticks([1, 10, 20, 29], ["1st", "10th", "20th", "29th"]); ax.grid(False); ax.spines["left"].set_visible(False)
    fig.legend(handles=[K.plt.Line2D([], [], marker="o", color=N, ls="", ms=11, label="standard tier"), K.plt.Line2D([], [], marker="o", mfc="white", mec=N, mew=1.8, ls="", ms=11, label="fast tier"), K.plt.Line2D([], [], ls="", label="B Baseten, F Fireworks, T Together")], loc="upper left", bbox_to_anchor=(.02, 1 - .76 / H), ncols=3, fontsize=10)
    K.save(fig, "charts/hosts-ranks.svg", "Source: Artificial Analysis, provider table, 30 December 2026; ranks are our count, data/calc/seller_ranks.csv. Shown: every open model with at least eight measured offers that two or three of the hosts sell.", "Speed ranks of three hosts on five models", "; ".join(alt))


def chips():
    p = K.rows("gpu_prices.csv"); ids = {"H100": ("bt-gpu-04", "fireworks-01", "together-01"), "B200": ("bt-gpu-06", "fireworks-02", "together-02"), "B300": ("bt-gpu-07", "fireworks-03", "together-03"), "GB300": ("bt-gpu-08", "fireworks-04", "together-04")}
    val = {r["gpu_price_id"]: float(r["usd_per_gpu_hour"]) for r in p}; lines = [(g, [(val[a], c, m, f"${val[a]:.2f}" if k in (1, 2) else "" if val[a] == val[i[1]] else f"_${val[a]:.2f}") for k, (a, c, m) in list(enumerate(zip(i, (C.INK2, M, N), ("s", "o", "D"))))[::-1]]) for g, i in ids.items()]
    Z.dots("charts/hosts-chips.svg", "Rented by the hour, the same chip costs least at Together", "Dollars for one chip for one hour behind a customer's own model, no contract", lines,
           "Source: price pages of 29 December 2026, data/gpu_prices.csv. Each price includes the software of the host. What else is included differs.", "; ".join(f"{g}: Baseten {val[i[0]]}, Fireworks {val[i[1]]}, Together {val[i[2]]} dollars" for g, i in ids.items()),
           left=.1, legend=[(C.INK2, "s", "Baseten"), (M, "o", "Fireworks"), (N, "D", "Together")], ticks=[5, 10, 15, 20], fmt="${:g}")


def customers():
    v = {r["group"][6:]: int(r["companies"]) for r in calc("host_customers.csv")}; b, f, t, t3 = v["Baseten"], v["Fireworks AI"], v["Together AI"], v["all three"]; bf, bt, ft = v["Baseten and Fireworks AI"], v["Baseten and Together AI"], v["Fireworks AI and Together AI"]
    line = lambda lab, tot, p, q: (f"{lab} ({tot})", [("only this host of the three", tot - p - q + t3, C.WAIT), ("one other as well", p + q - 2 * t3, C.TINT[M]), ("both others as well", t3, M)])
    rows = [line("Baseten", b, bf, bt), line("Fireworks", f, bf, ft), line("Together", t, bt, ft)]
    Z.share("charts/hosts-customers.svg", f"{v['two of the three'] + t3} of {v['one of the three'] + v['two of the three'] + t3} companies name two or three of these hosts as suppliers", "Companies that name a host in their public list of suppliers, by how many of the three they name", rows,
            "Source: Third Party Index, lists of 31 December 2026, our count, data/calc/host_customers.csv. The lists cover firms that publish their suppliers. They do not say for which work, or how much.", "; ".join(f"{a}: " + ", ".join(f"{n} {k}" for n, k, _ in z) for a, z in rows), left=.17)


if __name__ == "__main__":
    bill(); ranks(); chips(); customers()
