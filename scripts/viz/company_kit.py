"""Layouts shared by the company deep dives. Every company is drawn by the same rules, from the same files."""
import csv

import palette as C
import chartkit as K
from svgkit import SVG, wrap

CALC = K.ROOT / "data/calc"
SCALE = "0 none, 1 weak, 2 some, 3 clear but copyable, 4 strong, 5 hard to copy with proof."


def calc(name):
    with (CALC / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def usd(m):
    """Millions of dollars as short text."""
    m = float(m)
    return f"${m / 1000:g}B" if m >= 1000 else f"${m:g}M"


esc = lambda s: s.replace("\\$", "$").replace("$", "\\$")      # a bare dollar sign would start a formula


def doors(rel, title, sub, items, source, desc=None):
    """What customers buy. items: (name, what it is, how it is paid, example price). Two to four columns."""
    n = len(items); gap = 16; w = (904 - gap * (n - 1)) / n
    body = max(len(wrap(a, 13, w - 32)) for _, a, *_ in items) * 17.2
    ex = max(len(wrap(e, 11.5, w - 52)) for *_, e in items) * 15.2; pay = max(len(wrap(b, 13.5, w - 52, True)) for _, _, b, _ in items) * 17.8
    head = max(len(wrap(t, 15.5, w - 32, True)) for t, *_ in items) * 20.5 - 20.5       # a long name takes a second line
    H = 80 + 40 + head + body + 14 + pay + ex + 24 + 14 + 40
    s = SVG(960, int(H), title, desc or "; ".join(f"{t}: {a}. {b}. {e}" for t, a, b, e in items)); s.heading(title, sub)
    for i, (t, a, b, e) in enumerate(items):
        x = 28 + i * (w + gap)
        s.rect(x, 80, w, H - 80 - 40, C.TINT[C.COMPUTE], C.COMPUTE)
        s.text(x + 16, 106, t, 15.5, bold=True, maxw=w - 32); s.text(x + 16, 130 + head, a, 13, C.INK2, maxw=w - 32)
        y = 80 + 40 + head + body + 8
        s.rect(x + 14, y, w - 28, pay + ex + 18, "#ffffff", C.MONEY, 1.4, 6)
        z = s.text(x + 26, y + 20, b, 13.5, bold=True, maxw=w - 52); s.text(x + 26, z + 1, e, 11.5, C.INK2, maxw=w - 52)
    s.source(source); s.save(rel)


def stack(rel, title, sub, top, zones, source, desc):
    """Software stack by owner. zones: (name, note, color, [(head, body), ...]) from private to rented."""
    s0 = 80; heights = []
    for _, _, _, parts in zones:
        w = (742 - 9 * (len(parts) - 1)) / len(parts)
        heights.append(max(len(wrap(a, 13, w - 20, True)) * 16.3 + 4 + len(wrap(b, 12, w - 20)) * 15.9 for a, b in parts) + 12 + 24)
    H = s0 + 44 + sum(h + 12 for h in heights) + 16 + 40
    s = SVG(960, int(H), title, desc); s.heading(title, sub)
    s.box(28, s0, 904, 40, top, "", C.INK); y = s0 + 52
    for (name, note, c, parts), h in zip(zones, heights):
        s.rect(28, y, 904, h, C.TINT.get(c, C.PANEL), c)
        k = len(wrap(note, 12, 134)); t = y + h / 2 - (k * 16) / 2
        s.text(44, t + 4, name, 15.5, bold=True); s.text(44, t + 22, note, 12, C.INK2, maxw=134)
        w = (742 - 9 * (len(parts) - 1)) / len(parts)
        for i, (a, b) in enumerate(parts):
            s.box(182 + i * (w + 9), y + 12, w, h - 24, a, b, c, size=13, body_size=12, fill="#ffffff")
        y += h + 12
    s.source(source); s.save(rel)


def rounds(rel, company, title, sub, source, desc, skip=(), low=None, short=None, h=4.9, step=None):
    """Headline value by funding round, from data/funding.csv. A round without a published value shows only its amount. low: {funding_id: value of the cheaper part, in $B}."""
    f = sorted((r for r in K.rows("funding.csv") if r["company_id"] == company and r["funding_id"] not in skip and r["status"] != "reported"), key=lambda r: r["date"])
    fig, ax = K.figure(esc(title), esc(sub), h=h, bottom=.25); low = low or {}; short = short or {}
    top = max(float(r["valuation_usd_m"] or 0) for r in f) / 1000
    for i, r in enumerate(f):
        v = float(r["valuation_usd_m"] or 0) / 1000
        if v:
            ax.bar(i, v, width=.5, color=C.MONEY); ax.text(i, v + top * .025, esc(usd(r["valuation_usd_m"])), ha="center", fontweight="bold", fontsize=11)
        else:
            ax.text(i, top * .025, "value not\npublished", ha="center", va="bottom", fontsize=9, color=C.INK2)
        if r["funding_id"] in low:
            ax.plot([i - .25, i + .25], [low[r["funding_id"]]] * 2, color="white", lw=2)
    ax.set_xticks(range(len(f)), [f"{short.get(r['funding_id'], r['round'])}\n{K.MONTH(r['date'])}\n" + (esc(usd(r["amount_usd_m"])) if r["amount_usd_m"] else "amount not given") for r in f], fontsize=9.3)
    step = step or next(q for q in (.1, .2, .5, 1, 2, 5, 10, 20) if top / q <= 5)
    t = [k * step for k in range(int(top / step) + 1)]
    ax.set_ylim(0, top * 1.14); ax.set_xlim(-.6, len(f) - .4); ax.set_yticks(t, [f"\\${v:g}B" if v else "0" for v in t]); ax.grid(axis="x", visible=False)
    K.save(fig, rel, source, title.replace("$", ""), desc)


def ranks(rel, company, name, title, sub, note=""):
    """Place among all measured offers of a model, for speed and for cost, counted from one table on one day (data/calc/seller_ranks.csv). One seller can have several offers."""
    q = [r for r in calc("seller_ranks.csv") if r["company_id"] == company]
    quick = [r for r in q if r["tier"] != "Standard"]; std = [r for r in q if r["tier"] == "Standard"]
    order = lambda r: (-int(r["endpoints"]), r["model"]); quick.sort(key=order); std.sort(key=order)
    items = quick + ([None] if quick else []) + std; n = len(items)
    fig, ax = K.figure(esc(title), esc(sub), h=2.0 + .52 * n, left=.33, bottom=.12, right=.95, top=1 - 1.18 / (2.0 + .52 * n)); alts = []; far = max(int(r["endpoints"]) for r in q)
    lab = lambda r: r["model"].replace("DeepSeek V4.1 Flash 1214", "DeepSeek V4.1 Flash").replace(" (max)", "") + ("" if r["tier"] == "Standard" else ", " + r["tier"].split(",")[0])
    for i, r in enumerate(items):
        y = n - 1 - i
        if r is None:
            ax.axhline(y, color=C.INK2, lw=1, ls=(0, (6, 4))); ax.text(far + 2.4, y + .1, "fast tiers above", ha="right", va="bottom", fontsize=9.5, color=C.INK2); ax.text(far + 2.4, y - .1, "standard tiers below", ha="right", va="top", fontsize=9.5, color=C.INK2)
            continue
        k, c, tot = int(r["speed_rank"]), int(r["cost_rank"]), int(r["endpoints"]); up = .13 if abs(k - c) < 1 else 0
        ax.scatter(range(1, tot + 1), [y] * tot, s=20, color=C.GRID, zorder=2)
        ax.scatter([k], [y + up], s=120, color=C.COMPUTE, edgecolors="white", linewidths=1.4, zorder=4); ax.scatter([c], [y - up], s=95, marker="D", color=C.MONEY, edgecolors="white", linewidths=1.4, zorder=3)
        ax.text(k, y + .2 + up, f"{k}", ha="center", va="bottom", fontweight="bold", fontsize=10); ax.text(c, y - .2 - up, f"{c}", ha="center", va="top", fontsize=10)
        ax.text(tot + .7, y, f"of {tot}", va="center", fontsize=9.5, color=C.INK2); alts.append(f"{lab(r)}: speed {k}, cost {c}, of {tot}")
    ax.set_yticks([n - 1 - i for i, r in enumerate(items) if r], [lab(r) for r in items if r]); ax.set_xticks([1, 10, 20, far], ["1st", "10th", "20th", f"{far}th"]); ax.grid(False); ax.set_ylim(-.65, n - .35); ax.set_xlim(-.2, far + 2.6); ax.spines["left"].set_visible(False)
    H = 2.0 + .52 * n
    fig.legend(handles=[K.plt.Line2D([], [], marker="o", color=C.COMPUTE, ls="", ms=9, label="Speed rank (minutes per task)"), K.plt.Line2D([], [], marker="D", color=C.MONEY, ls="", ms=8, label="Cost rank (dollars per task)")], loc="upper left", bbox_to_anchor=(.02, 1 - .74 / H), ncols=2, fontsize=10)
    K.save(fig, rel, "Source: Artificial Analysis, provider table, 30 December 2026; ranks are our count. Shown: every open model with at least eight measured offers that the company sells; one seller can have several offers. Chips and number formats mostly not disclosed." + (" " + note if note else ""),
           f"{name}: speed and cost rank by model on an independent benchmark", "; ".join(alts))


def advantage(rel, company, name, title):
    a = sorted((r for r in calc("advantage_scores.csv") if r["company_id"] == company), key=lambda r: float(r["score"]))
    assert len(a) == 9, company
    fig, ax = K.figure(esc(title), "Advantage test, 0 to 5. " + SCALE, h=4.9, left=.33, bottom=.12, right=.95)
    for i, r in enumerate(a):
        v = float(r["score"]); ax.barh(i, v, height=.5, color=C.INK2 if v >= 3 else C.WAIT); ax.text(v + .07, i, f"{v:g}", va="center", fontweight="bold")
    ax.axvline(3, color=C.INK2, lw=1.5, ls=(0, (6, 4))); ax.text(3.06, -.72, "3 = clear, but copyable", fontsize=9.5, color=C.INK2, va="center")
    ax.set_yticks(range(len(a)), [r["factor"] for r in a]); ax.set_xlim(0, 5); ax.set_ylim(-1, len(a) - .4); ax.grid(axis="y", visible=False)
    K.save(fig, rel, "Source: this repo's judgment from public evidence, data/calc/advantage_scores.csv, 31 December 2026. The rule for each score is in docs/reference/evidence-rules.md.", f"Advantage scores for {name}", "; ".join(f"{r['factor']} {r['score']}" for r in reversed(a)))


def gpu_list(rel, company, title, sub, provs, gpus, source, desc, fair=""):
    """GPU-hour list prices, one line for each chip. provs: (provider as in gpu_prices.csv, marker). The company is drawn in orange."""
    p = K.rows("gpu_prices.csv")
    def get(prov, g):
        z = [float(r["usd_per_gpu_hour"]) for r in p if r["provider"] == prov and g in r["gpu"].split() and not any(k in r["gpu"].lower() + r["terms"].lower() for k in ("spot", "cluster", "reserved", "mig", "old price"))]
        return z[0] if z else None
    fig, ax = K.figure(esc(title), esc(sub), h=1.9 + .95 * len(gpus), left=.09, right=.96, bottom=.2, top=1 - 1.2 / (1.9 + .95 * len(gpus)))
    seen = set(); hi = 0
    for yi, g in enumerate(reversed(gpus)):
        vals = [(n, m, get(n, g)) for n, m in provs]; ok = [v for *_, v in vals if v]
        ax.plot([min(ok), max(ok)], [yi, yi], color=C.GRID, lw=5, zorder=1, solid_capstyle="round"); hi = max(hi, max(ok)); used = {}
        for n, m, v in vals:
            if v is None:
                continue
            k = used.get(round(v, 1), 0); used[round(v, 1)] = k + 1; me = n == company; seen.add(n)
            ax.scatter([v], [yi + (.17 * k if k else 0)], marker=m, s=130 if me else 62, color=C.MONEY if me else C.INK2, edgecolors="white", linewidths=1.2, zorder=4 if me else 3)
            if me:
                ax.text(v, yi - .34, f"\\${v:.2f}", ha="center", fontweight="bold", fontsize=11)
    ax.set_yticks(range(len(gpus)), list(reversed(gpus)), fontweight="bold"); ax.set_ylim(-.62, len(gpus) - .5); ax.set_xlim(0, hi * 1.06); ax.xaxis.set_major_formatter(lambda v, _: f"\\${v:.0f}"); ax.grid(axis="y", visible=False)
    fig.legend(handles=[K.plt.Line2D([], [], marker=m, color=C.MONEY if n == company else C.INK2, ls="", ms=8, label=n) for n, m in provs if n in seen], loc="upper left", bbox_to_anchor=(.02, 1 - .78 / (1.9 + .95 * len(gpus))), ncols=8, fontsize=9.5, handletextpad=.2, columnspacing=1.1)
    K.save(fig, rel, source, title, desc)


def seats(rel, project, me, title, sub, source, lead=False):
    """Who may merge code, by employer, from data/calc/maintainers_by_employer.csv."""
    q = [r for r in calc("maintainers_by_employer.csv") if r["project"] == project]; tot = sum(int(r["may_merge"]) for r in q)
    big = [r for r in q if int(r["may_merge"]) > 1 and r["employer"] not in ("not known", "university")]; rest = tot - sum(int(r["may_merge"]) for r in big)
    has = {r["employer"] for r in q}; other = "one person each" + (", universities" if "university" in has else "") + (", not known" if "not known" in has else "")
    t = [(r["employer"], int(r["may_merge"]), int(r["lead_seats"] or 0)) for r in big] + [(other, rest, 0)]; H = 1.75 + .43 * len(t)
    fig, ax = K.figure(esc(title), esc(sub), h=H, left=.36 if len(t) > 5 else .36, bottom=.13, top=1 - (1.15 if lead else .95) / H)
    for i, (n, v, l) in enumerate(reversed(t)):
        c = C.INK2 if n == me else C.WAIT; ax.barh(i + (.12 if lead else 0), v, height=.36 if lead else .55, color=c); ax.text(v + tot * .008, i + (.12 if lead else 0), f"{v}", va="center", fontweight="bold" if n == me else "normal")
        if lead and l:
            ax.barh(i - .24, l, height=.26, color=C.INK2 if n == me else C.WAIT, alpha=.55); ax.text(l + tot * .008, i - .24, f"{l} lead", va="center", fontsize=9)
    ax.set_yticks(range(len(t)), [q[0] for q in reversed(t)]); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False); ax.set_xlim(0, max(v for _, v, _ in t) * 1.12)
    K.save(fig, rel, source, title, "; ".join(f"{n} {v}" + (f", {l} lead seats" if l else "") for n, v, l in t))


