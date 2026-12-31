"""Matplotlib defaults and helpers so every chart looks like it belongs to one book. Output: deterministic SVG."""
from __future__ import annotations
import csv
import io
import re
import sys
import os
from html import escape
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
from matplotlib.backends.backend_svg import RendererSVG
from matplotlib.textpath import text_to_path

fm.fontManager.ttflist = [f for f in fm.fontManager.ttflist if f.name != "DejaVu Sans" or "mpl-data" in f.fname]   # only the copy shipped with matplotlib
sys.path.insert(0, str(Path(__file__).parent))
from palette import *  # noqa: F401,F403
import palette as C

ROOT = Path(__file__).resolve().parents[2]
plt.rcParams.update({
    "figure.facecolor": C.SURFACE, "axes.facecolor": C.SURFACE, "savefig.facecolor": C.SURFACE,
    "font.family": "DejaVu Sans", "font.size": 11, "text.color": C.INK, "axes.labelcolor": C.INK2,
    "axes.edgecolor": C.GRID, "axes.linewidth": 1, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": C.GRID, "grid.linewidth": .8, "axes.axisbelow": True,
    "xtick.color": C.INK2, "ytick.color": C.INK2, "xtick.major.size": 0, "ytick.major.size": 0, "xtick.major.pad": 8, "ytick.major.pad": 7,
    "lines.linewidth": 2, "lines.solid_capstyle": "round", "legend.frameon": False,
    "svg.hashsalt": "ai-inference-optimization", "svg.fonttype": "path",
})


def MONTH(d):
    p = d.split("-")
    return d if len(p) == 1 else "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()[int(p[1]) - 1] + " " + p[0]


def rows(name):
    with (ROOT / "data" / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def bench(bid, field="throughput"):
    """One number from data/benchmarks.csv, so that charts never carry typed-in results."""
    z = [r for r in rows("benchmarks.csv") if r["benchmark_id"] == bid]
    if len(z) != 1 or not z[0][field]:
        raise SystemExit(f"benchmarks.csv: no {field} for {bid}")
    return float(z[0][field])


def figure(title, sub="", w=9.6, h=5.0, top=.80, bottom=.17, left=.09, right=.96, **kw):
    fig, ax = plt.subplots(figsize=(w, h), **kw)
    fig.subplots_adjust(top=top, bottom=bottom, left=left, right=right)
    fig.text(.03, 1 - .32 / h, title, fontsize=14.5, fontweight="bold", va="center")
    if sub:
        fig.text(.03, 1 - .62 / h, sub, fontsize=10.5, color=C.INK2, va="center")
    return fig, ax


def save(fig, rel, source, title, desc):
    """Save as SVG with a source line, a <title> and a <desc> for screen readers. Fails if text is clipped or overlaps."""
    title, desc = (escape(x.replace("\\$", "$"), quote=False) for x in (title, desc))         # the backslash is for matplotlib only; a bare & breaks the file
    fig.set_dpi(72)                          # one pixel is one point, as in the saved file
    W, H = fig.get_size_inches() * 72
    src = fig.text(.03, .02, "", fontsize=8, color=C.INK3, va="bottom", linespacing=1.35)
    lines, line = [], ""
    for w in source.split():                 # wrap the source line to the figure width
        if text_to_path.get_text_width_height_descent(f"{line} {w}".strip(), src.get_fontproperties(), False)[0] > .945 * W:
            lines.append(line)
            line = w
        else:
            line = f"{line} {w}".strip()
    src.set_text("\n".join(lines + [line]))
    rd = RendererSVG(W, H, io.StringIO())    # measure the shapes that are saved. Screen text is a few percent wider on some machines
    fig.draw(rd)
    top = src.get_window_extent(rd).y1       # a long source line must not touch the axis label or the tick labels: lift the plot by the missing points
    low = [ax.xaxis.label.get_window_extent(rd).y0 for ax in fig.axes if ax.get_xlabel()]
    low += [t.get_window_extent(rd).y0 + 2 for ax in fig.axes for t in ax.get_xticklabels() if ax.axison and t.get_visible() and t.get_text().strip()]
    if low and min(low) < top + 3:
        fig.subplots_adjust(bottom=fig.subplotpars.bottom + (top + 3 - min(low)) / H)
        fig.draw(rd)
    fig_level = {id(t) for t in fig.texts}
    boxes, hidden, ticks = [], set(), set()
    for ax in fig.axes:                      # ticks beyond the axis limits exist as objects but are not drawn. Panel titles are cut at the border like tick labels
        ticks |= {id(x) for x in (ax.title, ax._left_title, ax._right_title)}
        for axis, lim in ((ax.xaxis, ax.get_xlim()), (ax.yaxis, ax.get_ylim())):
            lo, hi = sorted(lim)
            hidden |= {id(x) for k in axis.get_major_ticks() if not lo - 1e-9 <= k.get_loc() <= hi + 1e-9 for x in (k.label1, k.label2)}
            ticks |= {id(x) for k in axis.get_major_ticks() for x in (k.label1, k.label2)}
    for t in fig.findobj(matplotlib.text.Text):
        if id(t) in hidden or not t.get_visible() or not t.get_text().strip():
            continue
        b = matplotlib.text.Text.get_window_extent(t, rd)      # for annotations: the words, not the pointer line
        if b.x0 < -1 or b.y0 < -1 or b.x1 > W + 1 or b.y1 > H + 1:
            if t.get_clip_on() and id(t) not in fig_level | ticks:
                continue
            raise SystemExit(f"{rel}: text outside the figure: {t.get_text()!r}")
        boxes.append((b, t.get_text()))
    for i, (a, s) in enumerate(boxes):
        for b, u in boxes[i + 1:]:
            ox, oy = min(a.x1, b.x1) - max(a.x0, b.x0), min(a.y1, b.y1) - max(a.y0, b.y0)
            if ox > 1 and oy > 1:
                raise SystemExit(f"{rel}: labels overlap: {s!r} and {u!r}")
    p = Path(os.environ.get("VIZ_OUT", ROOT / "docs" / "assets")) / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(p, format="svg", metadata={"Date": None, "Creator": None})
    plt.close(fig)
    s = p.read_text()
    s = re.sub(r"(<svg [^>]*>)", lambda m: m.group(1).replace("<svg ", '<svg role="img" ', 1)
               + f"\n<title>{title}</title>\n<desc>{desc}</desc>", s, count=1)
    p.write_text(re.sub(r"[ \t]+\n", "\n", s))
    print("wrote", p)
