"""Layouts shared by the breakthrough stories and the engineering cases: two panels, a table of near misses, and a row of steps."""
import palette as C
from svgkit import SVG, wrap


def two_panels(rel, title, sub, desc, left, right, source, h=390):
    """left and right: (heading, draw(s, x, y), verdict, color). Each panel is 432 wide and starts at y = 104. The verdict carries the sign."""
    s = SVG(960, h, title, desc); s.heading(title, sub)
    for x, (head, draw, verdict, c) in ((28, left), (500, right)):
        s.text(x, 92, head, 14.5, bold=True); draw(s, x, 104)
        n = len(wrap(verdict, 13.5, 404, True)); y = h - 40 - 18 * n - 14
        s.rect(x, y, 432, 18 * n + 14, C.TINT[c], c, 1.4)
        s.text(x + 216, y + 20, {C.BAD: "✕ ", C.GOOD: "✓ "}.get(c, "") + verdict, 13.5, bold=True, anchor="middle", maxw=404)
    s.line(480, 80, 480, h - 44, C.GRID, 1.5)
    s.source(source); s.save(rel)


def near_misses(rel, title, sub, desc, rows, source, heads=("When", "Who", "What they had", "What was missing, or made it work"), cols=(92, 214, 300, 298), last=True, strong=True):
    """rows of four texts. With last=True the final row is the one that made it, in green; the others are neutral. strong=False: no column is stressed."""
    size = 12.5; xs = [28]
    for w in cols[:-1]:
        xs.append(xs[-1] + w)
    hs = [max(len(wrap(t, size, w - 18, i == 1)) for i, (t, w) in enumerate(zip(r, cols))) * 16.5 + 18 for r in rows]
    s = SVG(960, int(118 + sum(hs) + 6 * len(rows) + 34), title, desc); s.heading(title, sub)
    for x, t in zip(xs, heads):
        s.text(x + 10, 98, t, 12.5, C.INK2, True)
    y = 108
    for k, (r, h) in enumerate(zip(rows, hs)):
        win = last and k == len(rows) - 1
        s.rect(28, y, sum(cols), h, C.TINT[C.GOOD] if win else C.PANEL, C.GOOD if win else C.GRID, 1.4)
        for i, (x, w, t) in enumerate(zip(xs, cols, r)):
            s.text(x + 10, y + 21, ("✓ " if win and i == 3 else "") + t, size, C.INK if i < 2 or win or not strong else C.INK2, i == 1 and strong, maxw=w - 18)
        y += h + 6
    s.source(source); s.save(rel)


def steps(rel, title, sub, desc, items, source, h=250, note="", arrows=True):
    """items: (head, body, color), up to six boxes, read from left to right. Without arrows they are a list, not a sequence."""
    n = len(items); gap = 22; w = (904 - gap * (n - 1)) / n
    s = SVG(960, h + (22 if note else 0), title, desc); s.heading(title, sub)
    for k, (head, body, c) in enumerate(items):
        x = 28 + k * (w + gap)
        s.box(x, 84, w, h - 124, head, body, c, size=13.5, body_size=12)
        if k and arrows:
            s.line(x - gap + 2, 84 + (h - 124) / 2, x - 2, 84 + (h - 124) / 2, arrow=True)
    if note:
        s.text(28, h - 18, note, 12.5, C.INK2, maxw=904)
    s.source(source); s.save(rel)
