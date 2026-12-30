"""Layouts shared by the framework deep dives: stacked process bands, borrowed ideas, panels, a stage for animations, releases and contributors."""
import csv

import palette as C
import chartkit as K
from svgkit import SVG, width, wrap

CALC = K.ROOT / "data/calc"


def calc(name):
    with (CALC / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def bands(rel, title, sub, desc, rows, source, left=170, gap=46, body=12):
    """rows: [(name, where it runs, color, [(head, body)], label of the arrow down, label of the arrow up)]. The name stands at the left of its band."""
    x0, W = 28 + left, 904 - left
    hs = []
    for _, _, _, boxes, *_ in rows:
        w = (W - 20 - 12 * (len(boxes) - 1)) / len(boxes)
        hs.append(max(len(wrap(h, 13.5, w - 20, True)) * 17 + 4 + len(wrap(b, body, w - 20)) * body * 1.32 for h, b in boxes) + 40)
    s = SVG(960, int(84 + sum(hs) + gap * (len(rows) - 1) + 44), title, desc); s.heading(title, sub); y = 80
    for k, ((name, where, c, boxes, *arrows), h) in enumerate(zip(rows, hs)):
        s.rect(28, y, 904, h, C.TINT[c], c, 1.6)
        n = len(wrap(name, 14.5, left - 24, True)); t = y + h / 2 - (n * 19 + (len(wrap(where, 12, left - 24)) if where else 0) * 16) / 2 + 14
        t = s.text(42, t, name, 14.5, bold=True, maxw=left - 24)
        if where:
            s.text(42, t - 1, where, 12, C.INK2, maxw=left - 24)
        w = (W - 20 - 12 * (len(boxes) - 1)) / len(boxes)
        for i, (head, text) in enumerate(boxes):
            s.box(x0 + 8 + i * (w + 12), y + 10, w, h - 20, head, text, c, size=13.5, body_size=body, fill="#ffffff")
        if k < len(rows) - 1:
            down, up = (list(arrows) + ["", ""])[:2]; a, b = y + h + 2, y + h + gap - 2; m = (a + b) / 2 + 5
            if down:
                s.line(x0 + 60, a, x0 + 60, b, C.NETWORK, 2.2, arrow=True); s.text(x0 + 72, m, down, 12.5, C.INK2)
            if up:
                s.line(880, b, 880, a, C.NETWORK, 2.2, arrow=True); s.text(868, m, up, 12.5, C.INK2, anchor="end")
        y += h + gap
    s.source(source); s.save(rel)


def borrowed(rel, title, sub, desc, came, name, own, gave, source):
    """came and gave: [(what, from or by whom)]. In the middle the project and its own idea."""
    n = max(len(came), len(gave)); H = 82 + n * 62 + 42; mid = 82 + (n * 62 - 12) / 2
    s = SVG(960, H, title, desc); s.heading(title, sub)
    for side, items, x, c in (("in", came, 28, C.INK2), ("out", gave, 672, C.GOOD)):
        top = 82 + (n - len(items)) * 31
        for i, (t, b) in enumerate(items):
            y = top + i * 62
            s.box(x, y, 260, 50, t, b, c, size=12.5, body_size=11.5, fill=C.PANEL if side == "in" else None)
            s.path(f"M290,{y + 25:.0f} C340,{y + 25:.0f} 340,{mid:.0f} 380,{mid:.0f}" if side == "in" else f"M578,{mid:.0f} C620,{mid:.0f} 620,{y + 25:.0f} 668,{y + 25:.0f}", C.WAIT, 1.8, arrow=True)
    lines = wrap(own, 13.5, 172, True); h = 66 + 18 * len(lines) + 26
    s.rect(384, mid - h / 2, 192, h, C.COMPUTE, r=12); t = mid - h / 2 + 36
    s.text(480, t, name, min(24, 24 * 172 / max(width(name, 24, True), 1)), "#ffffff", True, "middle"); s.text(480, t + 26, "its own idea:", 12.5, "#ffffff", anchor="middle")
    for i, ln in enumerate(lines):
        s.text(480, t + 46 + i * 18, ln, 13.5, "#ffffff", True, "middle")
    s.source(source); s.save(rel)


def panels(rel, title, sub, desc, items, source, draw_h=128):
    """items: [(head, setting, draw(s, x, y, w), when it fits)], three to four panels side by side."""
    n = len(items); w = (904 - 16 * (n - 1)) / n
    t1 = max(len(wrap(h, 14, w - 24, True)) for h, *_ in items); t2 = max(len(wrap(f, 12, w - 24)) if f else 0 for _, f, *_ in items); t3 = max(len(wrap(t, 12.5, w - 24)) for *_, t in items)
    y0 = 76 if sub else 66; top = y0 + 22 + t1 * 18.5 + t2 * 16; H = top + draw_h + 26 + t3 * 16.5 + 16
    s = SVG(960, int(H + 40), title, desc); s.heading(title, sub)
    for i, (head, setting, draw, fits) in enumerate(items):
        x = 28 + i * (w + 16); s.rect(x, y0, w, H - y0, C.PANEL)
        s.text(x + 12, y0 + 24, head, 14, bold=True, maxw=w - 24)
        if setting:
            s.text(x + 12, y0 + 24 + t1 * 18.5, setting, 12, C.INK2, maxw=w - 24)
        draw(s, x + 12, top, w - 24)
        s.text(x + 12, top + draw_h + 20, fits, 12.5, C.INK2, maxw=w - 24)
    s.source(source); s.save(rel)


class Stage:
    """An animation as a flip-book: named places with slots, chips that lie in them, and one sentence for each step.

    places: {key: (heading, x, y, columns, rows, slot width, slot height)}. frames: [({key: [chip or None]}, sentence)], a chip is (text, color).
    """

    def __init__(self, rel, title, sub, desc, places, frames, source, h, legend=(), secs=1.8, extra=None, word="Step"):
        up = 14 * (len(wrap(source, 11, 904)) - 1); h += up
        s = SVG(960, h, title, desc); s.heading(title, sub)
        for head, x, y, cols, rows, w, hh in places.values():
            s.text(x, y - 12, head, 13.5, bold=True)
            for i in range(cols * rows):
                s.rect(x + (i % cols) * (w + 6), y + (i // cols) * (hh + 6), w, hh, C.SURFACE, C.WAIT, 1.1, 6, "4 3")
        if legend:
            s.legend(legend, 28, h - 84 - up)
        if extra:
            extra(s)

        def draw(k):
            state, note = frames[k]
            s.rect(818, 20, 114, 28, C.INK, r=14); s.text(875, 39, f"{word} {k + 1} of {len(frames)}", 12.5, "#ffffff", True, "middle")
            for key, chips in state.items():
                _, x, y, cols, rows, w, hh = places[key]
                if len(chips) > cols * rows:
                    s.problems.append(f"frame {k + 1}: {len(chips)} chips in {key}")
                for i, chip in enumerate(chips):
                    if chip:
                        t, c = chip; xx, yy = x + (i % cols) * (w + 6), y + (i // cols) * (hh + 6)
                        s.rect(xx, yy, w, hh, c, r=6); size = 13
                        while width(t, size, True) > w - 6 and size > 8:
                            size -= .5
                        s.text(xx + w / 2, yy + hh / 2 + size * .36, t, size, C.INK if c in (C.DRAFT, C.WAIT) else "#ffffff", True, "middle")
            s.rect(28, h - 70 - up, 904, 34, C.PANEL, r=8); s.text(42, h - 48 - up, note, 13.5, C.INK, maxw=880)
        s.frames(draw, len(frames), secs); s.source(source); s.save(rel)


def releases(rel, title, sub, rows, source, big="feature", small="other", h=3.7):
    """rows: [(year, feature releases, other releases)]."""
    fig, ax = K.figure(title, sub, h=h, bottom=.16, left=.06, right=.97, top=.79); top = max(a + b for _, a, b in rows)
    for i, (y, a, b) in enumerate(rows):
        ax.bar(i, a, width=.36, color=C.INK2); ax.bar(i, b, bottom=a, width=.36, color=C.PANEL, edgecolor=C.INK3, lw=.8)
        ax.text(i, a + b + top * .025, str(a + b), ha="center", fontweight="bold")
        if a:
            ax.text(i + .21, max(a / 2, top * .02), f"{a} {big}", va="center", fontsize=10, color=C.INK2)
        if b >= top * .05:
            ax.text(i + .21, a + b / 2, f"{b} {small}", va="center", fontsize=10, color=C.INK2)
    ax.set_xticks(range(len(rows)), [str(q[0]) for q in rows]); ax.set_ylim(0, top * 1.14); ax.set_xlim(-.4, len(rows) - .3); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, rel, source, title, "; ".join(f"{y}: {a} {big}, {b} {small}" for y, a, b in rows))


def shares(rel, title, sub, rows, source, left=.2, h=None):
    """rows: [(organization, percent, note)]. The last bar, for unknown employers, is gray."""
    h = h or 1.7 + .42 * len(rows); fig, ax = K.figure(title, sub, h=h, left=left, bottom=.55 / h, right=.95, top=1 - .95 / h); m = max(q[1] for q in rows) * 1.35
    for i, (n, v, t) in enumerate(rows[::-1]):
        ax.barh(i, v, height=.56, color=C.WAIT if "not known" in n.lower() or "unknown" in n.lower() else C.INK2); ax.text(v + m * .012, i, f"{v:g}%" + (f"  ({t})" if t else ""), va="center", fontsize=10.5, fontweight="bold")
    ax.set_yticks(range(len(rows)), [q[0] for q in rows[::-1]]); ax.set_xlim(0, m); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, rel, source, title, "; ".join(f"{n}: {v:g}%" for n, v, _ in rows))
