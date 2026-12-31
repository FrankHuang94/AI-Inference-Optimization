"""Pictures for comparison 4.5.3, vLLM with Inferact and SGLang with RadixArk. Data: data/calc/maintainers_by_employer.csv, company_commits.csv, zero_days.csv, sglang_vllm_pairs.csv."""
import statistics as st
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def seats():
    q = calc("maintainers_by_employer.csv"); own = {"vLLM": "Inferact", "SGLang": "RadixArk"}; rows = []
    for p, me in own.items():
        v = {r["employer"]: int(r["may_merge"]) for r in q if r["project"] == p}; tot = sum(v.values()); a = v[me]; r = v.get("Red Hat", 0) + v.get("IBM", 0); c = sum(v.get(k, 0) for k in ("NVIDIA", "AMD", "Intel")); m = v.get("Meta", 0)
        rows.append((f"{p} ({tot})", [("the company around the engine", a, M), ("Red Hat and IBM", r, X), ("chip makers", c, N), ("Meta", m, C.INK2), ("others and not known", tot - a - r - c - m, C.WAIT)]))
    Z.share("charts/engines-seats.svg", "In SGLang one company holds half of the seats, in vLLM a quarter", "People who may accept changes, by employer. vLLM: committers. SGLang: the 18 who drive merges", rows,
            "Source: lists of both projects, 30 December 2026, data/calc/maintainers_by_employer.csv. In SGLang others with write access may merge after the checks; how many is not public. Employers from code addresses, posts and profiles.",
            "; ".join(f"{a}: " + ", ".join(f"{n} {k}" for n, k, _ in z) for a, z in rows), left=.15, small=.05)


def days():
    q = calc("zero_days.csv"); ms = list(dict.fromkeys(r["model"] for r in q)); get = lambda m, e: next(int(r["days_to_stable"]) for r in q if r["model"] == m and r["engine"] == e); name = lambda m: m.replace(" (hybrid)", "").replace("DeepSeek-", "DeepSeek ").replace("MiniMax-", "MiniMax ")
    lines = [(name(m), [(get(m, "vLLM"), N, "o", str(get(m, "vLLM"))), (get(m, "SGLang"), C.DRAFT, "D", str(get(m, "SGLang")))]) for m in ms]; v = [get(m, "vLLM") for m in ms]; s = [get(m, "SGLang") for m in ms]
    first = (sum(a < b for a, b in zip(v, s)), sum(a > b for a, b in zip(v, s)))
    Z.dots("charts/engines-days.svg", f"New models: each engine was first {first[0]} times out of {len(ms)}" if first[0] == first[1] else f"New models: vLLM first {first[0]} times, SGLang {first[1]}", "Days from the release of a model to a stable version of the engine that contains it", lines,
           f"Source: git histories and package index, our count, 30 December 2026; data/calc/zero_days.csv. Middle: vLLM {st.median(v):g} days, SGLang {st.median(s):g}. A special container was often ready on the first day.",
           "; ".join(f"{name(m)}: vLLM {a}, SGLang {b}" for m, a, b in zip(ms, v, s)), left=.2, legend=[(N, "o", "vLLM"), (C.DRAFT, "D", "SGLang")], ticks=[0, 10, 20, 30, 40], h=6.2)


def authors():
    q = calc("company_commits.csv"); fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.1)); H = 4.1; fig.subplots_adjust(top=.68, bottom=.13, left=.1, right=.97, wspace=.32); alt = []
    fig.text(.03, 1 - .32 / H, "By address AMD writes three times as much as the company around the engine", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / H, "Changes in 2026 that carry an address of the company, share of all changes in the project", fontsize=10.5, color=C.INK2, va="center")
    for ax, p, me in zip(axs, ("vLLM", "SGLang"), ("Inferact", "RadixArk")):
        t = sorted((r for r in q if r["project"] == p and r["company"] in ("AMD", "NVIDIA", "Intel", "Red Hat", me, "Meta")), key=lambda r: float(r["share_pct"]))
        for i, r in enumerate(t):
            v = float(r["share_pct"]); ax.barh(i, v, height=.6, color=M if r["company"] == me else C.WAIT); ax.text(v + .2, i, f"{v:g}%", va="center", fontweight="bold", fontsize=10.5)
        ax.set_yticks(range(len(t)), [r["company"] for r in t]); ax.set_xlim(0, 13.4); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False); ax.set_title(f"{p}: {int(t[0]['project_commits_2026']):,} changes", loc="left", fontsize=11, fontweight="bold")
        alt.append(f"{p}: " + ", ".join(f"{r['company']} {float(r['share_pct']):g}%" for r in reversed(t)))
    K.save(fig, "charts/engines-authors.svg", "Source: git histories, January to 30 December 2026, our count, data/calc/company_commits.csv. More than half of the changes carry a private address. With the private addresses of their staff Inferact stands behind 15% to 20% and RadixArk behind 23% to 34% of the changes since July.", "Who writes vLLM and SGLang", "; ".join(alt))


def pairs():
    q = calc("sglang_vllm_pairs.csv"); r = {k: [float(x["middle_ratio"]) for x in q if (x["layout"] == "one server") == (k == "One server")] for k in ("One server", "Reading and writing split")}; rows = []
    for k, v in r.items():
        rows.append((f"{k} ({len(v)})", [("vLLM ahead", sum(x < .95 for x in v), N), ("level, within 5%", sum(.95 <= x <= 1.05 for x in v), C.WAIT), ("SGLang ahead", sum(x > 1.05 for x in v), C.DRAFT)]))
    Z.share("charts/engines-pairs.svg", "On one server vLLM wins more often, with the split SGLang does", "31 pairs of public runs: same model, same chip, same number format. Work of each chip at a middle speed for each user", rows,
            "Source: InferenceX, recorded coding sessions, September to December 2026; data/calc/sglang_vllm_pairs.csv. Dates and settings differ inside a pair.", "; ".join(f"{a}: " + ", ".join(f"{n} {k}" for n, k, _ in z) for a, z in rows), left=.3)


if __name__ == "__main__":
    seats(); days(); authors(); pairs()
