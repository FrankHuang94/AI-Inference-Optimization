"""Pictures for page 4.9 (people and origins). Data: data/calc/origin_edges.csv, company_origins.csv, breakthrough_people.csv, steering_seats.csv; counts from scripts/calc/origins.py."""
import math
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parents[1] / "calc"))
import palette as C
import chartkit as K
import mini_kit as Z
import origins as O

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD
nick = lambda n: n.split(" (")[0].replace("Approaching.AI", "Approaching.AI")


def network():
    q = O.read("origin_edges.csv"); firms = {}
    for r in q: firms.setdefault(r["parent"], {})[r["company"]] = r["in_count_of_41"] == "yes"
    col = {"UC Berkeley": N, "MIT": X, "Stanford": C.INK2, "Tsinghua": C.INK2, "Technion": C.INK2, "Carnegie Mellon": C.INK2, "University of Chicago": C.INK2, "Google": C.WAIT, "Meta": C.WAIT, "Intel": C.WAIT, "Uber": C.WAIT}; use = {p for p, f in firms.items() if len(f) > 1}
    if use != set(col): raise SystemExit(f"origin_edges.csv: origins with two or more firms have changed: {use ^ set(col)}")
    left = []
    for p in col:
        also = [nick(f) for f, inside in firms[p].items() if not inside]; left.append((p, p + (f". Also {', '.join(also)}" if also else ""), col[p]))
    right = []; edges = []
    for p in col:
        for f, inside in firms[p].items():
            if inside:
                edges.append((p, f, col[p]))
                if f not in [i for i, *_ in right]: right.append((f, nick(f), C.INK2))
    c = Z.network("svg/people-network.svg", "A few laboratories and teams stand behind many firms", f"Schools and companies with two or more firms, and {len(right)} of the 41 firms on our pages", "; ".join(f"{p}: {', '.join(nick(f) for f, i in firms[p].items() if i)}" for p in col), [left, right], edges,
                  "Source: university pages, company posts, papers and press, 2013 to 2026, data/calc/origin_edges.csv. Several lines to one firm: people from several places. Weak cases included. Blue and violet: the two schools with five firms each. Dark gray: other schools. Pale: companies.", heads=("Where founders and leaders came from", "Their firm"), colw=[330, 250], boxh=28, gap=5)
    print("crossings", c)


def boxes():
    a, b = O.boxes(False), O.boxes(True); names = ["laboratory only", "both", "big company only", "neither"]; col = [N, X, C.INK2, C.WAIT]; H = 3.3; fig, ax = K.figure(f"{a['laboratory only'] + a['both']} of 41 have a founder from a laboratory, {b['laboratory only'] + b['both']} with weak cases", "Number of firms by origin of their founders", h=H, left=.2, right=.96, top=.68, bottom=.12)
    for y, c, lab in ((1, a, "clear cases only"), (0, b, "with weak cases")):
        x = 0
        for n, k in zip(names, col):
            v = c[n]; ax.barh(y, v, left=x, height=.6, color=k, edgecolor="white", linewidth=2); ax.text(x + v / 2, y, str(v), ha="center", va="center", color="white" if k != C.WAIT else C.INK, fontweight="bold", fontsize=12); x += v
    ax.set_yticks([1, 0], ["clear cases only", "with weak cases"]); ax.set_xlim(0, 41.4); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False); ax.set_ylim(-.5, 1.5)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=k, label=n) for n, k in zip(names, col)], loc="upper left", bbox_to_anchor=(.02, .795), ncols=4, fontsize=10)
    K.save(fig, "charts/people-boxes.svg", "Source: data/calc/company_origins.csv, December 2026, our count by the written rule. A weak case fits the letter of the rule, but the proof is thin.", "Origins of the founders of 41 firms", "; ".join(f"{n}: {a[n]}, with weak cases {b[n]}" for n in names))


def berkeley():
    items = [("2013", "AMPLab gives Databricks", N), ("2019", "RISELab gives Anyscale", N), ("2022, 2023", "Sky opens. First code of vLLM", N), ("Jun 2025", "A founder of Databricks gives $100M to an institute", M), ("Oct 2025, Jan 2026", "Lightspeed gives Sky $500,000, then leads Inferact's round with a16z", M), ("Sep 2026", "Berkeley owns shares of Databricks", G)]
    Z.strip("svg/people-berkeley.svg", "The money comes back", "Berkeley's laboratories and their firms", "; ".join(f"{a}: {b}" for a, b, _ in items), items, "Source: pages of the laboratories, Laude Institute, Databricks, Lightspeed and Inferact, 2013 to 2026, grades B to E.")


