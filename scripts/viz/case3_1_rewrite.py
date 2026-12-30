"""Case 3.19.1: vLLM replaces its engine and then its model runner while millions use it."""
from datetime import date

import palette as C
import chartkit as K
import engine_kit as EK
from svgkit import SVG

D = date.fromisoformat
ROUNDS = [("The engine", "2024-10-22", "2025-01-27", "2025-03-18", "2025-10-04"), ("The model runner", "2025-11-21", "2026-03-24", "2026-05-29", "2026-11-16"), ("The web server, in Rust", "2026-04-24", "2026-05-29", None, None)]


def rounds():
    s = SVG(960, 352, "The same plan three times", "Engine: first code 22 October 2024, announced as an option 27 January 2025, default 18 March 2025, old one deleted 4 October 2025, 347 days. Model runner: 21 November 2025, 24 March, 29 May and 16 November 2026, 360 days. Web server: proposed 24 April 2026, an option since 29 May, still open.")
    s.heading("The same plan three times, and each round takes about a year", "New code beside the old one, then an option, then the default, then the old code is deleted"); a, b = D("2024-10-01"), D("2027-01-01"); X = lambda d: 200 + 690 * (d - a).days / (b - a).days
    for y in ("2025-01-01", "2025-07-01", "2026-01-01", "2026-07-01", "2027-01-01"):
        s.line(X(D(y)), 78, X(D(y)), 268, C.GRID, 1.2); s.text(X(D(y)), 286, {"01": "Jan", "07": "Jul"}[y[5:7]] + " " + y[:4], 12, C.INK2, anchor="middle")
    for i, (n, f, o, d, e) in enumerate(ROUNDS):
        y = 92 + i * 60; s.text(28, y + 24, n, 13.5, bold=True, maxw=165); end = D(e) if e else D("2026-12-30"); pts = [D(f), D(o)] + ([D(d)] if d else []) + [end]
        for p, q, c in zip(pts, pts[1:], (C.WAIT, C.TINT[C.COMPUTE], C.COMPUTE) if d else (C.WAIT, C.TINT[C.COMPUTE])):
            s.rect(X(p), y, X(q) - X(p), 34, c, r=0)
        if e:
            s.text(X(end) + 8, y + 23, f"{(end - D(f)).days} days", 14, bold=True)
        else:
            s.text((X(pts[1]) + X(end)) / 2, y + 22, "still open", 12.5, C.INK, anchor="middle")
    s.legend([(C.WAIT, "code beside the old one"), (C.TINT[C.COMPUTE], "an option"), (C.COMPUTE, "the default; the old one still there")], 200, 310); s.source("Source: vLLM git history and package index, October 2024 to 30 December 2026.")
    s.save("svg/rew-rounds.svg")


def fallback():
    q = EK.calc("vllm_fallbacks.csv"); fig, ax = K.figure("The old part went before the list was empty", "Conditions under which vLLM returned to the old part by itself, by days since the new one was the default", h=4.4, left=.08, bottom=.16, top=.8, right=.8); say = []
    for n, c, start, gone, last in (("second engine (V1)", C.INK2, "2025-03-18", "2025-10-04", "v0.10.2"), ("second model runner", C.COMPUTE, "2026-05-29", "2026-11-16", "v0.33.0")):
        r = [x for x in q if x["round"] == n and D(x["date"]) < D(gone)]; assert r[-1]["version"] == last; x = [max(0, (D(t["date"]) - D(start)).days) for t in r]; y = [int(t["reasons_to_fall_back"]) for t in r]; e = (D(gone) - D(start)).days
        ax.step(x + [e], y + [y[-1]], where="post", color=c, lw=2.6); ax.plot(e, y[-1], "X", color=C.BAD, ms=11); ax.text(e + 5, y[-1], f"{n}:\ndeleted on day {e},\n{y[-1]} reasons left", va="center", fontweight="bold", fontsize=10.5, color=C.INK); say.append(f"{n}: {y[0]} at first, {y[-1]} when the old part was deleted on day {e}")
    ax.set_xlim(0, 215); ax.set_ylim(0, 28); ax.set_xticks([0, 50, 100, 150, 200]); ax.set_xlabel("Days since the new part became a default")
    K.save(fig, "charts/rew-fallback.svg", "Source: vLLM source code at each version, 2025 and 2026, our count; data/calc/vllm_fallbacks.csv. The new runner became the default for one kind of model first, and for all 103 days later.", "Reasons to fall back", "; ".join(say))


