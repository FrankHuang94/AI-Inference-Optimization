"""Chapter 3.12: form, translator and safe room; timeline; one call in four dialects; grammar engines; sandboxes; where the time of one request goes."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "calc"))
import agent_request

import palette as C
import chartkit as K
import engine_kit as EK
from svgkit import SVG
from timeline import column_timeline


def stack():
    EK.bands("svg/agent-stack.svg", "Three pieces stand between a model's text and an action", "Read from top to bottom. Each piece can fail on its own", "Four rows. The model writes. The form allows only fitting words: XGrammar, llguidance, Outlines. The translator turns text into a call: 57 programs in vLLM, 48 in SGLang, 14 in TensorRT-LLM. The safe room runs it: E2B, Modal, Daytona, Cloudflare.",
             [("The form", "allows only words that fit", C.COMPUTE, [("XGrammar", "first choice in vLLM and SGLang"), ("llguidance", "second choice in vLLM"), ("Outlines", "third choice in vLLM")], "text in the right shape"),
              ("The translator", "turns text into a call", C.NETWORK, [("vLLM", "63 names, 57 programs"), ("SGLang", "52 names, 48 programs"), ("TensorRT-LLM", "14")], "a name and values"),
              ("The safe room", "runs what the model wants", C.GOOD, [("Small virtual machine", "E2B, Vercel, Cloudflare, Daytona"), ("gVisor", "Modal, Google, OpenAI, Anthropic"), ("Container", "Daytona's older platform")], "")],
             "Source: source code of vLLM 0.36.0, SGLang 1.0.1 and TensorRT-LLM 1.3.0; documentation of the makers, December 2026.")


def timeline():
    P, G, X, M = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/agent-runtime-timeline.svg", "The safe rooms are older than the agents", "Blue: a new tool. Green: taken over by a larger project or service. Red: closed. Orange: money", "Timeline from gVisor in May 2018 to E2B's revenue in November 2026.",
                    [("l312-ms-gvisor18", "Google opens gVisor", P), ("l312-ms-firecracker18", "Amazon opens Firecracker", P), ("l312-ms-interpreter23", "OpenAI lets ChatGPT run code", G), ("l312-ms-lmfe23", "lm-format-enforcer", P), ("l312-ms-maskbench25", "MaskBench compares form engines", P),
                     ("l312-ms-responses25", "OpenAI's service keeps the conversation", G), ("l312-ms-cfsb26", "Cloudflare Sandboxes", P), ("l312-ms-daytona-closed26", "Daytona closes its source", X), ("l312-ms-agenticapi26", "vLLM's layer that remembers", P), ("l312-ms-modal1m26", "Modal: a million rooms at once", P),
                     ("l312-ms-agentsandbox26", "Kubernetes Agent Sandbox 1.0", G), ("l312-ms-resptemplate26", "Models ship their own call format", P), ("l312-ms-daytona1b26", "Daytona worth $1 billion", M), ("l312-ms-e2barr26", "E2B: over $100 million a year", M)],
                    "Source: data/milestones.csv: package index, release notes and company posts, 2018 to 2026.")


DIALECTS = [("GPT-OSS", ["<|start|>assistant<|channel|>commentary", "to=functions.get_weather <|constrain|>json", '<|message|>{"city": "Paris"}<|call|>']),
            ("Muse Spark", ["<|start|>assistant to=get_weather<|message|>", '<atem:function_calls><atem:invoke name="get_weather">', '<atem:parameter name="city">Paris</atem:parameter>', "</atem:invoke></atem:function_calls><|eom|>"]),
            ("Nemotron 3", ["</think><tool_call>", "<function=get_weather>", "<parameter=city>Paris</parameter>", "</function></tool_call>"]),
            ("Beam", ["<|start|>assistant to=get_weather<|channel|>analysis", '<|constrain|>xml<|message|><rfl:parameter name="city">', "Paris</rfl:parameter><|call|>"])]


def dialects():
    s = SVG(960, 470, "One request, four dialects", "The same call for the weather in Paris as four models write it: " + "; ".join(n for n, _ in DIALECTS) + ". All mean get_weather, city Paris."); s.heading("One request, four dialects", "\"What is the weather in Paris?\" The same call, as four models write it. Line breaks shortened")
    for i, (n, lines) in enumerate(DIALECTS):
        x = 28 + (i % 2) * 460; y = 80 + (i // 2) * 138; s.rect(x, y, 444, 126, C.PANEL); s.text(x + 14, y + 24, n, 13.5, bold=True)
        for j, ln in enumerate(lines):
            s.text(x + 14, y + 48 + j * 19, ln, 11.5, C.INK2, mono=True)
    s.line(480, 360, 480, 378, C.INK2, 2, arrow=True); s.rect(238, 382, 484, 44, C.TINT[C.GOOD], C.GOOD, 1.6); s.text(480, 409, "get_weather(city = \"Paris\")", 15, bold=True, anchor="middle", mono=True)
    s.source("Source: NVIDIA, tests for parsers in frontend-crates, table 1, November 2026."); s.save("svg/agent-dialects.svg")


def forms():
    q = sorted(EK.calc("maskbench.csv"), key=lambda r: float(r["mask_p99_us"])); short = lambda n: n.split(" (")[0].replace("LLGuidance", "llguidance")
    fig, ax = K.figure("Quick in the middle, slow at the end", "Time to work out which words may come next. Left end: the middle case. Right end: the slowest 1%", h=3.9, left=.2, bottom=.19, top=.78, right=.95)
    for i, r in enumerate(q[::-1]):
        a, b = float(r["mask_median_us"]) / 1000, float(r["mask_p99_us"]) / 1000; ax.plot([a, b], [i, i], color=C.TINT[C.COMPUTE], lw=9, solid_capstyle="round", zorder=1); ax.plot(a, i, "o", color=C.COMPUTE, ms=10, zorder=3); ax.plot(b, i, "o", color=C.INK, ms=10, zorder=3)
        f = lambda v: f"{v:.3f} ms" if v < .1 else f"{v:.1f} ms" if v < 10 else f"{v:.0f} ms"
        ax.text(a, i + .24, f(a), ha="center", fontsize=10.5, fontweight="bold"); ax.text(b, i + .24, f(b), ha="center", fontsize=10.5, fontweight="bold", bbox=dict(fc="white", ec="none", pad=.8), zorder=4)
    ax.axvline(10, color=C.INK3, lw=1.2, ls="--"); ax.text(11, len(q) - .5, "one step of a fast engine", fontsize=9.5, color=C.INK2, va="top")
    ax.set_yticks(range(len(q)), [short(r["engine"]) for r in q[::-1]]); ax.set_xscale("log"); ax.set_xlim(.0038, 200); ax.set_ylim(-.5, len(q) - .4); ax.set_xticks([.01, .1, 1, 10, 100], ["0.01 ms", "0.1", "1", "10", "100"]); ax.xaxis.minorticks_off(); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/agent-forms.svg", "Source: MaskBench, 27 March 2025, 11,306 forms, one processor thread, by the makers of llguidance, grade B; versions are old. Data: data/calc/maskbench.csv. The 10 ms line is our rule of thumb.", "Speed of four form engines", "; ".join(f"{short(r['engine'])}: middle {float(r['mask_median_us']) / 1000:g} ms, slowest 1% {float(r['mask_p99_us']) / 1000:g} ms" for r in q))


LARGER = ("Fly.io Sprites 1", "Sail")


def rooms():
    q = sorted(EK.calc("sandboxes.csv"), key=lambda r: float(r["build_job_s"])); fig, axs = __import__("matplotlib.pyplot", fromlist=["x"]).subplots(1, 2, figsize=(9.6, 5.0), sharey=True, gridspec_kw=dict(width_ratios=[1, 1.5], wspace=.08)); fig.subplots_adjust(top=.76, bottom=.12, left=.17, right=.95)
    fig.text(.03, 1 - .32 / 5, "Ten of eleven rooms open in under a second. The work takes 48 to 132", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 5, "Eleven sellers, middle values in seconds. Two processors and 4 GB, except the two marked *", fontsize=10.5, color=C.INK2, va="center")
    for ax, k, t, c in ((axs[0], "start_median_s", "Opening the room", C.WAIT), (axs[1], "build_job_s", "One build job inside", C.COMPUTE)):
        for i, r in enumerate(q[::-1]):
            v = float(r[k]); ax.barh(i, v, height=.62, color=c); ax.text(v + (.12 if k.startswith("start") else 2), i, f"{v:.2f}" if k.startswith("start") else f"{v:.0f}", va="center", fontsize=10, fontweight="bold")
        ax.set_title(t, fontsize=11, loc="left", fontweight="bold"); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    axs[0].set_xlim(0, 8.4); axs[1].set_xlim(0, 155); axs[0].set_yticks(range(len(q)), [r["provider"].replace(" 1", "") + ("*" if r["provider"] in LARGER else "") for r in q[::-1]])
    K.save(fig, "charts/agent-rooms.svg", "Source: AIMultiple, 27 November to 28 December 2026, 2,520 starts and 1,260 build jobs, one client in the US, grade B; data/calc/sandboxes.csv. * Fly.io: 8 processors. Sail: 16 GB, and 3 to 8 processors in five of six rounds.", "Eleven sandboxes", "; ".join(f"{r['provider']}: opens in {r['start_median_s']} s, build job {r['build_job_s']} s" for r in q))


def minute():
    r = agent_request.request(); m = agent_request.MIDDLE; q = EK.calc("tool_share.csv"); s = SVG(960, 432, "Where the time of an agent request goes", f"On one scale. The average request takes {r['request_s']:.0f} seconds: the model {r['model_s']:.0f}, tools {r['tools_s']:.0f}. The request in the middle takes {m['request_s']} seconds: the model {m['model_s']}, tools {m['tools_s']}.")
    s.heading("A few long jobs turn the picture around", "One request to a coding agent, from question to answer. Both bars have the same scale"); W = 904; k = W / (r["tools_s"] + r["model_s"]); a = r["model_s"] * k; b = m["model_s"] * k
    s.text(28, 88, f"The average request: {r['request_s'] / 60:.1f} minutes", 14, bold=True); s.rect(28, 98, a - 2, 50, C.COMPUTE, r=5); s.text(28 + a / 2, 129, f"The model writes: {r['model_s']:.0f} s", 15, "#ffffff", True, "middle"); s.rect(28 + a, 98, W - a, 50, C.INK2, r=5); s.text(28 + a + (W - a) / 2, 129, f"Tools run: {r['tools_s']:.0f} s", 15, "#ffffff", True, "middle")
    s.rect(28 + a, 154, max(1.33 * k, 2), 12, C.INK, r=0); s.text(28 + a + 12, 165, "opening one rented room: about 1 second", 12.5, C.INK2)
    s.text(28, 200, f"The request in the middle: {m['request_s']:.0f} seconds", 14, bold=True); s.rect(28, 210, b, 50, C.COMPUTE, r=5); s.rect(28 + b + 1, 210, 2, 50, C.INK2, r=0); s.text(28 + b + 14, 231, f"The model writes for {m['model_s']:.0f} s, tools run for {m['tools_s']} s", 14, bold=True); s.text(28 + b + 14, 250, "Three separate middles; they need not belong to one request", 12.5, C.INK2)
    s.text(28, 300, "Share of the tools in twelve measurements", 13.5, bold=True); s.line(28, 338, 932, 338, C.GRID, 3)
    for v in sorted(float(t["tool_share_pct"]) for t in q):
        s.circle(28 + 904 * v / 100, 338, 8, C.INK2, C.SURFACE, 2)
    for v, t in ((10.5, "web search 10.5%"), (39.5, "middle 39.5%"), (59.8, "this study 59.8%"), (90, "research with experiments 90%")):
        s.line(28 + 9.04 * v, 348, 28 + 9.04 * v, 358, C.INK3, 1.2); s.text(28 + 9.04 * v, 374, t, 12.5, C.INK2, anchor="middle")
    s.source("Source: TraceLab, 43 developers with Claude Code and Codex, June 2026, and five other studies; data/calc/tool_share.csv. They do not all measure the same thing."); s.save("svg/agent-minute.svg")


if __name__ == "__main__":
    stack(); timeline(); dialects(); forms(); rooms(); minute()
