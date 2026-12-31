"""Pictures for short profiles 4.4.6: Unsloth, Multiverse Computing, Wafer, WEKA, VAST Data. Data: data/calc/profile_facts.csv, unsloth_size_quality.csv, quality_after_shrinking.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def unsloth():
    q = calc("unsloth_size_quality.csv"); d = list(q[0]); size = next(c for c in d if "gb" in c.lower()); score = next(c for c in d if "mmlu" in c.lower() or "text" in c.lower()); name = d[0] if "file" in d[0] or "format" in d[0] else next(c for c in d if "file" in c or "format" in c); p = sorted((float(r[size]), float(r[score]), r[name]) for r in q)
    fig, ax = K.figure("One fifth of the size costs little. Below that the score falls off a cliff", "Right answers in percent by size of the file, model Qwen3.8-27B", h=4.0, left=.08, right=.96, top=.8, bottom=.2); ax.plot([a for a, *_ in p], [b for _, b, _ in p], color=N, lw=2.2, zorder=2); ax.scatter([a for a, *_ in p], [b for _, b, _ in p], s=70, color=N, edgecolors="white", linewidths=1.2, zorder=3)
    for a, b, n in (p[0], p[1], p[2], p[4], p[-1]):
        ax.annotate(f"{a:g} GB: {b:.1f}%", (a, b), xytext=(10, -14) if b > 80 else (9, -4), textcoords="offset points", fontsize=10, fontweight="bold", ha="right" if a > 50 else "left")
    ax.set_xscale("log"); ax.set_xticks([6, 8, 10, 15, 25, 50], ["6 GB", "8 GB", "10 GB", "15 GB", "25 GB", "50 GB"]); ax.xaxis.set_minor_locator(K.matplotlib.ticker.NullLocator()); ax.set_ylim(20, 92); ax.set_yticks([20, 40, 60, 80], ["20%", "40%", "60%", "80%"]); ax.set_xlim(5.6, 62)
    K.save(fig, "charts/small-unsloth.svg", "Source: arXiv 2609.26333, 22 September 2026, table 5, 12,032 exam questions (MMLU-Pro), one run each, grade B. File sizes of 31 December 2026; the files were replaced in November.", "Score by file size for nine files of one model", "; ".join(f"{a:g} GB: {b:g} percent" for a, b, _ in p))


def multiverse():
    get = lambda k: sorted(float(r["value"].split(";")[-1]) for r in Z.facts("multiverse_computing", k)); a, b = get("kept_company"), get("kept_outside"); H = 3.2; fig, ax = K.figure("What is left after halving a model depends on who picks the tests", "Quasar 1.2 against its original GLM-5.3. Each dot is one test. 100% = as good as the original", h=H, left=.24, right=.96, top=.74, bottom=.22)
    for i, (v, c, n) in enumerate(((b, B, "eight outside tests"), (a, M, "six on its page, three by an outsider"))):
        seen = {}
        for x in v:
            j = seen.get(round(x), 0); seen[round(x)] = j + 1; ax.scatter([x], [i + .16 * j], s=90, color=c, edgecolors="white", linewidths=1.2, zorder=3)
        m = sorted(v)[len(v) // 2] if len(v) % 2 else (sorted(v)[len(v) // 2 - 1] + sorted(v)[len(v) // 2]) / 2; ax.plot([m, m], [i - .28, i + .28], color=C.INK, lw=2, zorder=2); ax.text(m, i - .42, f"middle {m:.0f}%", ha="center", fontsize=9.6)
    ax.set_yticks([0, 1], ["eight more\noutside tests", "six tests on its page,\nthree run by an outsider"]); ax.set_ylim(-.6, 1.5); ax.set_xlim(45, 106); ax.set_xticks([50, 60, 70, 80, 90, 100], [f"{x}%" for x in (50, 60, 70, 80, 90, 100)]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/small-multiverse.svg", "Source: Multiverse Computing, model page (grade C); Artificial Analysis (grade B); both read on 31 December 2026. Our division.", "Share of the original's score that a halved model keeps", f"Shown by the company, three of the six run by an outsider: {', '.join(f'{x:.0f}' for x in a)} percent. Other outside tests: {', '.join(f'{x:.0f}' for x in b)} percent")


def wafer():
    q = Z.facts("wafer", "glm52_steps"); lab = {"AMD server, first settings": "AMD, first settings", "work split in another way": "AMD, work split in another way", "better kernels picked from AMD's library": "AMD, better kernels from AMD's library", "NVIDIA B200 server": "NVIDIA B200"}
    items = [(lab.get(r["label"], r["label"]), float(r["value"]), C.WAIT if "NVIDIA" in r["label"] else X, f"{float(r['value']):,.0f}") for r in q]
    Z.bars("charts/small-wafer.svg", "Eighty percent more from the same AMD chips, without a new kernel", "Tokens a second written by a server of eight chips, model GLM-5.2", items, "Source: Wafer, 3 July 2026, own test, grade C: AMD MI355X against NVIDIA B200, 20,000 tokens read, 60% of them from the cache, 1,000 written.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.38)


def weka():
    q = Z.facts("weka", "baseline"); lab = ["Server memory, real sessions of agents", "Chip memory only", "Server memory made small for the test", "Server memory, far too much work", "Reading the text again (vLLM)", "Reading the text again (TensorRT-LLM)"]
    items = [(n, float(r["value"]), c, f"{float(r['value']):g} times") for n, r, c in zip(lab, q, (N, N, N, N, C.WAIT, C.WAIT))]
    Z.dots("charts/small-weka.svg", "The same shelf is 1.5 or 76 times better. It depends on the comparison", "Published gain of WEKA's shelf for notes, by what it was compared with. The scale multiplies", [(a, [(v, c, "o", t)]) for a, v, c, t in items], "Source: WEKA, CoreWeave, Oracle, Nebius and Firmus, June 2025 to September 2026, grades C and D. The measures differ: waiting time, words or requests.", "; ".join(f"against {a}: {t}" for a, _, _, t in items), left=.38, log=True, ticks=[2, 5, 10, 20, 50], fmt="{:g} times")


def vast():
    q = {r["label"]: int(float(r["value"])) for r in Z.facts("vast_data", "few_customers")}; big, huge = q["customers with more than $100 million each"], q["of these with more than $1 billion each"]; total = q["customers in all"]; wide = 50; H = 4.1
    fig, ax = K.figure(Z.esc("Fourteen of more than 1,000 customers promised over $10 billion"), Z.esc("One dot for each customer of VAST Data. Orange: over $100 million each in three quarters. Large: over $1 billion"), h=H, left=.03, right=.97, top=.8, bottom=.12)
    for a, b, c, s in ((big, total, C.WAIT, 22), (huge, big, M, 60), (0, huge, M, 150)):
        ax.scatter([k % wide for k in range(a, b)], [-(k // wide) for k in range(a, b)], s=s, color=c, linewidths=0, zorder=3 if c == M else 2)
    ax.set_xlim(-1, wide); ax.set_ylim(-(total // wide) + .2, 1); ax.axis("off")
    K.save(fig, "charts/small-vast.svg", "Source: VAST Data, release of 5 November 2026, grade D. The sums include the hardware of partners. The share of the total is not given.", "Customers of VAST Data by the size of their promises", f"more than {total:,} customers; {big} with more than 100 million dollars each; {huge} of these with more than 1 billion each")


if __name__ == "__main__":
    unsloth(); multiverse(); wafer(); weka(); vast()