def token_list(rel, company, title, sub, models, provs, source, desc, field="output_usd_per_mtok"):
    """List prices of the same open models at several sellers on one day, from data/prices.csv. models: (label, [names used in prices.csv])."""
    p = K.rows("prices.csv"); H = 1.95 + .6 * len(models)
    fig, ax = K.figure(esc(title), esc(sub), h=H, left=.23, right=.96, bottom=.17, top=1 - 1.2 / H); seen = set()
    for yi, (lab, names) in enumerate(reversed(models)):
        vals = []
        for n, m in provs:
            z = sorted((r for r in p if r["provider"] == n and r["model"] in names and r[field] and r["date"] >= "2026-12"), key=lambda r: r["date"])
            if z:
                vals.append((n, m, float(z[-1][field])))
        if not any(n == company for n, *_ in vals):
            raise SystemExit(f"{rel}: no price of {company} for {lab}")
        ax.plot([min(v for *_, v in vals), max(v for *_, v in vals)], [yi, yi], color=C.GRID, lw=5, zorder=1, solid_capstyle="round"); used = {}
        for n, m, v in vals:
            k = used.get(v, 0); used[v] = k + 1; me = n == company; seen.add(n)
            ax.scatter([v], [yi + .17 * k], marker=m, s=130 if me else 62, color=C.MONEY if me else C.INK2, edgecolors="white", linewidths=1.2, zorder=4 if me else 3)
            if me:
                ax.text(v, yi - .2, f"\\${v:g}", ha="center", va="top", fontweight="bold", fontsize=10.5)
    ax.set_xscale("log"); ax.xaxis.set_major_locator(K.matplotlib.ticker.FixedLocator([.1, .2, .5, 1, 2, 5, 10, 20])); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.xaxis.set_major_formatter(lambda v, _: f"\\${v:g}")
    ax.set_yticks(range(len(models)), [m[0] for m in reversed(models)]); ax.set_ylim(-.65, len(models) - .45); ax.grid(axis="y", visible=False)
    fig.legend(handles=[K.plt.Line2D([], [], marker=m, color=C.MONEY if n == company else C.INK2, ls="", ms=8, label=n) for n, m in provs if n in seen], loc="upper left", bbox_to_anchor=(.02, 1 - .78 / H), ncols=8, fontsize=9.5, handletextpad=.2, columnspacing=1.1)
    K.save(fig, rel, source, title.replace("$", ""), desc)
