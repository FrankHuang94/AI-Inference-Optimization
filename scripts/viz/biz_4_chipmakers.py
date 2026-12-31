"""Pictures for business case 4.6.4, why chip makers buy inference software companies. Data: data/calc/chipmaker_buys.csv, chipmakers_in_projects.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def years():
    q = calc("chipmaker_buys.csv"); ys = [str(y) for y in range(2018, 2027)]; grp = lambda r: "NVIDIA" if r["buyer"] == "NVIDIA" else "AMD" if r["buyer"].startswith("AMD") else "others"; col = {"NVIDIA": G, "AMD": X, "others": C.WAIT}
    fig, ax = K.figure(f"{len(q)} purchases of software by chip makers, {sum(r['date'][:4] in ('2025', '2026') for r in q)} of them in the last two years", "Purchases, licenses with hiring, and purchases of parts, by year", h=4.0, left=.05, right=.97, top=.72, bottom=.14); alt = []
    for i, y in enumerate(ys):
        z = [grp(r) for r in q if r["date"].startswith(y)]; low = 0
        for g in ("NVIDIA", "AMD", "others"):
            n = z.count(g)
            if n:
                ax.bar(i, n, bottom=low, width=.6, color=col[g], edgecolor="white", lw=1.2); ax.text(i, low + n / 2, n, ha="center", va="center", color=C.INK if g == "others" else "white", fontsize=10); low += n
        ax.text(i, low + .25, low, ha="center", fontweight="bold"); alt.append(f"{y}: {low}, of them NVIDIA {z.count('NVIDIA')}, AMD {z.count('AMD')}")
    ax.set_xticks(range(len(ys)), ys); ax.set_yticks([]); ax.set_ylim(0, 11.8); ax.grid(False); ax.spines["left"].set_visible(False); fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=t) for t, c in col.items()], loc="upper left", bbox_to_anchor=(.02, .82), ncols=3, fontsize=10)
    K.save(fig, "charts/buys-years.svg", "Source: data/calc/chipmaker_buys.csv, to 31 December 2026, with a link for each. Hugging Face (2026) is agreed, not closed; Inception (2026) is only reported.", "Purchases of inference software by chip makers, 2018 to 2026", "; ".join(alt))


def words():
    q = {r["target"]: r for r in calc("chipmaker_buys.csv")}; own = (("Ampere on OnSpecta, 2021", "OnSpecta"), ("AMD on Nod.ai, 2023", "Nod.ai"), ("Infineon on Imagimob, 2023", "Imagimob")); wide = (("Qualcomm on Modular, 2026", "Modular"), ("AMD on Brium, 2025", "Brium"), ("NVIDIA on Hugging Face, 2026", "Hugging Face"))
    say = lambda t: '"' + q[t]["buyer_reason_quote"] + '"'
    Z.layers("svg/buys-words.svg", "What the buyers say they want", "One sentence each, from releases and interviews", "; ".join(f"{a}: {say(t)}" for a, t in own + wide), [("For the buyer's own chips", [(a, say(t), M) for a, t in own]), ("For many kinds of chips", [(a, say(t), N) for a, t in wide])],
             "Source: data/calc/chipmaker_buys.csv, with a link for each quote. NVIDIA gave no reason for OctoAI, Deci, CentML, Lepton and OmniML.", first=170)


def fate():
    q = [r for r in calc("chipmaker_buys.csv") if r["scope"] == "core"]; n = lambda k, v: sum(r[k] == v for r in q); H = 3.9
    a = [("lives on", n("product_state", "lives_on"), G), ("ended or folded in", n("product_state", "ended_or_folded"), B), ("open", n("product_state", "pending"), N), ("not checked", n("product_state", "not_checked"), C.WAIT)]
    b = [("kept", n("other_chips_state", "kept"), G), ("ended", n("other_chips_state", "ended"), B), ("restricted", n("other_chips_state", "restricted"), M), ("never there", n("other_chips_state", "never"), C.DRAFT)]
    fig, axs = K.plt.subplots(2, 1, figsize=(9.6, H)); fig.subplots_adjust(top=.7, bottom=.12, left=.04, right=.97, hspace=1.1); fig.text(.03, 1 - .32 / H, "Most products end, and half of the open doors close", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / H, f"{len(q)} purchases and hires of firms whose main work was to run, shrink or compile models", fontsize=10.5, color=C.INK2, va="center")
    for ax, parts, t in ((axs[0], a, "The product for users"), (axs[1], b, "Support for the chips of others, where a document exists")):
        tot = sum(v for _, v, _ in parts); x = 0; ax.set_title(f"{t} ({tot})", loc="left", fontsize=11, fontweight="bold")
        for name, v, c in parts:
            ax.barh(0, v / tot, left=x, height=.7, color=c, edgecolor="white", lw=2); ax.text(x + v / tot / 2, 0, str(v), ha="center", va="center", color=C.INK if c in (C.WAIT, C.DRAFT) else "white", fontweight="bold"); ax.text(x + v / tot / 2, -.62, name, ha="center", va="center", fontsize=9.8); x += v / tot
        ax.set_xlim(0, 1); ax.set_ylim(-.85, .4); ax.set_xticks([]); ax.set_yticks([]); ax.grid(False); [z.set_visible(False) for z in ax.spines.values()]
    K.save(fig, "charts/buys-fate.svg", "Source: data/calc/chipmaker_buys.csv, state of 31 December 2026: code, documentation, notices and staff pages. Open: we found no closing of the sale.", "What became of the products and of support for other chips", "Products: " + ", ".join(f"{t} {v}" for t, v, _ in a) + ". Other chips: " + ", ".join(f"{t} {v}" for t, v, _ in b))


def neutral():
    rows = [("OctoAI", "NVIDIA, 2024", [("Chips of NVIDIA, AMD and Amazon", "", None), ("Closed", "", B)]), ("Deci", "NVIDIA, 2024", [("Models for Qualcomm and Intel chips, too", "", None), ("Platform gone", "", B)]), ("Codeplay", "Intel, 2022", [("Plug-ins for NVIDIA and AMD chips", "", None), ("\"no longer supported\", December 2026", "", B)]),
            ("Nexa AI", "Qualcomm, 2026", [("\"on any hardware\"", "", None), ("\"runs only on Qualcomm Snapdragon\"", "", B)]), ("Cartesiam", "STMicroelectronics, 2021", [("Small chips of many makers", "", None), ("Others only with a special license", "", M)]), ("Edge Impulse", "Qualcomm, 2025", [("Boards of many makers", "", None), ("Still boards of a dozen makers", "", G)]), ("Modular", "Qualcomm, 2026", [("NVIDIA and AMD", "", None), ("NVIDIA and AMD, and now Qualcomm", "", G)])]
    Z.grid("svg/buys-neutral.svg", "Neutral before the sale, and after it?", "Seven tools that ran on the chips of several makers", "; ".join(f"{a}, bought by {b}: before {p[0][0]}, after {p[1][0]}" for a, b, p in rows), ("Before", "After"), rows, "Source: code, documentation, releases and license texts, 2024 to 2026; links in data/calc/chipmaker_buys.csv.", legend=[(B, "ended"), (M, "restricted"), (G, "kept so far")], first=205)


def ways():
    p = {(r["project"], r["company"]): r for r in calc("chipmakers_in_projects.csv") if r["period"] == "2026H2"}; amd = p[("vLLM", "AMD")]
    items = [("Buy the firm", "AMD: Nod.ai, 2023", M), ("License and hire", "NVIDIA: Groq, $17B, 2025", M), ("Open your own software", "NVIDIA: Dynamo and Run:ai; AMD: ROCm", N), ("Send people", f"AMD: {amd['people']} people in vLLM in half a year", N), ("Invest around a project", "NVIDIA and AMD: RadixArk (SGLang), 2026", X)]
    Z.layers("svg/buys-ways.svg", "Five ways for a chip maker to get good software", "Orange: pays for a firm. Blue: gives work or code. Violet: takes a share", "; ".join(f"{a}: {b}" for a, b, _ in items), [("One example each", items)], "Source: data/deals.csv, data/funding.csv and data/calc/chipmakers_in_projects.csv (second half of 2026).", first=110)


if __name__ == "__main__":
    years(); words(); fate(); neutral(); ways()
