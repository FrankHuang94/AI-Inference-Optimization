"""Small pictures for the short profiles, the comparisons and the business cases. One idea for each picture; numbers come from data/calc/profile_facts.csv."""
import palette as C
import chartkit as K
from company_kit import calc, esc
from svgkit import SVG, width, wrap


def facts(company, key):
    """All rows of one company and one key, in file order. Fails if there are none, so that no picture is drawn from nothing."""
    q = [r for r in calc("profile_facts.csv") if r["company_id"] == company and r["key"] == key]
    if not q:
        raise SystemExit(f"profile_facts.csv: no rows for {company}, {key}")
    return q


def num(company, key, label=None):
    q = [r for r in facts(company, key) if label is None or r["label"] == label]
    if len(q) != 1:
        raise SystemExit(f"profile_facts.csv: {len(q)} rows for {company}, {key}, {label}")
    return float(q[0]["value"])


def bars(rel, title, sub, items, source, desc, fmt="{:g}", left=.3, h=None, log=False, note="", mark=None, xmax=None, bottom=None):
    """Horizontal bars. items: (label, value, color[, text]). None as value leaves a gap with the text only. mark: (value, label) draws a dashed line."""
    n = len(items); H = h or 1.55 + .46 * n; fig, ax = K.figure(esc(title), esc(sub), h=H, left=left, bottom=bottom or .5 / H, right=.95, top=1 - .95 / H)
    vals = [v for _, v, *_ in items if v is not None]; top = xmax or max(vals)
    for i, (lab, v, c, *t) in enumerate(reversed(items)):
        text = t[0] if t else fmt.format(v)
        if v is not None:
            ax.barh(i, v, height=.56, color=c)
        ax.text((v * 1.04 if log else v + top * .012) if v is not None else (min(vals) if log else 0), i, esc(text), va="center", fontweight="bold" if v is not None else "normal", fontsize=10.5, color=C.INK if v is not None else C.INK2)
    ax.set_yticks(range(n), [esc(q[0]) for q in reversed(items)]); ax.set_ylim(-.6, n - .4)
    if log:
        ax.set_xscale("log"); ax.set_xlim(min(vals) * .6, top * 4)
    else:
        ax.set_xlim(0, top * 1.22)
    ax.set_xticks([]); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.grid(False); ax.spines["bottom"].set_visible(False)
    if mark:
        ax.axvline(mark[0], color=C.INK2, lw=1.4, ls=(0, (6, 4))); ax.text(mark[0], n - .45, " " + esc(mark[1]), fontsize=9.5, color=C.INK2, va="bottom")
    if note:
        fig.text(.03, 1 - .86 / H, esc(note), fontsize=9.5, color=C.INK2)
    K.save(fig, rel, source, title.replace("$", ""), desc)


def columns(rel, title, sub, items, source, desc, fmt="{:g}", h=3.6, ylabel="", step=False, left=.06):
    """Vertical bars or steps over time. items: (label, value, color[, text])."""
    fig, ax = K.figure(esc(title), esc(sub), h=h, left=left, bottom=.2, right=.97, top=1 - .95 / h); vals = [v for _, v, *_ in items if v is not None]; top = max(vals)
    for i, (lab, v, c, *t) in enumerate(items):
        if v is None:
            ax.text(i, top * .03, esc(t[0]), ha="center", va="bottom", fontsize=9.5, color=C.INK2); continue
        ax.bar(i, v, width=.58, color=c); ax.text(i, v + top * .025, esc(t[0] if t else fmt.format(v)), ha="center", va="bottom", fontweight="bold", fontsize=10.5)
    ax.set_xticks(range(len(items)), [esc(q[0]) for q in items], fontsize=9.8); ax.set_yticks([]); ax.set_ylim(0, top * 1.2); ax.set_xlim(-.6, len(items) - .4); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, rel, source, title.replace("$", ""), desc)