def lines():
    q = [r for r in EK.calc("vllm_size.csv") if r["tag"] <= "v0.12.0" and r["tag"] in ("v0.6.3", "v0.7.0", "v0.8.0", "v0.9.2", "v0.10.0", "v0.11.0", "v0.12.0")]; order = ["v0.6.3", "v0.7.0", "v0.8.0", "v0.9.2", "v0.10.0", "v0.11.0", "v0.12.0"]; q = sorted([r for r in EK.calc("vllm_size.csv") if r["tag"] in order], key=lambda r: order.index(r["tag"]))
    fig, ax = K.figure("In summer 2025 the team carried two engines of the same size", "Lines of code of the old and the new engine inside one package", h=4.2, left=.09, bottom=.15, top=.8, right=.82); x = range(len(q))
    for k, n, c in (("old_engine_v0", "old engine", C.INK3), ("new_engine_v1", "new engine", C.COMPUTE)):
        y = [int(r[k]) for r in q]; ax.plot(x, y, "o-", color=c, lw=2.6, ms=7); ax.text(len(q) - 1 + .15, y[-1], n, va="center", fontweight="bold")
    ax.set_xticks(x, [r["tag"][1:] for r in q]); ax.set_ylim(0, 68000); ax.set_yticks([0, 20000, 40000, 60000], ["0", "20,000", "40,000", "60,000"]); ax.set_xlim(-.3, len(q) - .6); ax.set_xlabel("vLLM version, October 2024 to December 2025")
    K.save(fig, "charts/rew-lines.svg", "Source: vLLM source code at seven versions, our count; data/calc/vllm_size.csv.", "Lines of two engines", "; ".join(f"{r['tag']}: old {int(r['old_engine_v0']):,}, new {int(r['new_engine_v1']):,}" for r in q))


def back():
    q = [r for r in EK.calc("v1_feature_return.csv") if r["days_after_0.8.0"]]; q = sorted(q, key=lambda r: int(r["days_after_0.8.0"])); q = [r for r in q if "per-request" not in r["feature"]]
    name = {"LoRA": "Add-ons to a model, layers in a chain", "kv-transfer": "Reading split from writing", "bitsandbytes": "Two small number formats, two ways to guess", "embedding": "Models that return numbers, urgent requests", "all backends": "Fixed formats with other tools", "Mamba": "Older chips, Mamba models, speech", "8-bit": "8-bit notes on all chips", "draft-model": "Guessing with a small model"}
    fig, ax = K.figure("The last lost feature came back after 317 days", "Days from the day the new engine was the default until each feature worked on it", h=4.6, left=.43, bottom=.08, top=.82, right=.95)
    for i, r in enumerate(q[::-1]):
        v = int(r["days_after_0.8.0"]); n = next(t for k, t in name.items() if r["feature"].startswith(k)); ax.barh(i, v, height=.6, color=C.BAD if v > 200 else C.INK3); ax.text(v + 4, i, str(v), va="center", fontweight="bold", fontsize=11); ax.text(v / 2, i, "188 of them in no new version" if v == 317 else "", ha="center", va="center", color="white", fontsize=10.5); r["n"] = n
    ax.set_yticks(range(len(q)), [r["n"] for r in q[::-1]], fontsize=10.5); ax.set_xlim(0, 370); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/rew-back.svg", "Source: vLLM source code and release notes, 2025 and 2026, our count; data/calc/v1_feature_return.csv. At least five features never came back.", "When features returned", "; ".join(f"{r['n']}: {r['days_after_0.8.0']} days" for r in q))


def claims():
    g = lambda i: float(next(r for r in K.rows("benchmarks.csv") if r["benchmark_id"] == i)["gain_x"]); a, b = K.bench("f30-bm-vllmver-070"), K.bench("f30-bm-vllmver-080"); headline = 1.7     # "up to 1.7x", title of the post of 27 January 2025
    R = [("Headline of the first new engine", headline, C.INK3, "\"up to\""), ("The same post, at equal waiting time", g("c319-1-bm-v1-8b"), C.COMPUTE, "8 billion weights; 1.23 to 1.66 for others"), ("Outside test of two releases", round(b / a, 2), C.GOOD, "7 billion weights, one A100"), ("Rust web server against 4 old processes", g("c319-1-bm-rust-pre"), C.INK3, ""), ("The same against 32 old processes", round(837.0 / 785.98, 2), C.COMPUTE, ""), ("New runner on an encrypted machine", g("c319-1-bm-user-mrv2cc"), C.BAD, "slower")]
    fig, ax = K.figure("Every headline shrinks when the test or the rival changes", "Times as fast as the part it replaced", h=4.3, left=.36, bottom=.07, top=.82, right=.95)
    for i, (n, v, c, t) in enumerate(R[::-1]):
        ax.barh(i, v, height=.58, color=c); ax.text(v + .07, i, f"{v:g}×" + (f"  {t}" if t else ""), va="center", fontweight="bold", fontsize=10.5)
    ax.axvline(1, color=C.INK2, lw=1.4); ax.set_yticks(range(len(R)), [n for n, *_ in R[::-1]], fontsize=10.5); ax.set_xlim(0, 6.6); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/rew-claims.svg", "Source: vLLM posts and issues, 2025 and 2026 (grade D), and Ahuja and Garg, February 2026 (grade C); rows c319-1-bm-… in data/benchmarks.csv.", "Claims and their other side", "; ".join(f"{n}: {v} times" for n, v, *_ in R))


if __name__ == "__main__":
    rounds(); fallback(); lines(); back(); claims()
