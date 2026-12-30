"""Charts that every technique card uses: graded evidence dots, paired bars, and the road from paper to standard feature."""
from datetime import date
import palette as C
import chartkit as K

_B = _M = None


def bench(i):
    global _B
    _B = _B or {r["benchmark_id"]: r for r in K.rows("benchmarks.csv")}
    return _B[i]


def day(i):
    """Date of a milestone; a month or year alone counts as its first day."""
    global _M
    _M = _M or {r["milestone_id"]: r["date"] for r in K.rows("milestones.csv")}
    p = [int(x) for x in _M[i].split("-")]
    return date(*(p + [1, 1])[:3])


def vllm_day(version):
    """Release date of a vLLM version, from data/calc/vllm_releases.csv."""
    import csv
    r = [q for q in csv.DictReader((K.ROOT / "data/calc/vllm_releases.csv").open()) if q["version"] == version][0]
    return date.fromisoformat(r["date"][:10])


def evidence(rel, title, sub, groups, source, left=.38, h=None, xmax=None, unit="×", base=1.0, alt="", log=False):
    """groups: [(group label, [(benchmark id, name)])]. Each dot is gain_x, with its evidence grade inside. Red means worse than the baseline."""
    items = [(g, i, n) for g, xs in groups for i, n in xs]
    v = [float(bench(i)["gain_x"]) for _, i, _ in items]
    h = h or 1.8 + .42 * len(items)
    fig, ax = K.figure(title, sub, h=h, left=left, bottom=.75 / h, right=.95, top=1 - .95 / h)
    m = xmax or max(v) * (1.6 if log else 1.18)
    n = len(items)
    past = lambda x: x * (m * 1.4 / min(v)) ** .032 if log else x + m * .028
    for k, ((g, i, name), x) in enumerate(zip(items, v)):
        y = n - 1 - k
        ax.plot([base, x], [y, y], color=C.GRID, lw=3, zorder=1, solid_capstyle="butt")
        ax.scatter([x], [y], s=230, color=C.COMPUTE if x >= base else C.BAD, zorder=3, edgecolors="white", linewidths=1.5)
        ax.text(x, y, bench(i)["evidence"], ha="center", va="center", color="white", fontweight="bold", fontsize=9.5, zorder=4)
        lose = log and x < base        # a label to the right of a red dot would sit on the gray line and the axis
        ax.text(x * x / past(x) if lose else past(x) if log else past(max(x, base)), y, f"{round(x, 2):g}{unit}", va="center", ha="right" if lose else "left", fontsize=10.5, fontweight="bold")
    y = n
    for g, xs in groups[:-1]:
        y -= len(xs)
        ax.axhline(y - .5, color=C.GRID, lw=1)
    ax.axvline(base, color=C.INK2, lw=1.5)
    ax.set_yticks(range(n), [q[2] for q in items[::-1]]); ax.set_ylim(-.6, n - .4); ax.grid(axis="y", visible=False)
    if log:
        lo = min(v) / (1.4 if min(v) >= base else (m / min(v)) ** .17); ax.set_xscale("log"); ax.set_xlim(lo, m); t = [q for q in (.1, .2, .5, 1, 2, 5, 10, 20, 50, 100) if lo <= q <= m]; ax.set_xticks(t, [f"{q:g}{unit}" for q in t]); ax.minorticks_off()
    else:
        ax.set_xlim(min(0, min(v) - m * .03) if min(v) < m * .03 else 0, m); ax.xaxis.set_major_formatter(lambda q, _: f"{q:g}{unit}" if q else "0")
    K.save(fig, rel, source, title, alt or "; ".join(f"{nm}: {x:g}{unit}, grade {bench(i)['evidence']}" for (_, i, nm), x in zip(items, v)))


def adoption(rel, title, sub, events, source, xmax=None, gone=()):
    """events: [(milestone id, label)], the first is the paper. Prints months after it. gone: ids of events in which something was dropped; red."""
    d0 = day(events[0][0])
    m = [(day(i) - d0).days / 30.44 for i, _ in events]
    fig, ax = K.figure(title, sub, h=3.9, left=.05, right=.96, bottom=.2, top=.74)
    ax.axhline(0, color=C.WAIT, lw=3, zorder=1)
    for k, ((i, n), x) in enumerate(zip(events, m)):
        up = k % 2 == 0
        ax.scatter([x], [0], s=130, color=C.BAD if i in gone else C.GOOD if k else C.COMPUTE, zorder=3, edgecolors="white", linewidths=1.5); ax.plot([x, x], [0, .35 if up else -.35], color=C.WAIT, lw=1, zorder=0)
        ax.text(x, .42 if up else -.42, f"{n}\nmonth {x:.0f}", ha="left" if k == 0 else "right" if k == len(events) - 1 else "center", va="bottom" if up else "top", fontsize=10.5)
    w = xmax or max(m)
    ax.set_xlim(-w * .03, w * 1.03); ax.set_ylim(-1.5, 1.5); ax.axis("off")
    K.save(fig, rel, source, title, "; ".join(f"{n.replace(chr(10), ' ')}: month {x:.0f}" for (_, n), x in zip(events, m)))


def hbars(rel, title, sub, items, source, color=C.COMPUTE, fmt="{:g}", left=.34, xmax=None, h=None, note=None, right=.94):
    """items: [(label, value)] or [(label, value, color)]."""
    h = h or 1.75 + .46 * len(items)
    fig, ax = K.figure(title, sub, h=h, left=left, bottom=.5 / h, right=right, top=1 - .95 / h)
    m = xmax or max(q[1] for q in items) * 1.2
    for k, q in enumerate(items[::-1]):
        ax.barh(k, q[1], height=.58, color=q[2] if len(q) > 2 else color)
        ax.text(q[1] + m * .012, k, fmt.format(q[1]), va="center", fontweight="bold", fontsize=10.5)
    ax.set_yticks(range(len(items)), [q[0] for q in items[::-1]]); ax.set_xlim(0, m); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    if note:
        ax.text(m, -.35, note, ha="right", fontsize=10, color=C.INK2)
    K.save(fig, rel, source, title, "; ".join(f"{q[0].replace(chr(10), ' ')}: {fmt.format(q[1])}" for q in items))
