"""One layout for the family tree of a technique card: a row for each branch, its steps from left to right, and what became of it."""
import palette as C
from svgkit import SVG, wrap

FATE = {"good": (C.GOOD, "✓"), "bad": (C.BAD, "✕"), "wait": (C.WAIT, ""), "new": (C.DRAFT, "")}


def tree(rel, title, sub, desc, rows, source, w=960, note=""):
    """rows: [(branch name, [(year, step)], fate, words)]. Up to four steps in a branch."""
    rh = 78
    s = SVG(w, 78 + rh * len(rows) + (22 if note else 0) + 30, title, desc)
    s.heading(title, sub)
    x0, bw, fw = 186, 125, 170
    for k, (name, steps, fate, words) in enumerate(rows):
        y = 78 + k * rh
        s.rect(28, y, 140, rh - 14, C.INK, r=8)
        s.text(98, y + (rh - 14) / 2 + (5 if len(wrap(name, 13, 126, True)) == 1 else -4), name, 13, "#ffffff", True, "middle", maxw=126)
        for i, (year, step) in enumerate(steps):
            x = x0 + i * (bw + 15)
            s.line(x - 15, y + 32, x - 2, y + 32, arrow=True)
            s.box(x, y, bw, rh - 14, step, year, C.COMPUTE, size=12.5, body_size=11.5)
        c, mark = FATE[fate]
        x = w - 28 - fw
        end = x0 + len(steps) * (bw + 15) - 15
        if x - end > 6:
            s.line(end + 2, y + 32, x - 2, y + 32, arrow=True)
        s.box(x, y, fw, rh - 14, "", (mark + " " if mark else "") + words, c, body_size=12.5)
    if note:
        s.text(28, 78 + rh * len(rows) + 10, note, 12.5, C.INK2)
    s.source(source)
    s.save(rel)
