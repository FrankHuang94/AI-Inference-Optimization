"""vLLM deep dive: history, community and performance pictures. Data: milestones, benchmarks, data/calc/vllm_*.csv."""
import csv
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K
from timeline import column_timeline

CALC = K.ROOT / "data/calc"
B = {r["benchmark_id"]: r for r in K.rows("benchmarks.csv")}


def calc(n):
    with (CALC / n).open() as f:
        return list(csv.DictReader(f))


def timeline():
    P, G, X, M = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/vllm-timeline.svg", "Three and a half years, two rewrites", "Blue: code. Green: adoption and governance. Red: problem admitted or code removed. Orange: money.",
                    "vLLM timeline from its first commit in February 2023 to version 0.36.0 in December 2026.",
                    [("vllm-m01", "First commit at Berkeley, under the name CacheFlow", P), ("vllm-m02", "Starts serving Chatbot Arena", G), ("vllm-m05", "Public launch", P), ("vllm-m07", "PagedAttention paper", P),
                     ("vllm-m09", "Automatic prefix caching, after SGLang's paper", P), ("vllm-m10", "Joins the Linux Foundation's AI group", G), ("vllm-m11", "Team admits the GPU works only 38% of the time", X),
                     ("vllm-m17", "V1: new core, opt-in", P), ("vllm-m19", "Hosted by the PyTorch Foundation", G), ("vllm-m21", "Old V0 engine deleted", X), ("vllm-m24", "Overlapped scheduling on by default", P),
                     ("vllm-m25", "Inferact, founded by maintainers, raises $150M", M), ("vllm-m27", "Version 0.20 ships two regressions", X), ("vllm-m30", "Second rewrite, of the model runner, is default", P), ("vllm-m34", "First V1 runner deleted", X), ("vllm-m37", "Version 0.36.0", P)],
                    "Source: data/milestones.csv: git history, PyPI, release notes and project posts, 2023 to 2026.")


def family():
    s = SVG(960, 430, "Ideas vLLM borrowed and ideas it gave away", "vLLM took iteration-level batching from Orca, paging from operating systems, chunked prefill from Sarathi, Prefix reuse was published first by SGLang and disaggregation by DistServe and Splitwise; no proof of a direct line was found. Others took paged memory from vLLM.")
    s.heading("vLLM invented one big idea. The others were published first by somebody else", "Left: ideas and their first paper. Dashed: no proof of a direct line. Right: who built on vLLM or its idea.")
    for i, (t, b) in enumerate([("Batching step by step", "Orca, 2022"), ("Memory paging", "classic operating systems"), ("Cutting prompts into chunks", "Sarathi, 2023"), ("Reusing shared openings", "SGLang, December 2023"), ("Splitting prefill from decode", "Splitwise and DistServe, 2023 to 2024")]):
        y = 82 + i * 62
        s.box(28, y, 260, 50, t, b, C.INK2, size=13, body_size=12, fill=C.PANEL)
        s.path(f"M290,{y + 25} C340,{y + 25} 340,232 380,232", C.WAIT, 1.8, "5 4" if i in (3, 4) else "", arrow=True)
    s.rect(384, 156, 192, 152, C.COMPUTE, r=12); s.text(480, 200, "vLLM", 26, "#ffffff", True, "middle"); s.text(480, 228, "its own idea:", 13, "#ffffff", anchor="middle"); s.text(480, 248, "PagedAttention,", 14, "#ffffff", True, "middle"); s.text(480, 266, "2023", 14, "#ffffff", True, "middle")
    for i, (t, b) in enumerate([("DeepSeek's private engine", "grew from an early vLLM fork"), ("llm-d and NVIDIA Dynamo", "cluster software that runs vLLM"), ("Red Hat AI Inference Server", "commercial, supported vLLM"), ("Inferact", "company founded by maintainers"), ("Paged memory in other engines", "TensorRT-LLM, SGLang, FlashMLA")]):
        y = 82 + i * 62
        s.box(672, y, 260, 50, t, b, C.GOOD, size=13, body_size=12)
        s.path(f"M578,232 C620,232 620,{y + 25} 668,{y + 25}", C.WAIT, 1.8, arrow=True)
    s.source("Source: Kwon et al. (arXiv 2309.06180), Zheng et al. (2312.07104), Agrawal et al. (2308.16369), Patel et al. (2311.18677), Zhong et al. (2401.09670); DeepSeek open-infra-index, April 2025; company posts to 2026.")
    s.save("svg/vllm-family-tree.svg")


def cpu():
    fig, ax = K.figure("In 2024 the GPU was idle for most of each request's time", "Share of time, Llama 3 8B on one H100, before version 0.6.0", h=2.9, left=.03, right=.97, bottom=.2, top=.66)
    x = 0
    for n, v, c in [("Web server", 33, C.WAIT), ("Scheduling and preparing", 29, C.INK3), ("Running the model on the GPU", 38, C.COMPUTE)]:
        ax.barh(0, v - .4, left=x, height=.6, color=c); ax.text(x + v / 2, 0, f"{n}\n{v}%", ha="center", va="center", color="white" if c != C.WAIT else C.INK, fontweight="bold", fontsize=11); x += v
    ax.axis("off"); ax.set_xlim(0, 100)
    K.save(fig, "charts/vllm-cpu-overhead.svg", "Source: vLLM team, 5 September 2024 (company engineering post, grade C).", "Where time went in vLLM before 0.6.0", "Web server 33 percent, scheduling 29 percent, GPU execution 38 percent.")


