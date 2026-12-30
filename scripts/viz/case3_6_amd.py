"""Case 3.19.6: AMD's software gap, which starts anew with every model."""
import statistics as st

import palette as C
import chartkit as K
import engine_kit as EK
from svgkit import SVG

R = {k: EK.calc(f"amd_{k}.csv") for k in ("catchup", "tests", "days90", "median", "first_last", "rack")}


NAMES = {"DeepSeek-V4-Pro": "DeepSeek V4", "GLM-5": "GLM-5", "Qwen3.5-397B": "Qwen3.5", "MiniMax-M3": "MiniMax M3", "MiniMax-M2.5": "MiniMax M2.5", "DeepSeek-V4.1-Flash": "DeepSeek V4.1", "MiniMax-M3.1-Flash": "MiniMax M3.1", "Muse Spark Open": "Muse Spark", "Qwen3.8-Flash-Next": "Qwen3.8", "Ergo": "Ergo", "GLM-5.2": "GLM-5.2"}
MONTHS = {"DeepSeek-V4-Pro": "April", "GLM-5": "February", "Qwen3.5-397B": "February", "MiniMax-M3": "June", "MiniMax-M2.5": "February", "DeepSeek-V4.1-Flash": "September", "MiniMax-M3.1-Flash": "October", "Muse Spark Open": "October", "Qwen3.8-Flash-Next": "August", "Ergo": "December", "GLM-5.2": "June"}
ENGINE = {"sglang": "SGLang", "vllm": "vLLM"}


def restart():
    plt = __import__("matplotlib.pyplot", fromlist=["x"]); fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.9), sharey=True, gridspec_kw=dict(wspace=.08)); fig.subplots_adjust(top=.76, bottom=.12, left=.08, right=.97); say = []
    fig.text(.03, 1 - .32 / 4.9, "The gap opens with every new model. In seven of fourteen cases it closed", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 4.9, "Work of an MI355X divided by that of a B200, same engine, by days after the model's release", fontsize=10.5, color=C.INK2, va="center")
    T = {("Ergo", "vllm"): (24, 2.09, "left"), ("MiniMax-M3.1-Flash", "vllm"): (24, 1.92, "left"), ("Muse Spark Open", "sglang"): (73, 1.72, "left"), ("DeepSeek-V4.1-Flash", "vllm"): (105, .80, "left"), ("DeepSeek-V4.1-Flash", "sglang"): (96, 1.03, "left"), ("DeepSeek-V4-Pro", "sglang"): (28, .28, "left"), ("Qwen3.8-Flash-Next", "sglang"): (105, 1.19, "left"),
         ("GLM-5", "sglang"): (99, .90, "left"), ("DeepSeek-V4-Pro", "vllm"): (142, .47, "left"), ("Qwen3.5-397B", "sglang"): (168, .93, "left"), ("MiniMax-M3", "vllm"): (2, .86, "left"), ("MiniMax-M2.5", "vllm"): (92, .27, "left"), ("MiniMax-M3.1-Flash", "sglang"): (76, .12, "left"), ("GLM-5.2", "sglang"): (157, .71, "left")}
    for r in R["days90"]:
        m, e = r["model"], r["engine"]; ok = r["day_90pct"].isdigit(); ax = axs[0 if ok else 1]; q = sorted((int(x["days_after_release"]), float(x["ratio"])) for x in R["catchup"] if x["model"] == m and x["engine"] == e)
        ax.plot([a for a, _ in q], [b for _, b in q], color=C.COMPUTE if ok else C.INK2, lw=2, marker="o", ms=4, alpha=.85); x, y, h = T[m, e]
        if (m, e) in (("MiniMax-M2.5", "vllm"), ("MiniMax-M3.1-Flash", "sglang")):
            k = (88, .635) if e == "vllm" else (59, .54); ax.plot([k[0], x + 8], [k[1], y + .06], color=C.INK3, lw=.9)
        both = sum(t["model"] == m for t in R["days90"]) > 1; ax.text(x, y, NAMES[m] + (f", {ENGINE[e]}" if both else ""), color=C.INK, fontsize=9.5, ha=h, va="center"); say.append(f"{NAMES[m]}, {ENGINE[e]}: " + ", ".join(f"day {a} {b:.2f}" for a, b in q))
    for ax, t, w, k in ((axs[0], "Reached nine tenths: 7", 170, (0, 30, 60, 90)), (axs[1], "Never did while they were tested: 7", 228, (0, 60, 120, 180))):
        ax.axhline(1, color=C.INK2, lw=1.4); ax.set_xlim(-3, w); ax.set_ylim(0, 2.3); ax.set_yticks([0, .5, 1, 1.5, 2], ["0", "0.5×", "1×", "1.5×", "2×"]); ax.set_xticks(k, ["release"] + [f"day {d}" for d in k[1:]]); ax.set_title(t, fontsize=11.5, loc="left", fontweight="bold")
    K.save(fig, "charts/amdgap-restart.svg", "Source: InferenceX, 2026, middle of the speeds that both chips reach, our reading, grade B; data/calc/amd_catchup.csv. Older models at fixed lengths, those since August with coding agents. Left out: Kimi K2.5, whose B200 results jump, and GLM-5.3-Flash, first tested in 4 bits on day 116.", "The gap by days after release", "; ".join(say))