def dots(rel, title, sub, lines, source, desc, left=.27, h=None, log=False, ticks=None, fmt="{:g}", legend=None, xlabel="", xlim=None):
    """One line for each item with several marked values. lines: (label, [(value, color, marker, text)]). A text that begins with "_" stands below its mark."""
    n = len(lines); H = h or 1.9 + .5 * n; fig, ax = K.figure(esc(title), esc(sub), h=H, left=left, bottom=.62 / H, right=.95, top=1 - (1.22 if legend else .95) / H)
    for i, (lab, pts) in enumerate(reversed(lines)):
        v = [p[0] for p in pts]; ax.plot([min(v), max(v)], [i, i], color=C.GRID, lw=5, zorder=1, solid_capstyle="round")
        same = {}
        for x, c, m, t in pts:
            k = same.get(x, 0); same[x] = k + 1                                  # equal values stand side by side, not on top of each other
            ax.scatter([x], [i - .24 * k], color=c, marker=m, s=95, zorder=3, edgecolors="white", linewidths=1.2)
            if t:
                low = t.startswith("_"); ax.annotate(esc(t.lstrip("_")), (x, i), xytext=(0, -17 if low else 9), textcoords="offset points", ha="center", fontsize=9.8, fontweight="bold")
    ax.set_yticks(range(n), [esc(q[0]) for q in reversed(lines)]); ax.set_ylim(-.6, n - .3); ax.grid(axis="y", visible=False)
    if log:
        ax.set_xscale("log"); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator())
    if ticks:
        ax.xaxis.set_major_locator(K.matplotlib.ticker.FixedLocator(ticks))
    ax.xaxis.set_major_formatter(lambda v, _: esc(fmt(v) if callable(fmt) else fmt.format(v)))
    if xlabel:
        ax.set_xlabel(esc(xlabel), fontsize=10)
    if xlim:
        ax.set_xlim(*xlim)
    if legend:
        fig.legend(handles=[K.plt.Line2D([], [], marker=m, color=c, ls="", ms=8, label=t) for c, m, t in legend], loc="upper left", bbox_to_anchor=(.02, 1 - .76 / H), ncols=6, fontsize=9.8, handletextpad=.2, columnspacing=1.2)
    K.save(fig, rel, source, title.replace("$", ""), desc)


def share(rel, title, sub, lines, source, desc, left=.22, h=None, small=.06):
    """Stacked bars that each add up to 100%. lines: (label, [(name, value, color)]). Names stand in a legend, in the order of the first line."""
    n = len(lines); H = h or 1.95 + .55 * n; fig, ax = K.figure(esc(title), esc(sub), h=H, left=left, bottom=.5 / H, right=.96, top=1 - 1.25 / H); seen = {}
    for i, (lab, parts) in enumerate(reversed(lines)):
        tot = sum(v for _, v, _ in parts); x = 0
        for name, v, c in parts:
            seen.setdefault(name, c); ax.barh(i, 100 * v / tot, left=x, height=.6, color=c, edgecolor=C.SURFACE, lw=2)
            if v / tot > small:
                dark = c in (C.WAIT, C.DRAFT, C.MEMORY) or c in C.TINT.values(); ax.text(x + 50 * v / tot, i, f"{v:g}", ha="center", va="center", color=C.INK if dark else "white", fontweight="bold")
            x += 100 * v / tot
    ax.set_yticks(range(n), [esc(q[0]) for q in reversed(lines)]); ax.set_xticks([]); ax.set_xlim(0, 100.5); ax.set_ylim(-.55, n - .45); ax.grid(False); [z.set_visible(False) for z in ax.spines.values()]
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=esc(t)) for t, c in seen.items()], loc="upper left", bbox_to_anchor=(.02, 1 - .78 / H), ncols=6, fontsize=9.8, handlelength=1.1, columnspacing=1.2)
    K.save(fig, rel, source, title.replace("$", ""), desc)


def flow(rel, title, sub, desc, items, source, note="", gap=26, size=13.5, body=12, minh=74):
    """Boxes from left to right with arrows. items: (head, body, color[, label on the arrow to the next box])."""
    gap = 58 if any(len(q) > 3 and q[3] for q in items) else gap; n = len(items); w = (904 - gap * (n - 1)) / n
    h = max(minh, max(len(wrap(q[0], size, w - 20, True)) * size * 1.25 + 4 + len(wrap(q[1], body, w - 20)) * body * 1.32 for q in items) + 22)
    k = len(wrap(note, 12.5, 904)) if note else 0; top = 80 if sub else 62; s = SVG(960, int(top + h + 16 + 17 * k + 34), title, desc); s.heading(title, sub)
    for i, (a, b, c, *t) in enumerate(items):
        x = 28 + i * (w + gap); s.box(x, top, w, h, a, b, c, size=size, body_size=body)
        if i < n - 1:
            s.line(x + w + 3, top + h / 2, x + w + gap - 3, top + h / 2, C.INK2, 1.8, arrow=True)
            if t and t[0]:
                s.text(x + w + gap / 2, top + h / 2 - 8, t[0], 11, C.INK2, anchor="middle")
    if note:
        s.text(28, top + h + 24, note, 12.5, C.INK2, maxw=904)
    s.source(source); s.save(rel)


