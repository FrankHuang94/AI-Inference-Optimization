"""Case 3.19.6: AMD's software gap, which starts anew with every model."""
import statistics as st

import palette as C
import chartkit as K
import engine_kit as EK
from svgkit import SVG

R = {k: EK.calc(f"amd_{k}.csv") for k in ("catchup", "tests", "days90", "median", "first_last", "rack")}


def restart():
    P = [("DeepSeek-V4-Pro", "sglang", "DeepSeek V4, April", C.INK2, (30, .27)), ("DeepSeek-V4.1-Flash", "vllm", "DeepSeek V4.1 Flash, September", C.COMPUTE, (62, .66)), ("Muse Spark Open", "sglang", "Muse Spark, October", C.NETWORK, (21, 1.35)), ("Ergo", "vllm", "Ergo, December", C.MONEY, (22, 2.1))]
    fig, ax = K.figure("The gap opens again with every model, and closes faster", "Work of an MI355X divided by that of a B200, same engine, by days after the model's release", h=4.4, left=.09, bottom=.17, top=.79, right=.96); say = []
    for m, e, n, c, (tx, ty) in P:
        q = sorted((int(r["days_after_release"]), float(r["ratio"])) for r in R["catchup"] if r["model"] == m and r["engine"] == e); ax.plot([a for a, _ in q], [b for _, b in q], color=c, lw=2.2, marker="o", ms=5); say.append(f"{n}: " + ", ".join(f"day {a} {b:.2f}" for a, b in q))
    for m, e, n, c, (tx, ty) in P:
        ax.text(tx, ty, n, color=c, fontsize=11, fontweight="bold")
    ax.axhline(1, color=C.INK2, lw=1.4); ax.text(101, 1.03, "equal to a B200", ha="right", fontsize=10.5, color=C.INK2); ax.set_xlim(0, 102); ax.set_ylim(0, 2.3); ax.set_yticks([0, .5, 1, 1.5, 2], ["0", "0.5×", "1×", "1.5×", "2×"]); ax.set_xlabel("days after release", fontsize=11)
    K.save(fig, "charts/amdgap-restart.svg", "Source: InferenceX, 2026, middle of the speeds that both chips reach, our reading, grade B; data/calc/amd_catchup.csv. V4 at fixed lengths, the others with coding agents.", "The gap by days after release", "; ".join(say))


def ninety():
    q = [r for r in R["days90"] if r["day_90pct"].isdigit()]; O = {"DeepSeek-V4-Pro": 0, "DeepSeek-V4.1-Flash": 1, "MiniMax-M3.1-Flash": 2, "Muse Spark Open": 3, "Ergo": 4}; no = [r for r in R["days90"] if not r["day_90pct"].isdigit()]; q = sorted((r for r in q if r["model"] in O), key=lambda r: (O[r["model"]], r["engine"] != "sglang"))
    N = {"DeepSeek-V4-Pro": "DeepSeek V4, April", "DeepSeek-V4.1-Flash": "DeepSeek V4.1, September", "MiniMax-M3.1-Flash": "MiniMax M3.1, October", "Muse Spark Open": "Muse Spark, October", "Ergo": "Ergo, December"}; E = {"sglang": "SGLang", "vllm": "vLLM"}
    fig, ax = K.figure("From 52 days to 15", "Days until an MI355X did nine tenths of the work of a B200", h=3.4, left=.33, bottom=.08, top=.78, right=.93)
    for i, r in enumerate(q[::-1]):
        d = int(r["day_90pct"]); ax.barh(i, d, height=.6, color=C.COMPUTE); ax.text(d + .7, i, str(d), va="center", fontweight="bold", fontsize=12.5)
    ax.set_yticks(range(len(q)), [f"{N[r['model']]}, {E[r['engine']]}" for r in q[::-1]]); ax.set_xticks([]); ax.set_xlim(0, 60); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/amdgap-ninety.svg", f"Source: InferenceX, 2026, our reading; data/calc/amd_days90.csv. Not shown: {len(no)} cases that never reached it, and Qwen3.8 (day 69, first AMD test on day 66).", "Days to nine tenths", "; ".join(f"{N[r['model']]}, {E[r['engine']]}: {r['day_90pct']}" for r in q))


