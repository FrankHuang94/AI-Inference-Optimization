"""Pictures for business case 4.6.2 (turning an open-source engine into a company). Data: data/calc/open_source_companies.csv, open_source_mix.csv, open_source_events.csv, project_share_by_year.csv, project_share_new.csv."""
import re
import sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD
NEW = ("Inferact", "RadixArk", "Tensormesh")


def years():
    q = [r for r in calc("open_source_companies.csv") if r["years_to_company"]]; n = len(q); H = 1.75 + .46 * n; fig, ax = K.figure("The new firms were founded faster. Revenue is still to come", "Years since the first release of the free program", h=H, left=.24, right=.96, top=1 - 1.2 / H, bottom=.62 / H); desc = []
    for i, r in enumerate(reversed(q)):
        a = float(r["years_to_company"]); b = float(r["years_founding_to_that"]) if re.fullmatch(r"\d+", r["years_founding_to_that"] or "") else None; end = a + b if b else a
        ax.plot([0, end], [i, i], color=C.GRID, lw=5, zorder=1, solid_capstyle="round"); ax.scatter([0], [i], s=80, color=C.INK2, zorder=3, edgecolors="white"); ax.scatter([a], [i], s=95, color=N, zorder=3, edgecolors="white")
        if b: ax.scatter([end], [i], s=95, color=M, marker="s", zorder=3, edgecolors="white")
        else: ax.text(a + .22, i, "no revenue known", va="center", fontsize=9.6, color=C.INK2)
        ax.annotate(f"{a:.1f}", (a, i), xytext=(0, 8), textcoords="offset points", ha="center", fontsize=9.6, fontweight="bold"); desc.append(f"{r['company']}: company after {a:.1f}, revenue after {end:.1f} years" if b else f"{r['company']}: company after {a:.1f} years, no revenue known")
        if b: ax.annotate(f"{end:.0f}", (end, i), xytext=(0, 8), textcoords="offset points", ha="center", fontsize=9.6, fontweight="bold")
    ax.set_yticks(range(n), [f"{r['company']} ({r['project'].replace('Apache ', '').split(',')[0]})" for r in reversed(q)]); ax.set_ylim(-.6, n - .2); ax.set_xlim(-.2, 9.6); ax.set_xticks(range(0, 10, 2), ["0"] + [f"{x} years" for x in range(2, 10, 2)]); ax.grid(axis="y", visible=False)
    fig.legend(handles=[K.plt.Line2D([], [], marker=m, color=c, ls="", ms=8, label=t) for c, m, t in ((C.INK2, "o", "first release"), (N, "o", "company"), (M, "s", "first known revenue"))], loc="upper left", bbox_to_anchor=(.02, 1 - .74 / H), ncols=3, fontsize=10, handletextpad=.2)
    K.save(fig, "charts/oss-years.svg", "Source: prospectuses, code histories and company posts, 2010 to 2026, data/calc/open_source_companies.csv, grades A to D. HashiCorp: from Vagrant.", "Years from release to company and to revenue", "; ".join(desc))


def licenses():
    ev = {(r["date"], r["who"]): r for r in calc("open_source_events.csv")}
    pick = [("2018-12-14", "Confluent", "14 Dec 2018", "Confluent closes its own additions. Kafka stays free", B), ("2021-01-14", "Elastic", "14 Jan 2021", "Elastic leaves the open license", B), ("2021-01", "Amazon", "Jan 2021", "Amazon answers with a copy of its own", X), ("2023-06-21", "Red Hat", "21 Jun 2023", "Red Hat gives exact sources to customers only", B), ("2023-08", "HashiCorp", "Aug 2023", "HashiCorp leaves the open license", B), ("2023-09-20", "Linux Foundation", "20 Sep 2023", "A foundation takes in a free copy, OpenTofu", X), ("2024-08-29", "Elastic", "29 Aug 2024", "Elastic adds an open license again", G)]
    for d, w, *_ in pick:
        if (d, w) not in ev: raise SystemExit(f"open_source_events.csv: no row {d} {w}")
    Z.strip("svg/oss-licenses.svg", "Every closing brought a copy, or left the core open", "Red: something closed. Violet: answer of the others. Green: opened again", "; ".join(f"{t}: {e}" for *_, t, e, _ in pick), [(t, e, c) for _, _, t, e, c in pick], "Source: posts of Confluent, Elastic, Amazon, Red Hat and the Linux Foundation, 2018 to 2024, data/calc/open_source_events.csv.")