def layers(rel, title, sub, desc, rows, source, first=170, cols=0):
    """Rows from top to bottom, each with a name and one to five boxes. rows: (name, [(head, body, color)]). cols: all boxes as wide as in a row of that many."""
    hs = []; width = lambda parts: (904 - first - 9 * (max(len(parts), cols) - 1)) / max(len(parts), cols)
    for _, parts in rows:
        w = width(parts); hs.append(max(len(wrap(a, 13, w - 20, True)) * 16.3 + (4 + len(wrap(b, 12, w - 20)) * 15.9 if b else 0) for a, b, _ in parts) + 18)
    s = SVG(960, int(80 + sum(hs) + 8 * len(rows) + 30), title, desc); s.heading(title, sub); y = 80
    for (name, parts), h in zip(rows, hs):
        k = wrap(name, 13, first - 14, True); s.text(28, y + h / 2 + 5 - (len(k) - 1) * 8.5, name, 13, bold=True, maxw=first - 14); w = width(parts)
        for i, (a, b, c) in enumerate(parts):
            s.box(28 + first + i * (w + 9), y, w, h, a, b, c, size=13, body_size=12)
        y += h + 8
    s.source(source); s.save(rel)


def strip(rel, title, sub, desc, items, source, note=""):
    """A row of dated events. items: (date text, label, color). For three to six events; more belong in timeline.column_timeline."""
    n = len(items); w = 904 / n; h = max(len(wrap(b, 12.5, w - 18)) for _, b, _ in items) * 16.5; k = len(wrap(note, 12.5, 904)) if note else 0
    s = SVG(960, int(80 + 44 + h + 16 + 17 * k + 26), title, desc); s.heading(title, sub); y = 88; s.line(28, y, 28 + w * (n - 1) + 14, y, C.GRID, 3)
    for i, (d, b, c) in enumerate(items):
        x = 28 + i * w; s.circle(x + 7, y, 7, c, C.SURFACE, 2); s.text(x, y + 26, d, 13, bold=True, maxw=w - 14); s.text(x, y + 45, b, 12.5, C.INK2, maxw=w - 18)
    if note:
        s.text(28, y + 45 + h + 12, note, 12.5, C.INK2, maxw=904)
    s.source(source); s.save(rel)