def december():
    a = {n: sorted(float(r["last_mid"]) for r in R["first_last"] if r["amd"] == "mi355x" and r["nvidia"] == n and r["last_month"] == "2026-12") for n in ("b200", "b300")}; a["gb300"] = sorted(float(r["ratio_per_chip"]) for r in R["rack"] if r["amd"] == "mi355x" and r["nvidia"] == "gb300" and r["place"] == "50%")
    T = [("b200", "one server\nagainst a B200"), ("b300", "one server\nagainst a B300"), ("gb300", "best setup of each\nagainst a GB300 rack")]; fig, ax = K.figure("Level with last year's server, and half of this year's rack", "Work of an MI355X divided by that of NVIDIA's chip, one dot for each model and setup, December 2026", h=3.7, left=.22, bottom=.15, top=.76, right=.95); say = []
    for i, (k, n) in enumerate(T[::-1]):
        v = a[k]; m = st.median(v); ax.scatter(v, [i + (.09 if j % 2 else -.09) for j in range(len(v))], s=70, color=C.COMPUTE, alpha=.5, edgecolors="none"); ax.plot([m, m], [i - .27, i + .27], color=C.INK, lw=3); ax.text(m - .02, i + .3, f"{m:.2f}×", ha="right", fontweight="bold", fontsize=12); say.append(f"{n.replace(chr(10), ' ')}: {v[0]:.2f} to {v[-1]:.2f}, middle {m:.2f}, {len(v)} pairs")
    ax.axvline(1, color=C.INK2, lw=1.4); ax.set_yticks(range(3), [n for _, n in T[::-1]]); ax.set_xlim(0, 2.3); ax.set_ylim(-.5, 2.7); ax.set_xticks([0, .5, 1, 1.5, 2], ["0", "0.5×", "1× equal", "1.5×", "2×"]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/amdgap-december.svg", "Source: InferenceX, last results up to 24 December 2026, our reading, grade B; data/calc/amd_first_last.csv and amd_rack.csv. A bar marks the middle.", "December 2026", "; ".join(say))


def tests():
    q = [r for r in R["tests"] if r["engine"] == "vllm" and r["date"] >= "2025-10"]; fig, ax = K.figure("In a year the MI355X went from no test to 158", "Automatic test steps in vLLM that run on AMD's MI355X", h=3.1, left=.05, bottom=.14, top=.74, right=.97)
    for i, r in enumerate(q):
        v = int(r["mi355_steps"]); ax.bar(i, v, width=.55, color=C.COMPUTE); ax.text(i, v + 4, str(v), ha="center", fontweight="bold", fontsize=13)
    ax.set_xticks(range(len(q)), [K.MONTH(r["date"][:7]) for r in q]); ax.set_yticks([]); ax.set_ylim(0, 185); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/amdgap-tests.svg", "Source: vLLM test settings at each date, our count; data/calc/amd_tests.csv. Older AMD chips had tests before.", "Tests on the MI355X", "; ".join(f"{r['date'][:7]}: {r['mi355_steps']}" for r in q))


def shim():
    s = SVG(960, 372, "Eight heads for a tool that takes sixteen", "The fast kernel accepts 16 or 128 attention heads. Kimi K2.5 on eight chips leaves eight per chip, so vLLM fell back to a slow kernel. The repair doubles each head, runs the fast kernel and throws the copies away: 7.7 times the output."); s.heading("The part did not fit the tool", "Kimi K2.5 on an MI355X: eight attention heads for a kernel that takes sixteen, 2026")
    s.text(28, 90, "Before", 15, bold=True); s.text(28, 222, "After", 15, bold=True)
    for j in range(8):
        s.rect(110 + j * 26, 74, 22, 40, C.COMPUTE, r=3); s.rect(110 + j * 26, 206, 22, 40, C.COMPUTE, r=3)
    s.text(212, 134, "8 heads", 12.5, C.INK2, anchor="middle"); s.text(212, 266, "8 heads", 12.5, C.INK2, anchor="middle")
    s.line(330, 94, 420, 94, C.BAD, 2.4, arrow=True); s.rect(430, 74, 224, 40, C.TINT[C.BAD], C.BAD, 1.6); s.text(542, 99, "slow general kernel", 13.5, bold=True, anchor="middle"); s.text(674, 99, "348 tokens a second for each chip", 13)
    s.text(430, 134, "The fast one checks \"16 or 128\" and refuses", 12.5, C.INK2)
    s.line(330, 226, 420, 226, C.GOOD, 2.4, arrow=True)
    for j in range(16):
        s.rect(430 + j * 14, 206, 11, 40, C.COMPUTE if j % 2 == 0 else C.WAIT, r=2)
    s.text(542, 266, "each head twice makes 16", 12.5, C.INK2, anchor="middle"); s.line(542, 274, 542, 290, C.GOOD, 2.4, arrow=True); s.rect(430, 294, 224, 40, C.TINT[C.GOOD], C.GOOD, 1.6); s.text(542, 319, "fast kernel, 16 heads", 13.5, bold=True, anchor="middle"); s.text(674, 312, "2,687 tokens a second for each chip.", 13); s.text(674, 330, "The gray copies are thrown away", 12.5, C.INK2)
    s.source("Source: vLLM, change 35850 of 6 March 2026; InferenceX, 22 April 2026, best output. Other changes came in the same test."); s.save("svg/amdgap-shim.svg")


def old():
    q = {k: [r for r in EK.calc("amd_old_tests.csv") if r["series"] == k and r["month"] >= "2025-10"] for k in ("DeepSeek R1, MI325X against H200", "gpt-oss, MI355X against B200")}; fig, ax = K.figure("On old models the gap stayed or grew", "Middle of the speeds that both chips reach, fixed lengths of 8,192 and 1,024 tokens", h=3.4, left=.09, bottom=.13, top=.76, right=.96); ms = sorted({r["month"] for v in q.values() for r in v}); X = lambda m: (int(m[:4]) - 2025) * 12 + int(m[5:]) - 10
    V = {(k, r["month"]): float(r["ratio"]) for k, v in q.items() for r in v}
    for (k, v), c in zip(q.items(), (C.INK2, C.COMPUTE)):
        x = [X(r["month"]) for r in v]; y = [float(r["ratio"]) for r in v]; ax.plot(x, y, color=c, lw=2.2, marker="o", ms=6)
        for a, b, r in zip(x, y, v):
            o = [V[j, r["month"]] for j in q if j != k and (j, r["month"]) in V]; dy = .05 if o and b > o[0] else -.12; ax.text(a, b + dy, f"{b:.2f}", ha="center", fontsize=11, fontweight="bold", color=c)
    ax.text(7.4, .20, "gpt-oss, MI355X against B200, vLLM", color=C.COMPUTE, fontsize=11, fontweight="bold"); ax.text(12.3, .92, "DeepSeek R1, MI325X against H200, SGLang", va="top", color=C.INK2, fontsize=11, fontweight="bold", ha="right")
    ax.axhline(1, color=C.INK2, lw=1.4); ax.set_ylim(0, 1.15); ax.set_xlim(-.6, 12.6); ax.set_yticks([0, .5, 1], ["0", "0.5×", "1× equal"]); ax.set_xticks([X(m) for m in ("2025-10", "2026-01", "2026-05", "2026-10")], ["Oct 2025", "Jan 2026", "May 2026", "Oct 2026"])
    K.save(fig, "charts/amdgap-old.svg", "Source: InferenceX, our reading, grade B; data/calc/amd_old_tests.csv. Until about January 2026 AMD's results came from images that were not public.", "Old models", "; ".join(f"{k}: " + ", ".join(f"{r['month']} {r['ratio']}" for r in v) for k, v in q.items()))


if __name__ == "__main__":
    restart(); ninety(); december(); tests(); shim(); old()
