"""Case 3.19.4: NVIDIA opens its engine, feeds its rivals and sells the bundle."""
import palette as C
import chartkit as K
import engine_kit as EK
from svgkit import SVG

N = {r["name"]: float(r["value"]) for r in EK.calc("case_counts.csv")}


def closed():
    V = [("0.5.0", "October 2023", ["planner"]), ("0.18.2", "April 2025", ["planner", "server", "kernels", "two connectors"]), ("0.19.0", "May 2025", []), ("1.3.0", "November 2026", ["two that build kernels"])]; s = SVG(960, 316, "What was closed in NVIDIA's engine", "; ".join(f"{v}, {d}: {int(N['trt_closed_' + v])} closed libraries" for v, d, _ in V) + ". Beside them the compiled programs for the arithmetic, 9,330 in version 1.3.0, are closed, too.")
    s.heading("NVIDIA opened the rules and kept the arithmetic", "Closed libraries in TensorRT-LLM at four versions")
    for i, (v, d, what) in enumerate(V):
        x = 28 + i * 230; n = int(N["trt_closed_" + v]); s.rect(x, 82, 214, 172, C.PANEL); s.text(x + 14, 106, v, 15, bold=True); s.text(x + 14, 126, d, 12.5, C.INK2)
        for j in range(n):
            s.rect(x + 14 + j * 36, 142, 30, 30, C.INK, r=3)
        s.text(x + 14, 200, f"{n} closed" if n else "none", 13.5, bold=True); s.text(x + 14, 222, ", ".join(what) if what else "all rules can be read", 12.5, C.INK2, maxw=190)
    s.text(28, 280, "Beside them in 1.3.0: 9,330 compiled programs for the chip, without source and under NVIDIA's own license", 13, C.INK)
    s.source("Source: TensorRT-LLM source code at four tags, December 2026, our count; data/calc/case_counts.csv. Copies for two kinds of processors are counted once."); s.save("svg/gift-closed.svg")


def nim():
    R = [("1.0", "Jun 2024", 1, 1, 0), ("1.3", "2024", 1, 1, 0), ("1.7", "early 2025", 1, 1, 1), ("1.15", "the last 1.x", 1, 1, 1), ("2.0", "30 Mar 2026", 0, 1, 0), ("2.1", "by Nov 2026", 0, 1, 1)]; q = {r["nim_version"]: r for r in EK.calc("nim_engines.csv")}
    assert int(q["1.7.0"]["lines_sglang"]) and int(q["1.0.0"]["lines_tensorrt_llm"])
    s = SVG(960, 330, "Which engine sits in NVIDIA's paid container", "; ".join(f"version {v}: " + ", ".join(n for n, k in zip(("TensorRT-LLM", "vLLM", "SGLang"), e) if k) for v, _, *e in R)); s.heading("NVIDIA's paid product no longer contains NVIDIA's engine", "Engines in its container for language models, by version")
    for i, (v, d, *_) in enumerate(R):
        s.text(190 + i * 124 + 58, 88, v, 14, bold=True, anchor="middle"); s.text(190 + i * 124 + 58, 106, d, 11.5, C.INK2, anchor="middle")
    for j, n in enumerate(("TensorRT-LLM", "vLLM", "SGLang")):
        y = 118 + j * 54; s.text(28, y + 28, n, 14, bold=True)
        for i, r in enumerate(R):
            on = r[2 + j]; s.rect(190 + i * 124, y, 116, 44, (C.COMPUTE if j == 0 else C.INK2) if on else C.SURFACE, "none" if on else C.WAIT, 1.2, 6, "" if on else "4 3"); s.text(190 + i * 124 + 58, y + 27, "inside" if on else "out", 12.5, "#ffffff" if on else C.INK3, bool(on), "middle")
    s.text(28, 296, "In 2.1 each image holds one engine, vLLM or SGLang", 12.5, C.INK2); s.source("Source: release notes of NIM for language models, 2024 to 2026; data/calc/nim_engines.csv."); s.save("svg/gift-nim.svg")


