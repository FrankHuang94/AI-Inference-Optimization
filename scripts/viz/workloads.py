"""Pictures for page 1.5, all from data/workloads.csv except the fit matrix, which is this repo's judgment."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K

W = K.rows("workloads.csv")


def val(wl, metric, has, stat="median"):
    z = [float(q["value"]) for q in W if q["workload"] == wl and q["metric"] == metric and has in q["population"] and stat in q["statistic"] and q["value"]]
    assert z, (wl, metric, has); return z[0]


def shapes():
    pts = [("Chat (Azure, 2023)", val("chat", "input_tokens", "Two Azure"), val("chat", "output_tokens", "Two Azure"), (1.15, .72), "left"), ("Chat (Alibaba)", val("chat", "input_tokens", "Alibaba Cloud Bailian"), val("chat", "output_tokens", "Alibaba Cloud Bailian"), (.85, 1.1), "right"),
           ("Reasoning (Alibaba)", val("reasoning", "input_tokens", "Bailian"), val("reasoning", "output_tokens", "Bailian"), (1.18, 1.1), "left"), ("Long documents (Alibaba)", val("long_document", "input_tokens", "Bailian"), val("long_document", "output_tokens", "Bailian"), (1.18, 1.1), "left"),
           ("Code completion (Azure, 2023)", val("code_completion_2023", "input_tokens", "Azure"), val("code_completion_2023", "output_tokens", "Azure"), (1.2, 1), "left"),
           ("Coding agent (GitHub Copilot)", val("coding_agent", "input_tokens", "GitHub Copilot"), val("coding_agent", "output_tokens", "GitHub Copilot"), (.8, .55), "right"), ("Coding agent (AgentX test set)", val("coding_agent", "input_tokens", "AgentX"), val("coding_agent", "output_tokens", "AgentX"), (1.9, 2.0), "right")]
    fig, ax = K.figure("Coding agents read a hundred times more than chat but write no more", "Typical (median) tokens for each request to the model. Each mark is ten times the last.", h=5.2, bottom=.18, left=.1, right=.95)
    for n, a, b, (dx, dy), ha in pts:
        ax.plot([a], [b], "o", ms=12, color=C.MEMORY if "agent" in n else C.COMPUTE, mec="white", mew=1.6); ax.text(a * dx, b * dy, f"{n}\n{a:,.0f} in, {b:,.0f} out", fontsize=9.8, ha=ha, va="center")
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(200, 400000); ax.set_ylim(6, 6000); ax.minorticks_off(); ax.set_xticks([1000, 10000, 100000], ["1,000", "10,000", "100,000"]); ax.set_yticks([10, 100, 1000], ["10", "100", "1,000"]); ax.set_xlabel("Tokens read"); ax.set_ylabel("Tokens written")
    K.save(fig, "charts/work-shapes.svg", "Source: data/workloads.csv: Azure and Alibaba public traces, GitHub Copilot study (June 2026), InferenceX AgentX test set (2026). Agent figures count cached text and are for each call to the model.",
           "Tokens in and out by workload", "; ".join(f"{n}: {a:,.0f} in, {b:,.0f} out" for n, a, b, *_ in pts))


def reuse():
    items = [("Coding agents, developers' logs", val("coding_agent", "cache_hit_rate", "4,265 sessions", "token-weighted")), ("Coding agents, OpenRouter", val("coding_agent", "cache_hit_rate", "OpenRouter", "share")), ("Copilot, within a session", val("coding_agent", "cache_hit_rate", "GitHub Copilot", "within")), ("Copilot, after the user returns", val("coding_agent", "cache_hit_rate", "GitHub Copilot", "turn boundary")),
             ("Copilot, after a model switch", val("coding_agent", "cache_hit_rate", "GitHub Copilot", "model switch")), ("DeepSeek's whole service, 2025", val("mixed_consumer", "cache_hit_rate", "DeepSeek", "24-hour")), ("Kimi long documents", val("long_document", "cache_hit_rate", "Kimi", "approx")), ("Chat, OpenRouter", val("chat", "cache_hit_rate", "OpenRouter", "share"))]
    fig, ax = K.figure("Agents reuse nine tenths of their input, until someone pauses", "Share of input tokens found in the cache", h=5.2, left=.34, bottom=.13, right=.94)
    for i, (n, v) in enumerate(items[::-1]):
        ax.barh(i, v, height=.56, color=C.BAD if "switch" in n or "returns" in n else C.MEMORY); ax.text(v + 1.4, i, f"{v:.0f}%", va="center", fontweight="bold")
    ax.set_yticks(range(len(items)), [q[0] for q in items[::-1]]); ax.set_xlim(0, 106); ax.set_xticks(range(0, 101, 25), [f"{v}%" for v in range(0, 101, 25)]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/work-reuse.svg", "Source: data/workloads.csv: arXiv 2606.30560, OpenRouter (November 2026), GitHub Copilot study (June 2026), DeepSeek (February 2025), Mooncake (FAST 2025). Methods differ. Red: where reuse breaks.",
           "Cache reuse by workload", "; ".join(f"{n}: {v:.0f}%" for n, v in items))


def limits():
    items = [("Voice agent, vendor target", 375, None), ("Chat, strict (Llama 2 70B)", 450, 25), ("Chat, strict (Llama 3.1 8B)", 500, 33), ("Reasoning, strict (DeepSeek-R1)", 1500, 67), ("Reasoning, strict (GPT-OSS 120B)", 2000, 50), ("Chat, relaxed (Llama 2 70B)", 2000, 5), ("Long documents, strict (Llama 405B)", 4500, 12.5)]
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.8)); fig.subplots_adjust(top=.72, bottom=.17, left=.33, right=.95, wspace=.12)
    fig.text(.03, 1 - .32 / 4.8, "What counts as fast enough depends on the job", fontsize=14.5, fontweight="bold", va="center")
    fig.text(.03, 1 - .62 / 4.8, "Public speed limits. 99 of 100 answers must meet them in MLPerf, the industry benchmark.", fontsize=10.5, color=C.INK2, va="center")
    for ax, k, t, c, f in [(axs[0], 1, "Longest wait for the first token", C.WAIT, lambda v: f"{v / 1000:g} s" if v >= 1000 else f"{v} ms"), (axs[1], 2, "Slowest pace, tokens a second", C.MEMORY, lambda v: f"{v:g}")]:
        for i, q in enumerate(items[::-1]):
            if q[k] is None:
                ax.text(1, i, "none stated", va="center", fontsize=10, color=C.INK2); continue
            ax.barh(i, q[k], height=.55, color=c); ax.text(q[k] * 1.02 + max(z[k] or 0 for z in items) * .01, i, f(q[k]), va="center", fontweight="bold", fontsize=10.5)
        ax.set_title(t, loc="left", fontsize=11, fontweight="bold"); ax.set_xticks([]); ax.grid(False); ax.set_xlim(0, max(z[k] or 0 for z in items) * 1.2); ax.set_ylim(-.6, len(items) - .4); ax.set_yticks(range(len(items)), [q[0] for q in items[::-1]] if k == 1 else [""] * len(items)); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/work-limits.svg", "Source: MLPerf Inference rules for round 6.1 (September 2026); Twilio voice-agent guide (November 2025) for the language-model step alone. Data in data/workloads.csv.",
           "Public latency limits by workload", "; ".join(f"{n}: first token within {a} ms" + (f", at least {b} tokens per second" if b else "") for n, a, b in items))


def pauses():
    items = [("Agent: between two model calls", val("coding_agent", "gap_between_calls", "GitHub Copilot"), "a tool runs"), ("Chat: between two messages", val("chat", "gap_between_turns", "Alibaba"), "a person reads"), ("Agent: until the user returns", val("coding_agent", "gap_between_turns", "GitHub Copilot"), "a person decides"), ("Reasoning: between two messages", val("reasoning", "gap_between_turns", "Alibaba", "peak"), "a person reads")]
    items.sort(key=lambda q: q[1])
    fig, ax = K.figure("The cache waits a second for a tool, and minutes for a person", "Typical pause before the same text is needed again, in seconds. Each mark is ten times the last.", h=4.3, left=.31, bottom=.17, right=.95)
    for i, (n, v, w) in enumerate(items[::-1]):
        ax.barh(i, v, left=0, height=.54, color=C.WAIT); ax.text(v * (1.1 if v < 10 else .9), i, f"{v:g} s, {w}", va="center", ha="left" if v < 10 else "right", color=C.INK if v < 10 else "white", fontweight="bold", fontsize=10.5)
    ax.axvline(300, color=C.INK2, lw=1.5, ls=(0, (6, 4))); ax.text(320, 3.42, "a common cache lifetime: 5 minutes", fontsize=10, color=C.INK2, va="center")
    ax.set_xscale("log"); ax.set_xlim(.5, 9000); ax.set_ylim(-.5, 3.75); ax.minorticks_off(); ax.set_xticks([1, 10, 100, 1000], ["1", "10", "100", "1,000"]); ax.set_yticks(range(len(items)), [q[0] for q in items[::-1]]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/work-pauses.svg", "Source: data/workloads.csv: GitHub Copilot study (June 2026), Alibaba public trace, arXiv 2505.09999 (2025). Cache lifetime: Anthropic's standard cache write, in data/prices.csv.",
           "Pause between requests that share text", "; ".join(f"{n}: {v:g} seconds" for n, v, _ in items))


FIT = {  # 3 = first thing to do, 2 = clear help, 1 = some help, 0 = little or no help. Judgment, explained on the page.
    "Chat": [2, 1, 2, 2, 2, 1, 0], "Coding agent": [3, 3, 2, 2, 2, 2, 0], "Reasoning": [1, 1, 2, 3, 1, 1, 0], "Long documents": [2, 3, 2, 1, 3, 1, 0],
    "Voice": [1, 1, 2, 3, 2, 1, 1], "Images, video": [0, 0, 2, 0, 0, 0, 3], "Overnight batch": [1, 1, 3, 0, 1, 2, 1]}
COLS = [("Prefix\ncaching", "2.3"), ("Cache\nstorage", "2.5"), ("Smaller\nnumbers", "2.6"), ("Speculative\ndecoding", "2.7"), ("Split read\nand write", "2.8"), ("Model\nrouting", "2.12"), ("Fewer\nsteps", "2.14")]


def fit():
    s = SVG(960, 456, "Which techniques fit which workload", "; ".join(f"{k}: " + ", ".join(f"{c[0].replace(chr(10), ' ')} {v}" for c, v in zip(COLS, r)) for k, r in FIT.items()))
    s.heading("Start with different techniques for each workload", "This repo's judgment from the evidence on this page. Bigger and darker means do it earlier.")
    x0, y0, cw, rh = 220, 138, 102, 40
    for j, (n, c) in enumerate(COLS):
        for q, ln in enumerate(n.split("\n")):
            s.text(x0 + j * cw + cw / 2, 92 + q * 15, ln, 12.5, bold=True, anchor="middle")
        s.text(x0 + j * cw + cw / 2, 123, f"card {c}", 11.5, C.INK2, anchor="middle")
    for i, (k, r) in enumerate(FIT.items()):
        y = y0 + i * rh
        s.line(28, y, 932, y, C.GRID, 1); s.text(28, y + 25, k, 14, bold=True)
        for j, v in enumerate(r):
            cx, cy = x0 + j * cw + cw / 2, y + rh / 2
            if v:
                s.circle(cx, cy, [0, 6, 10, 15][v], C.TINT[C.COMPUTE] if v == 1 else C.COMPUTE if v == 3 else "#7db0ea", C.COMPUTE, 1.2); s.text(cx, cy + 4.2, str(v) if v > 1 else "", 11.5, "#ffffff", True, "middle")
            else:
                s.text(cx, cy + 4, "–", 13, C.INK3, anchor="middle")
    s.line(28, y0 + 7 * rh, 932, y0 + 7 * rh, C.GRID, 1)
    s.text(28, 440 - 0, "3 first thing to do · 2 clear help · small dot some help · – little or none. Judgment, December 2026.", 11.5, C.INK2)
    s.save("svg/work-fit.svg")


if __name__ == "__main__":
    shapes(); reuse(); limits(); pauses(); fit()