def ninety():
    q = sorted(R["days90"], key=lambda r: (not r["day_90pct"].isdigit(), -int(r["day_90pct"]) if r["day_90pct"].isdigit() else 0)); n = sum(r["day_90pct"].isdigit() for r in q); assert (n, len(q)) == (7, 14)
    order = list(MONTHS); mon = ["February", "April", "June", "August", "September", "October", "December"]; q.sort(key=lambda r: (not r["day_90pct"].isdigit(), mon.index(MONTHS[r["model"]]), r["engine"] != "sglang"))
    fig, ax = K.figure("52 days in April, 15 in December, and seven cases that never got there", "Days until an MI355X did nine tenths of the work of a B200, by month of the model's release in 2026", h=5.5, left=.33, bottom=.09, top=.86, right=.95)
    for i, r in enumerate(q[::-1]):
        if r["day_90pct"].isdigit():
            d = int(r["day_90pct"]); ax.barh(i, d, height=.6, color=C.COMPUTE); ax.text(d + .8, i, str(d) + (", first test on day 66" if d == 69 else ""), va="center", fontweight="bold", fontsize=11.5)
        else:
            ax.text(.8, i, f"not reached. {float(r['last_ratio']):.2f} on day {r['last_day']}, the last test", va="center", fontsize=11, color=C.INK2)
    ax.set_yticks(range(len(q)), [f"{NAMES[r['model']]}, {MONTHS[r['model']]}, {ENGINE[r['engine']]}" for r in q[::-1]], fontsize=10.5); ax.set_xticks([]); ax.set_xlim(0, 100); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/amdgap-ninety.svg", "Source: InferenceX, 2026, our reading; data/calc/amd_days90.csv. First day above 0.9, against the B200's last run of that time.", "Days to nine tenths", "; ".join(f"{NAMES[r['model']]}, {ENGINE[r['engine']]}: {r['day_90pct']}" for r in q))


