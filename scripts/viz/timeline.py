"""Shared timeline picture: events in data/milestones.csv, picked by id, drawn on lanes with measured, non-overlapping labels."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG, wrap
from chartkit import rows

MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def when(d):
    p = d.split("-")
    return d if len(p) == 1 else f"{MONTHS[int(p[1]) - 1]} {p[0]}" if len(p) == 2 else f"{int(p[2])} {MONTHS[int(p[1]) - 1]} {p[0]}"


def column_timeline(rel, title, sub, desc, items, source, cols=3, w=960):
    """items: (id of a milestone, funding round, deal or revenue figure, short label, color). A revenue figure stands at the day on which it was said. Reading order is top to bottom, then next column, so labels never collide."""
    ms = {r["milestone_id"]: r for r in rows("milestones.csv")} | {r["funding_id"]: r for r in rows("funding.csv")} | {r["deal_id"]: r for r in rows("deals.csv")} | {r["revenue_id"]: dict(date=r["as_of"]) for r in rows("revenue.csv")}
    data = []
    for mid, label, color in items:
        if mid not in ms:
            raise SystemExit(f"{rel}: milestone {mid} is not in milestones.csv, funding.csv, deals.csv or revenue.csv")
        data.append((ms[mid]["date"], label, color))
    data.sort(key=lambda t: t[0])
    n = -(-len(data) // cols)
    cw = (w - 56) / cols
    hs = [[max(1, len(wrap(l, 12.5, cw - 40))) * 16.5 + 30 for _, l, _ in data[c * n:(c + 1) * n]] for c in range(cols)]
    H = 84 + max(sum(h) for h in hs) + 40
    s = SVG(w, int(H), title, desc)
    s.heading(title, sub)
    for c in range(cols):
        x, y = 28 + c * cw, 92
        block = data[c * n:(c + 1) * n]
        if block:
            s.line(x + 6, y, x + 6, y + sum(hs[c][:-1]) + 4, C.GRID, 2.5)
        for (d, label, color), h in zip(block, hs[c]):
            s.circle(x + 6, y - 1, 6, color, C.SURFACE, 2)
            s.text(x + 22, y + 4, when(d), 12.5, C.INK, True)
            s.text(x + 22, y + 21, label, 12.5, C.INK2, maxw=cw - 40)
            y += h
    s.source(source)
    s.save(rel)