def releases():
    r = [q for q in calc("vllm_releases.csv")]
    yrs = ["2023", "2024", "2025", "2026"]
    fig, ax = K.figure("Releases now arrive every two weeks", "Versions uploaded to the Python package index each year. A feature release ends in .0; the rest are patches.", h=3.9, bottom=.17, left=.08)
    for i, y in enumerate(yrs):
        big = sum(q["date"][:4] == y and q["minor_release"] == "yes" for q in r); small = sum(q["date"][:4] == y for q in r) - big
        ax.bar(i, big - .15, width=.42, color=C.INK2); ax.bar(i, small, bottom=big, width=.42, color=C.PANEL, edgecolor=C.INK3, lw=.8)
        ax.text(i, big + small + .7, str(big + small), ha="center", fontweight="bold")
        ax.text(i + .25, max(big / 2, .9), f"{big} feature", va="center", fontsize=10, color=C.INK2); ax.text(i + .25, big + small / 2 + (.8 if big < 5 else 0), f"{small} other", va="center", fontsize=10, color=C.INK2)
    ax.set_xticks(range(4), yrs); ax.set_ylim(0, 38); ax.set_xlim(-.4, 3.85); ax.grid(axis="x", visible=False)
    K.save(fig, "charts/vllm-releases.svg", "Source: PyPI upload dates, fetched 29 December 2026 by scripts/calc/vllm_releases.py.", "vLLM releases per year", "17 uploads in 2023, 30 in 2024, 24 in 2025 and 33 in 2026. Feature releases rose from 2 to 4 to 7 to 23.")


def community():
    a = [q for q in calc("vllm_community.csv") if q["organization"] != "Employer not known"]
    fig, ax = K.figure("Chip makers write more of the identified code than the founders' company", "Share of commits in the last six months, by employer, where it can be identified", h=4.5, left=.15, bottom=.16, right=.95)
    for i, q in enumerate(a[::-1]):
        v = float(q["share_pct"]); ax.barh(i, v, height=.5, color=C.INK2); ax.text(v + .2, i, f"{v:g}%  ({q['names']} people)", va="center", fontsize=10.5)
    ax.set_yticks(range(len(a)), [q["organization"] for q in a[::-1]]); ax.set_xlim(0, 18.5); ax.set_xticks([0, 5, 10, 15]); ax.grid(axis="y", visible=False); ax.xaxis.set_major_formatter(lambda v, _: f"{v:.0f}%")
    K.save(fig, "charts/vllm-community.svg", "Source: git history to 29 December 2026: 10,500 commits by about 2,008 people. Employers come from email domains and sign-off lines. 59% of commits have no known employer, so each bar is a minimum.",
           "Commits by employer", "AMD 14.2 percent, Inferact 6.4, Intel 5.5, NVIDIA 4.3, Red Hat 3.8, IBM 1.4, Mistral 1.2, Meta 0.5.")


def engines():
    P = [("vllm-b15", "DeepSeek V4.1 Flash, H200, agents\n150 tokens/s per user, vs SGLang"), ("vllm-b13", "GPT-OSS 120B, H200, chat\n100 tokens/s per user, vs TensorRT-LLM"), ("vllm-b12", "DeepSeek V4 Pro, B200, chat\n60 tokens/s per user, vs SGLang"),
         ("vllm-b17", "Kimi K3.1 Pro, GB300 rack, agents\n150 tokens/s per user, vs SGLang"), ("vllm-b14", "GPT-OSS 120B, B200, chat\n100 tokens/s per user, vs TensorRT-LLM"), ("vllm-b11", "DeepSeek V4 Pro, B200, chat\n30 tokens/s per user, vs SGLang"), ("vllm-b16", "DeepSeek V4.1 Flash, GB300 rack, agents\n300 tokens/s per user, vs SGLang")]
    fig, ax = K.figure("No engine wins everywhere, and the winner changes with speed per user", "vLLM output or value for money divided by the rival engine's, same chip and same speed per user", h=5.4, left=.4, bottom=.13, right=.95, top=.83)
    for i, (k, n) in enumerate(P[::-1]):
        v = float(B[k]["gain_x"]); ax.plot([1, v], [i, i], color=C.GRID, lw=4, solid_capstyle="butt", zorder=1); ax.scatter([v], [i], s=120, color=C.COMPUTE if v >= 1 else C.INK3, zorder=3, edgecolors="white", linewidths=1.5)
        ax.text(v + (.06 if v >= 1 else -.06), i, f"{v:.2f}×", va="center", ha="left" if v >= 1 else "right", fontweight="bold", fontsize=10.5)
    ax.axvline(1, color=C.INK2, lw=1.5); ax.set_yticks(range(len(P)), [q[1] for q in P[::-1]], fontsize=9.5); ax.set_xlim(.45, 2.5); ax.set_ylim(-.7, 7); ax.set_xticks([.5, 1, 1.5, 2], ["0.5×", "1× equal", "1.5×", "2×"]); ax.grid(axis="y", visible=False)
    ax.text(1.03, 6.75, "vLLM ahead", fontsize=10, color=C.INK2, va="center"); ax.text(.97, 6.75, "rival ahead", fontsize=10, color=C.INK2, ha="right", va="center")
    K.save(fig, "charts/vllm-engines.svg", "Source: InferenceX public runs, May to December 2026, in data/benchmarks.csv (grade A). Kimi row compares tokens per dollar. Versions and dates differ between engines, so treat 10% gaps as ties.",
           "vLLM against rival engines in seven independent tests", "Ratios: 2.16, 1.87, 1.41, 1.36, 0.88, 0.79 and 0.78.")


if __name__ == "__main__":
    timeline(); family(); cpu(); releases(); community(); engines()