def gap():
    g = [(a, n) for a, n, inside, _ in O.gaps() if inside]; items = [(nick(n), a, B if a < 0 else N, f"{a:.1f}") for a, n in g]; lo = min(a for a, _ in g); n = len(items); H = 1.5 + .3 * n; fig, ax = K.figure("About two years from the idea to the firm", "Years from the first paper or first code to the start of the firm", h=H, left=.2, right=.95, top=1 - .95 / H, bottom=.62 / H)
    for i, (lab, v, c, t) in enumerate(reversed(items)):
        ax.plot([0, v], [i, i], color=C.GRID, lw=4.5, zorder=1); ax.scatter([v], [i], s=85, color=c, zorder=3, edgecolors="white"); ax.text(v + .14, i, t, va="center", fontsize=10, fontweight="bold")
    ax.axvline(0, color=C.INK2, lw=1.2); ax.set_yticks(range(n), [q[0] for q in reversed(items)]); ax.set_ylim(-.7, n - .3); ax.set_xlim(lo - .3, 6.4); ax.set_xticks([-1, 0, 1, 2, 3, 4, 5, 6], ["firm first", "same time", "1 year", "2", "3", "4", "5", "6"]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/people-gap.svg", "Source: first papers and first code changes, 2010 to 2026, data/calc/company_origins.csv, grades A to E. A firm with only a founding year can be off by half a year.", "Years from the first public work to the firm", "; ".join(f"{a}: {t}" for a, _, _, t in items))


def values():
    v = O.values(); lab = lambda o: o["founder_from_laboratory"] in ("yes", "weak"); rows = [("services, no laboratory", O.SERVICES, False, M), ("services, laboratory", O.SERVICES, True, N), ("tools, no laboratory", O.TOOLS, False, M), ("tools, laboratory", O.TOOLS, True, N)]; sold = next(float(r["price_usd_m"]) for r in K.rows("deals.csv") if r["deal_id"] == "h8-deal-amazon-decart26"); H = 4.6; fig, ax = K.figure("Services reach higher values than tools, with a laboratory or without", "Last public value of a firm or price of its sale. Each step to the right multiplies", h=H, left=.23, right=.96, top=.83, bottom=.14); desc = []; count = 0
    for i, (name, kinds, is_lab, c) in enumerate(reversed(rows)):
        z = sorted([(a, nick(o["name"])) for a, o in v.values() if o["group"] in kinds and lab(o) == is_lab] + ([(sold, "Decart's software (agreed)")] if name == "tools, laboratory" else [])); count += len(z); last = {}
        for a, n in z:
            weak = "Decart's" in n or n in ("Gimlet Labs", "Predibase", "Nunchux AI"); ax.scatter([a], [i], s=95, color="white" if weak else c, zorder=3, edgecolors=c if weak else "white", linewidths=2 if weak else 1)
        up = [-9] * 5
        for a, n in z:
            x = math.log10(a); w = .0265 * len(n) + .05; lane = next(k for k in range(5) if x - w > up[k])
            up[lane] = x + w; ax.annotate(n, (a, i), xytext=(0, [9, -19, 21, -31, 33][lane]), textcoords="offset points", ha="center", fontsize=8.8)
        desc.append(f"{name}: " + ", ".join(f"{n} {a / 1000:.2g} billion" for a, n in reversed(z)))
    ax.set_xscale("log"); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.set_xticks([100, 1000, 10000, 100000], [r"\$100 million", r"\$1 billion", r"\$10 billion", r"\$100 billion"]); ax.set_xlim(70, 500000); ax.set_yticks(range(4), [r[0] for r in reversed(rows)]); ax.set_ylim(-.75, 3.6); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/people-values.svg", f"Source: data/funding.csv and data/deals.csv, {count} values, 2023 to 2026, grades A to E. Empty circle: a weak case, or a sale that is agreed and not closed (Decart's software, press). Talks are left out. Databricks earns mostly with data.", "Last public value by kind of product and origin", "; ".join(desc))


def fates():
    c = Counter(r["fate"] for r in O.read("breakthrough_people.csv")); names = [("A", "founded or helped to lead an inference firm", N), ("B", "works for a maker of models", X), ("C", "works for a very large company", C.INK2), ("D", "other firm or non-profit", C.WAIT), ("E", "university or institute only", C.WAIT), ("F", "not found", C.GRID)]; items = [(n, c[k], col, str(c[k])) for k, n, col in names]
    Z.bars("charts/people-fates.svg", f"A quarter of the {sum(c.values())} inventors went into firms that sell inference", "People named as solvers in the twelve breakthrough stories, 31 December 2026", items, "Source: public pages of December 2026, data/calc/breakthrough_people.csv, one place for each person, first match from top to bottom, our sorting. The first bar also counts firms that a person has left or sold.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.4)


def seats():
    q = O.read("steering_seats.csv"); c = {}
    for r in q: c.setdefault(r["project"], Counter())[r["works_at"]] += 1
    print({k: dict(v) for k, v in c.items()})
    rows = [("vLLM", "11 leads", [("Inferact 5", "", X), ("Red Hat 4", "", None), ("NVIDIA 1, Meta 1", "", None)]), ("SGLang", "18 who drive merges", [("RadixArk 9", "", X), ("Meta 4", "", None), ("NVIDIA, AMD and others", "", None)]), ("LMCache", "18 committers", [("Tensormesh 7", "", X), ("university 2, Intel 2", "", None), ("IBM, AMD, NVIDIA, RadixArk and others", "", None)]), ("Mooncake", "4 owners of the code", [("Approaching.AI 1", "", X), ("Alibaba Cloud 2", "", None), ("9#AISoft 1", "", None)])]
    Z.grid("svg/people-seats.svg", "Rivals sit at the same table", "Who steers four open projects, and who pays them", "; ".join(f"{a}, {b}: " + ", ".join(p[0] for p in z) for a, b, z in rows), ("The firm built on it", "Second", "Others"), rows, "Source: member lists of the projects, 31 December 2026, data/calc/steering_seats.csv and maintainers_by_employer.csv. Employers by address, own pages or posts.", first=190)


if __name__ == "__main__":
    network(); boxes(); berkeley(); gap(); values(); fates(); seats()