def december():
    a = {n: sorted(float(r["last_mid"]) for r in R["first_last"] if r["amd"] == "mi355x" and r["nvidia"] == n and r["last_month"] == "2026-12") for n in ("b200", "b300")}; a.update({n: sorted(float(r["ratio_per_chip"]) for r in R["rack"] if r["amd"] == "mi355x" and r["nvidia"] == n and r["place"] == "50%") for n in ("gb200", "gb300", "vr200")})
    T = [("b200", "a server with B200\n(chip of 2024)"), ("b300", "a server with B300\n(chip of 2025)"), ("gb200", "a rack with GB200\n(2024)"), ("gb300", "a rack with GB300\n(2025)"), ("vr200", "a rack with Rubin\n(2026, preview)")]; fig, ax = K.figure("The answer depends on NVIDIA's year", "Work of an MI355X divided by that of one of NVIDIA's chips in", h=5.0, left=.2, bottom=.12, top=.82, right=.95); say = []
    for i, (k, n) in enumerate(T[::-1]):
        v = a[k]; m = st.median(v); ax.scatter(v, [i + (.09 if j % 2 else -.09) for j in range(len(v))], s=62, color=C.COMPUTE, alpha=.5, edgecolors="none"); ax.plot([m, m], [i - .27, i + .27], color=C.INK, lw=3); ax.text(m + (.02 if m < .2 else -.02), i + .29, f"{m + 1e-9:.2f}×", ha="left" if m < .2 else "right", fontweight="bold", fontsize=12); say.append(f"{n.replace(chr(10), ' ')}: {v[0]:.2f} to {v[-1]:.2f}, middle {m + 1e-9:.2f}, {len(v)} pairs")
    ax.axvline(1, color=C.INK2, lw=1.4); ax.set_yticks(range(len(T)), [n for _, n in T[::-1]]); ax.set_xlim(0, 2.3); ax.set_ylim(-.5, len(T) - .3); ax.set_xticks([0, .5, 1, 1.5, 2], ["0", "0.5×", "1× equal", "1.5×", "2×"]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/amdgap-december.svg", "Source: InferenceX, coding agents, results up to 24 December 2026, our reading, grade B; data/calc/amd_first_last.csv and amd_rack.csv. One dot for each model and format; a bar marks the middle. Racks: best public setup of each side.", "December 2026", "; ".join(say))


def tests():
    q = [r for r in R["tests"] if r["engine"] == "vllm" and r["date"] >= "2025-10"]; fig, ax = K.figure("In a year the MI355X went from no test to 158", "Automatic test steps in vLLM that run on AMD's MI355X", h=3.1, left=.05, bottom=.14, top=.74, right=.97)
    for i, r in enumerate(q):
        v = int(r["mi355_steps"]); ax.bar(i, v, width=.55, color=C.COMPUTE); ax.text(i, v + 4, str(v), ha="center", fontweight="bold", fontsize=13)
    ax.set_xticks(range(len(q)), [K.MONTH(r["date"][:7]) for r in q]); ax.set_yticks([]); ax.set_ylim(0, 185); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/amdgap-tests.svg", "Source: vLLM test settings at each date, our count; data/calc/amd_tests.csv. Older AMD chips had tests before.", "Tests on the MI355X", "; ".join(f"{r['date'][:7]}: {r['mi355_steps']}" for r in q))


def shim():
    s = SVG(960, 372, "Eight heads for a tool that takes sixteen", "The fast kernel accepts 16 or 128 attention heads. Kimi K2.5 on eight chips leaves eight per chip, so vLLM fell back to a slow kernel. The repair doubles each head, runs the fast kernel and throws the copies away: 4.7 times the output with 64 users."); s.heading("The part did not fit the tool", "Kimi K2.5 on eight MI355X with 64 users: eight attention heads for a kernel that takes sixteen, 2026")
    s.text(28, 90, "Before", 15, bold=True); s.text(28, 222, "After", 15, bold=True)
    for j in range(8):
        s.rect(110 + j * 26, 74, 22, 40, C.COMPUTE, r=3); s.rect(110 + j * 26, 206, 22, 40, C.COMPUTE, r=3)
    s.text(212, 134, "8 heads", 12.5, C.INK2, anchor="middle"); s.text(212, 266, "8 heads", 12.5, C.INK2, anchor="middle")
    s.line(330, 94, 420, 94, C.BAD, 2.4, arrow=True); s.rect(430, 74, 224, 40, C.TINT[C.BAD], C.BAD, 1.6); s.text(542, 99, "slow general kernel", 13.5, bold=True, anchor="middle"); s.text(674, 99, "348 tokens a second for each chip", 13)
    s.text(430, 134, "The fast one checks \"16 or 128\" and refuses", 12.5, C.INK2)
    s.line(330, 226, 420, 226, C.GOOD, 2.4, arrow=True)
    for j in range(16):
        s.rect(430 + j * 14, 206, 11, 40, C.COMPUTE if j % 2 == 0 else C.WAIT, r=2)
    s.text(542, 266, "each head twice makes 16", 12.5, C.INK2, anchor="middle"); s.line(542, 274, 542, 290, C.GOOD, 2.4, arrow=True); s.rect(430, 294, 224, 40, C.TINT[C.GOOD], C.GOOD, 1.6); s.text(542, 319, "fast kernel, 16 heads", 13.5, bold=True, anchor="middle"); s.text(674, 312, "1,647 tokens a second for each chip.", 13); s.text(674, 330, "The gray copies are thrown away", 12.5, C.INK2)
    s.source("Source: vLLM, change 35850 of 6 March 2026; InferenceX, 22 April 2026. A newer vLLM came in the same test."); s.save("svg/amdgap-shim.svg")


def old():
    L = [("DeepSeek R1, MI355X against B200", C.COMPUTE, "-", (12.25, 1.05, "DeepSeek R1, MI355X against B200")), ("gpt-oss, MI355X against B200", C.INK, "-", (4.35, .25, "gpt-oss, MI355X against B200")), ("DeepSeek R1, MI325X against H200", C.INK3, "--", (12.25, .40, "DeepSeek R1, MI325X against H200"))]; fig, ax = K.figure("On old models there is no common direction", "Middle of the speeds that both chips reach, fixed lengths of 8,192 and 1,024 tokens", h=4.0, left=.09, bottom=.12, top=.8, right=.96); X = lambda m: (int(m[:4]) - 2025) * 12 + int(m[5:]) - 10; say = []
    for k, c, ls, (tx, ty, t) in L:
        v = [r for r in EK.calc("amd_old_tests.csv") if r["series"] == k and "2025-10" <= r["month"] <= "2026-10"]; ax.plot([X(r["month"]) for r in v], [float(r["ratio"]) for r in v], color=c, lw=2.2, marker="o", ms=6, ls=ls); ax.text(tx, ty, t, color=c, fontsize=11, fontweight="bold", ha="right" if tx > 10 else "left"); say.append(f"{k}: " + ", ".join(f"{r['month']} {r['ratio']}" for r in v))
        for r in (v[0], v[-1]):
            up = (k.startswith("gpt") and r is v[0]) or (k.startswith("DeepSeek R1, MI325X"))
            ax.text(X(r["month"]) + (0 if r is v[0] or X(r["month"]) < 11 else .12), float(r["ratio"]) + (.05 if up else -.1), r["ratio"], ha="center" if r is v[0] or X(r["month"]) < 11 else "left", fontsize=11, fontweight="bold", color=c)
    ax.axhline(1, color=C.INK2, lw=1.4); ax.set_ylim(0, 1.15); ax.set_xlim(-.6, 13); ax.set_yticks([0, .5, 1], ["0", "0.5×", "1× equal"]); ax.set_xticks([X(m) for m in ("2025-10", "2026-01", "2026-05", "2026-10")], ["Oct 2025", "Jan 2026", "May 2026", "Oct 2026"])
    K.save(fig, "charts/amdgap-old.svg", "Source: InferenceX, our reading, grade B; data/calc/amd_old_tests.csv. Until about January 2026 AMD's results came from images that were not public.", "Old models", "; ".join(say))


if __name__ == "__main__":
    restart(); ninety(); december(); tests(); shim(); old()