def network(rel, title, sub, desc, cols, edges, source, heads=(), boxh=30, gap=8, colw=None, size=12.5, sweeps=24, fixed=()):
    """Columns of boxes with curved links between neighbors. cols: list of columns, each a list of (id, label, color). edges: (from id, to id, color).
    Boxes are ordered inside each column so that links cross as little as possible (barycenter rule); columns listed in fixed keep their order."""
    m = len(cols); colw = colw or [230] * m; space = (904 - sum(colw)) / (m - 1); xs = [28 + sum(colw[:i]) + space * i for i in range(m)]
    lab = {i: (t, c) for col in cols for i, t, c in col}; order = [[i for i, *_ in col] for col in cols]; nb = {}
    for a, b, _ in edges:
        if a not in lab or b not in lab:
            raise SystemExit(f"{rel}: unknown end of a link: {a} or {b}")
        nb.setdefault(a, []).append(b); nb.setdefault(b, []).append(a)

    def crossings():
        t = 0
        for i in range(m - 1):
            p = {v: k for k, v in enumerate(order[i])}; q = {v: k for k, v in enumerate(order[i + 1])}; e = [(p[a], q[b]) for a, b, _ in edges if a in p and b in q]
            t += sum((a - c) * (b - d) < 0 for j, (a, b) in enumerate(e) for c, d in e[j + 1:])
        return t
    best = (crossings(), [list(o) for o in order])
    for s_ in range(sweeps):
        for i in (range(1, m) if s_ % 2 == 0 else range(m - 2, -1, -1)):
            if i in fixed:
                continue
            j = i - 1 if s_ % 2 == 0 else i + 1; pos = {v: k / max(1, len(order[j]) - 1) for k, v in enumerate(order[j])}; now = {v: k / max(1, len(order[i]) - 1) for k, v in enumerate(order[i])}
            mean = lambda v: (lambda z: sum(z) / len(z) if z else now[v])([pos[u] for u in nb.get(v, []) if u in pos])
            order[i].sort(key=lambda v: (mean(v), now[v]))
        c = crossings()
        if c < best[0]:
            best = (c, [list(o) for o in order])
    order = best[1]; hs = {i: max(boxh, len(wrap(lab[i][0], size, colw[k] - 16)) * size * 1.3 + 12) for k, col in enumerate(order) for i in col}
    tall = [sum(hs[i] for i in col) + gap * (len(col) - 1) for col in order]; top = 104 if heads else 84; H = max(tall); s = SVG(960, int(top + H + 44), title, desc); s.heading(title, sub); at = {}
    for x, h in zip(xs, heads):
        s.text(x, 92, h, 12.5, C.INK2, True)
    for k, col in enumerate(order):
        extra = (H - tall[k]) / max(1, len(col) - 1) if len(col) > 1 else 0; extra = min(extra, 26); y = top + (H - tall[k] - extra * (len(col) - 1)) / 2
        for i in col:
            at[i] = (xs[k], y, colw[k], hs[i]); y += hs[i] + gap + extra
    for a, b, c in edges:
        x, y, w, h = at[a]; u, v, _, g = at[b]; x1, y1, x2, y2 = x + w, y + h / 2, u, v + g / 2; mid = (x1 + x2) / 2
        s.path(f"M{x1:.1f},{y1:.1f} C{mid:.1f},{y1:.1f} {mid:.1f},{y2:.1f} {x2:.1f},{y2:.1f}", c, 1.7, extra='opacity="0.75"')
    for i, (x, y, w, h) in at.items():
        t, c = lab[i]; s.rect(x, y, w, h, C.TINT.get(c, C.PANEL), c, 1.4, 7); k = wrap(t, size, w - 16); s.text(x + 8, y + h / 2 + size * .36 - (len(k) - 1) * size * .65, t, size, maxw=w - 16)
    s.source(source); s.save(rel); return best[0]


def grid(rel, title, sub, desc, heads, rows, source, first=230, note="", legend=(), rowh=44):
    """A table of short cells in which the color carries the message. rows: (label, small text under it, [(text, small text, color or None)])."""
    m = len(heads); w = (904 - first - 8 * m) / m; k = len(wrap(note, 12.5, 904)) if note else 0; top = 116 if legend else 92
    s = SVG(960, int(top + 14 + len(rows) * (rowh + 7) + 17 * k + 38), title, desc); s.heading(title, sub)
    if legend:
        s.legend(legend, 28, 84)
    for i, h in enumerate(heads):
        s.text(28 + first + 8 + i * (w + 8) + w / 2, top, h, 13, C.INK2, True, "middle")
    y = top + 12
    for lab, small, cells in rows:
        s.text(28, y + rowh / 2 + (-2 if small else 5), lab, 13.5, bold=True, maxw=first - 6)
        if small:
            s.text(28, y + rowh / 2 + 14, small, 11.5, C.INK2, maxw=first - 6)
        for i, (t, u, c) in enumerate(cells):
            x = 28 + first + 8 + i * (w + 8); s.rect(x, y, w, rowh, C.TINT[c] if c else C.PANEL, c or C.GRID, 1.3, 7)
            n = wrap(t, 13, w - 14, bool(c)); z = y + rowh / 2 + 4.5 - (len(n) - 1) * 8.4 - (7.5 if u else 0)
            z = s.text(x + w / 2, z, t, 13, C.INK, bool(c), "middle", maxw=w - 14)
            if u:
                s.text(x + w / 2, z - 2, u, 11.5, C.INK2, anchor="middle", maxw=w - 14)
        y += rowh + 7
    if note:
        s.text(28, y + 14, note, 12.5, C.INK2, maxw=904)
    s.source(source); s.save(rel)
