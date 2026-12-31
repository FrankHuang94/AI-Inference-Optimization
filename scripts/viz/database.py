"""Pictures for page 4.2, The database. Everything is counted from data/*.csv at the moment of drawing."""
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
from market import GROUPS, counts

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def groups():
    t = counts(); g = sorted(GROUPS, key=lambda q: t[q[0]]["all"]); n = sum(t[k]["all"] for k, _ in g)
    fig, ax = K.figure(f"{n} companies in twelve categories", "Green: stands alone today. Gray: sold, closed, part of a larger firm, or sale agreed.", h=5.4, left=.24, bottom=.09)
    for i, (k, name) in enumerate(g):
        a, b = t[k]["alone"], t[k]["all"]; ax.barh(i, a, height=.64, color=G); ax.barh(i, b - a, left=a, height=.64, color=C.WAIT); ax.text(b + .5, i, str(b), va="center", fontweight="bold")
    ax.set_yticks(range(len(g)), [name.split(". ")[1] for _, name in g]); ax.set_xticks([]); ax.set_xlim(0, 47); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/database-groups.svg", "Source: data/companies.csv, 30 December 2026.", "Companies by category", "; ".join(f"{name.split('. ')[1]} {t[k]['all']}, of which {t[k]['alone']} stand alone" for k, name in reversed(g)))


def grades():
    files = [("companies.csv", "Companies"), ("funding.csv", "Funding rounds"), ("deals.csv", "Deals"), ("revenue.csv", "Revenue figures"), ("prices.csv", "Token prices")]; col = {"A": G, "B": C.MEMORY, "C": C.DRAFT, "D": M, "E": B}
    fig, ax = K.figure("Prices are well proven. Money is not", "Share of rows by grade of evidence: A filing or public record, B official page, C, D the company's word, E press or estimate", h=4.2, left=.21, bottom=.12, top=.70); alt = []
    for i, (f, name) in enumerate(reversed(files)):
        c = Counter(r["evidence"] for r in K.rows(f)); n = sum(c.values()); x = 0; alt.append(f"{name} ({n}): " + ", ".join(f"{g} {c[g]}" for g in "ABCDE"))
        for g in "ABCDE":
            w = 100 * c[g] / n
            if w:
                ax.barh(i, w, left=x, height=.6, color=col[g], edgecolor=C.SURFACE, lw=2)
                if w > 5:
                    ax.text(x + w / 2, i, f"{w:.0f}%", ha="center", va="center", color="white" if g not in "C" else C.INK, fontweight="bold", fontsize=10)
                x += w
    ax.set_yticks(range(len(files)), [f"{name} ({len(K.rows(f))})" for f, name in reversed(files)]); ax.set_xticks([]); ax.set_xlim(0, 100.4); ax.grid(False); [z.set_visible(False) for z in ax.spines.values()]
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=col[g], label=g) for g in "ABCDE"], loc="upper left", bbox_to_anchor=(.02, .82), ncols=5, fontsize=10)
    K.save(fig, "charts/database-grades.svg", "Source: the files named, 30 December 2026. The grades are explained in docs/reference/evidence-rules.md.", "Evidence grades by file", ". ".join(reversed(alt)))


def gaps():
    q = K.rows("companies.csv"); n = len(q); f = {r["company_id"] for r in K.rows("funding.csv")}; v = {r["company_id"] for r in K.rows("revenue.csv")}
    items = [("Country", sum(bool(r["country"]) for r in q)), ("How it earns", sum(bool(r["business_model"]) for r in q)), ("Year of founding", sum(bool(r["founded"]) for r in q)), ("A technique that it documents", sum(bool(r["techniques"]) for r in q)), ("At least one funding round", len(f)), ("Whose chips it uses", sum(r["compute_ownership"] not in ("", "not_disclosed") for r in q)), ("A named customer", sum(bool(r["customers"]) for r in q)), ("A revenue figure of any kind", len(v)), ("Number of staff", sum(bool(r["headcount"]) for r in q))]
    items.sort(key=lambda q: -q[1]); fig, ax = K.figure("What firms do not say", f"Of {n} companies, how many rows have ...", h=4.7, left=.29, bottom=.11)
    for i, (t, k) in enumerate(reversed(items)):
        ax.barh(i, n, height=.55, color=C.PANEL); ax.barh(i, k, height=.55, color=C.INK2); ax.text(n + 3, i, f"{k}", va="center", fontweight="bold")
    ax.set_yticks(range(len(items)), [t for t, _ in reversed(items)]); ax.set_xticks([]); ax.set_xlim(0, n * 1.09); ax.grid(False); [z.set_visible(False) for z in ax.spines.values()]
    K.save(fig, "charts/database-gaps.svg", "Source: data/companies.csv, funding.csv and revenue.csv, 30 December 2026. An empty cell means that we did not find it, not that it does not exist.", "Filled cells by column", "; ".join(f"{t} {k} of {n}" for t, k in items))


def places():
    c = Counter(r["country"] or "not found" for r in K.rows("companies.csv")); top = [k for k, _ in c.most_common() if k != "not found"][:8]; rest = sum(v for k, v in c.items() if k not in top and k != "not found"); items = [(k, c[k]) for k in top] + [("Others", rest), ("Not found", c["not found"])]
    fig, ax = K.figure("Two of three sit in the United States", "Companies by country of the head office", h=4.6, left=.18, bottom=.11)
    for i, (k, v) in enumerate(reversed(items)):
        ax.barh(i, v, height=.6, color=C.INK2 if k not in ("Others", "Not found") else C.WAIT); ax.text(v + 1.5, i, str(v), va="center", fontweight="bold")
    ax.set_yticks(range(len(items)), [k for k, _ in reversed(items)]); ax.set_xticks([]); ax.set_xlim(0, max(v for _, v in items) * 1.08); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/database-places.svg", "Source: data/companies.csv, 30 December 2026. We read mostly English pages, so firms from China, Japan and Korea are certainly under-counted.", "Companies by country", "; ".join(f"{k} {v}" for k, v in items))


if __name__ == "__main__":
    groups(); grades(); gaps(); places()