def people():
    q = [r for r in EK.calc("nvidia_people.csv") if r["month"] >= "2024-01" and r["month"] < "2026-13"]; H = {}
    for r in q:
        y, m = r["month"].split("-"); k = f"{'first' if int(m) < 7 else 'second'}\nhalf {y}"; a, b = H.get(k, (0, 0)); H[k] = (a + int(r["vllm_nvidia_commits"]), b + int(r["sglang_nvidia_commits"]))
    fig, ax = K.figure("NVIDIA's people moved into the rivals' code", "Changes to vLLM and SGLang from NVIDIA addresses, by half-year", h=4.0, left=.06, bottom=.2, top=.78, right=.97)
    for i, (k, (a, b)) in enumerate(H.items()):
        ax.bar(i, a, width=.78, color=C.COMPUTE); ax.bar(i, b, width=.78, bottom=a, color=C.INK2); ax.text(i, a + b + 12, str(a + b), ha="center", fontweight="bold", fontsize=12)
        if a > 60:
            ax.text(i, a / 2, f"vLLM {a}", ha="center", va="center", color="white", fontsize=10.5); ax.text(i, a + b / 2, f"SGLang {b}", ha="center", va="center", color="white", fontsize=10.5)
    ax.set_xticks(range(len(H)), list(H)); ax.set_yticks([]); ax.set_ylim(0, max(a + b for a, b in H.values()) * 1.12); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/gift-people.svg", "Source: git histories, addresses of the company only, so a lower limit; data/calc/nvidia_people.csv, 30 December 2026.", "NVIDIA in the rivals' code", "; ".join(f"{k.replace(chr(10), ' ')}: vLLM {a}, SGLang {b}" for k, (a, b) in H.items()))


def scale():
    d = N["nvidia_dc_sales_fy2026_busd"]; R = [("Data center sales, one year", d, C.MONEY), ("One percent of that", d / 100, C.MONEY), ("All software, yearly rate, November 2024", next(float(r["figure_usd_m"]) for r in K.rows("revenue.csv") if r["revenue_id"] == "c319-4-rev-nvsw-2024-11") / 1000, C.INK2)]
    fig, ax = K.figure("One percent of the chips is worth all the software of late 2024", "Billions of dollars", h=3.0, left=.39, bottom=.13, top=.74, right=.9)
    for i, (n, v, c) in enumerate(R[::-1]):
        ax.barh(i, v, height=.56, color=c); ax.text(v + 2, i, f"${v:.1f}B", va="center", fontweight="bold", fontsize=12.5)
    ax.set_yticks(range(3), [n for n, _, _ in R[::-1]]); ax.set_xlim(0, d * 1.14); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/gift-scale.svg", "Source: NVIDIA, annual report for the year to 25 January 2026 (sales) and earnings call of 20 November 2024 (software, service and support; about). Different periods.", "Sales and software", "; ".join(f"{n}: {v:.1f} billion dollars" for n, v, _ in R))


def motives():
    R = [("Said about this decision", C.GOOD, ["Others can \"develop and optimize\" with it (Dynamo, March 2025)", "Kernels \"for easy integration\" into rivals' engines (June 2025)", "Easier to use (the change to PyTorch)"]), ("Said about something else", C.WAIT, ["Models tuned on US platforms bring use and feedback (May 2025)", "Open models on competitors' chips \"could reduce demand\" (annual report)"]), ("Our reading, said by nobody", C.DRAFT, ["Users preferred engines that they could read and change", "New models ran elsewhere first", "The money is in the chip"])]
    s = SVG(960, 296, "Three kinds of reasons", "; ".join(f"{h}: {', '.join(t)}" for h, _, t in R)); s.heading("What was said, what was said about something else, and what is our reading", "Reasons for giving the software away")
    for i, (h, c, t) in enumerate(R):
        x = 28 + i * 306; s.rect(x, 78, 292, 176, C.TINT[c], c, 1.6); s.text(x + 14, 104, h, 14, bold=True, maxw=264); y = 134
        for ln in t:
            s.circle(x + 20, y - 4, 3, C.INK2); y = s.text(x + 32, y, ln, 12.5, C.INK, maxw=246) + 10
    s.source("Source: NVIDIA press releases, blog, annual report and earnings call, 2025 and 2026; the grouping is ours."); s.save("svg/gift-motives.svg")


if __name__ == "__main__":
    closed(); nim(); people(); scale(); motives()