def mix():
    q = calc("open_source_mix.csv"); want = [("Elastic", "fiscal year to April 2018"), ("Elastic", "fiscal year to April 2026"), ("Confluent", "2019"), ("Confluent", "2025"), ("HashiCorp", "fiscal year to January 2019"), ("HashiCorp", "fiscal year to January 2024")]; n = len(want); H = 1.75 + .46 * n
    fig, ax = K.figure("The hosted service won, at two of three", "Share of revenue in percent", h=H, left=.3, right=.96, top=1 - 1.2 / H, bottom=.45 / H); names, desc = [], []
    for i, (c, p) in enumerate(reversed(want)):
        r = next(x for x in q if x["company"] == c and x["period"] == p); h, t = float(r["hosted_pct"]), float(r["training_consulting_pct"]); y = i + (-.12 if i % 2 else .12)
        ax.barh(y, h, height=.6, color=N); ax.barh(y, 100 - h - t, left=h, height=.6, color=C.GRID); ax.barh(y, t, left=100 - t, height=.6, color=C.WAIT); ax.text(h + 1.2 if h < 8 else h / 2, y, f"{h:.0f}%", va="center", ha="left" if h < 8 else "center", color=C.INK if h < 8 else "white", fontweight="bold", fontsize=10.5); names.append((y, f"{c}, {p.replace('fiscal year', 'year')}")); desc.append(f"{c} {p}: hosted {h:.0f}")
    ax.set_yticks([a for a, _ in names], [b for _, b in names]); ax.set_xlim(0, 100); ax.set_ylim(-.5, n - .3); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=t) for c, t in ((N, "hosted service"), (C.GRID, "programs on own machines, with support"), (C.WAIT, "training and consulting"))], loc="upper left", bbox_to_anchor=(.02, 1 - .74 / H), ncols=3, fontsize=10)
    K.save(fig, "charts/oss-mix.svg", "Source: prospectuses and annual reports, 2018 to 2026, data/calc/open_source_mix.csv, grade A. Confluent 2019: our division.", "Where the money came from at three firms", "; ".join(desc))


def share():
    old = {r["company"]: float(r["by_person_pct"]) for r in calc("project_share_by_year.csv") if r["year"] == "2026"}; new = {r["company"]: float(r["by_person_pct"]) for r in calc("project_share_new.csv") if r["period"] == "2026"}; proj = {r["company"]: r["project"] for r in calc("project_share_by_year.csv")} | {r["company"]: r["project"] for r in calc("project_share_new.csv")}; nice = {"elasticsearch": "Elasticsearch", "ray": "Ray", "terraform": "Terraform", "kafka": "Kafka", "spark": "Spark", "vllm": "vLLM", "sglang": "SGLang"}
    items = [(f"{c} in {nice.get(proj[c], proj[c])}", v, X if c in new else N, f"{int(v + .5)}%") for c, v in sorted((old | new).items(), key=lambda t: -t[1])]
    Z.bars("charts/oss-share.svg", "The young firms write less of their engine than the older ones do", "Share of all changes in 2026, by person. Violet: the three new firms", items, "Source: code histories of 2026, our count, grade A. People who never used a company address are missing, so every share is at least that large.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.27)


def ends():
    Z.layers("svg/oss-ends.svg", "IBM owns three of the five", "Where the firms stand on 31 December 2026", "IBM: Red Hat 34 billion dollars in 2019, HashiCorp 6.4 in 2025, Confluent 11 in 2026. Stock market: Elastic. Private: Databricks. Open: Inferact, RadixArk, Tensormesh.",
             [("Bought by IBM", [("Red Hat", "$34 billion, July 2019", M), ("HashiCorp", "$6.4 billion, February 2025", M), ("Confluent", "$11 billion, March 2026", M)]), ("Independent", [("Elastic", "listed since 2018", N), ("Databricks", "private, $236 billion by its last round", N)]), ("Still open", [("Inferact", "vLLM, no revenue known", X), ("RadixArk", "SGLang, no revenue known", X), ("Tensormesh", "LMCache, no revenue known", X)])],
             "Source: company releases and filings, 2019 to 2026, rows in data/deals.csv and data/funding.csv. Prices of the last two purchases: enterprise value.")


if __name__ == "__main__":
    years(); licenses(); mix(); share(); ends()
