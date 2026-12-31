"""Pictures for the index of the 35 short profiles (4.4). Data: data/calc/short_profiles.csv, company_life.csv."""
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD
Q = calc("short_profiles.csv"); GROUPS = list(dict.fromkeys(r["group"] for r in Q))


def engines():
    f = lambda k: [r["name"] for r in Q if r["engine"] == k]; cut = lambda v, n: [v[i:i + n] for i in range(0, len(v), n)]; rows = []
    for name, key, col, n in (("Its own, closed", "own_closed", N, 6), ("Open, by others or with others", "open", G, 6), ("No engine needed", "none", C.WAIT, 6), ("Not stated", "not_stated", C.INK2, 6)):
        for i, part in enumerate(cut(f(key), n)):
            rows.append((f"{name}: {len(f(key))}" if i == 0 else "", [(p, "", col) for p in part]))
    Z.layers("svg/short-engines.svg", f"{len(f('open'))} of {len(Q)} run on open engines, {len(f('own_closed'))} on their own", "The engine behind what customers buy, 31 December 2026", "; ".join(f"{k}: {', '.join(f(k))}" for k in ("own_closed", "open", "none", "not_stated")), rows, "Source: the six profile pages, data/calc/short_profiles.csv, December 2026, our sorting.", first=150, cols=6)


def tests():
    c = Counter(r["outside_test"] for r in Q); items = [("a neutral test", c["yes"], G, str(c["yes"])), ("only by an interested party or second hand", c["interested"], C.WAIT, str(c["interested"])), ("none found", c["none"], B, str(c["none"]))]
    Z.bars("charts/short-tests.svg", f"{c['none']} of {len(Q)} firms stand on their own word alone", "Firms by the best outside test of speed, right answers or walls", items, "Source: the six profile pages, data/calc/short_profiles.csv, December 2026, our count.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.37)


def security():
    items = []
    for g in GROUPS:
        z = [r for r in Q if r["group"] == g]; k = sum(r["security_case_2026"] == "yes" for r in z); items.append((g, 100 * k / len(z), B if k else C.WAIT, f"{k} of {len(z)}"))
    Z.bars("charts/short-security.svg", f"{sum(r['security_case_2026'] == 'yes' for r in Q)} of {len(Q)} firms had a security case in 2026, that we found", "A hole, a leak or a break-in, told by the firm or by the finder. Share of each group", items, "Source: notices of the firms and public lists of holes, 2026, data/calc/short_profiles.csv, our count. None means that we found none.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.3)


def age():
    life = {r["company_id"]: int(r["founded"][:4]) for r in calc("company_life.csv") if r["founded"]}; H = 3.9; fig, ax = K.figure(f"{sum(life[r['company_id']] >= 2021 for r in Q)} of 35 were founded since 2021", "Founding years, one dot for each firm", h=H, left=.31, right=.96, top=.8, bottom=.17); desc = []
    for i, g in enumerate(reversed(GROUPS)):
        seen = {}
        for r in sorted((r for r in Q if r["group"] == g), key=lambda r: life[r["company_id"]]):
            y = max(life[r["company_id"]], 2005); k = seen.get(y, 0); seen[y] = k + 1; ax.scatter([y], [i + .19 * k - .1], s=62, color=N if y >= 2021 else C.WAIT, edgecolors="white", linewidths=1, zorder=3)
        desc.append(f"{g}: " + ", ".join(str(life[r["company_id"]]) for r in Q if r["group"] == g))
    ax.set_yticks(range(len(GROUPS)), list(reversed(GROUPS))); ax.set_ylim(-.5, len(GROUPS) - .2); ax.set_xticks([2005, 2010, 2015, 2020, 2025], ["before 2006", "2010", "2015", "2020", "2025"]); ax.set_xlim(2003.6, 2026); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/short-age.svg", "Source: company pages, filings and directories, data/calc/company_life.csv, grades A to E. Large firms by the founding of the whole firm.", "Founding years of the 35 firms by group", "; ".join(desc))


if __name__ == "__main__":
    engines(); tests(); security(); age()
