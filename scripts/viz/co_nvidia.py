"""Pictures for the deep dive on NVIDIA's inference software. Data: milestones, deals; data/calc/profile_facts.csv, chipmakers_in_projects.csv, pytorch_people.csv, nim115_vs_vllm.csv, advantage_scores.csv."""
import statistics
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import company_kit as Q
import mini_kit as Z
from timeline import column_timeline

ME = "nvidia"
N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def doors():
    Q.doors("svg/nvidia-doors.svg", "The newest programs are free. Support and a steady edition cost money", "List prices of 31 December 2026", [
        ("Free programs", "TensorRT-LLM, Dynamo, Run:ai, and models in a container (NIM)", "No charge", "Help from a forum"),
        ("NVIDIA AI Enterprise", "Support, a steady edition of NIM, tested versions", "By the chip and year", "$4,500 for one year, $18,000 for five"),
        ("The same in a cloud", "On top of the price of the machine", "By the chip and hour", "$1, with three calls to support"),
        ("Single tools with support", "For example Run:ai, which shares chips among teams", "By the chip and year", "$2,600 on AWS, by private offer")],
        "Source: NVIDIA license guide and NIM documentation; AWS Marketplace; opened on 31 December 2026.")


def stack():
    Q.stack("svg/nvidia-stack.svg", "Closed at the base, open in the middle, and engines from others", "What NVIDIA's software for running models is made of", "Customers: clouds, hosts and companies with NVIDIA chips",
            [("From others", "open engines", C.INK2, [("vLLM", "in NIM since the first version"), ("SGLang", "in NIM again since version 2.1")]),
             ("Open source", "NVIDIA's own, free license", N, [("Dynamo, NIXL", "spread work over servers, move data"), ("TensorRT-LLM", "own engine; its kernels are closed"), ("Model Optimizer", "makes models smaller"), ("Run:ai, Slurm", "share chips, plan jobs")]),
             ("Closed", "for NVIDIA chips only", B, [("CUDA tools", "language and drivers"), ("TensorRT, cuDNN", "compiler and kernels"), ("9,330 kernels", "compiled, inside TensorRT-LLM"), ("Groq software", "compiler and runtime")])],
            "Source: licenses and release notes of the programs, December 2026.", "From others: vLLM and SGLang inside NIM. Open source: Dynamo, NIXL, TensorRT-LLM, Model Optimizer, Run:ai, Slurm. Closed: CUDA tools, TensorRT, cuDNN, 9,330 kernels, the software for Groq chips.")


def money():
    q = Z.facts(ME, "money"); items = [(r["label"], float(r["value"]), G if "sold" in r["label"] else M, f"${float(r['value']):g}B") for r in q]
    Z.bars("charts/nvidia-money.svg", "Three deals cost far more than NVIDIA last said it earns with software", "Billions of dollars. Orange: paid or agreed, 2025 and 2026. Green: sold in one year", items,
           "Source: NVIDIA filings of 2026 (grade A); earnings call of November 2024 (grade C), the last public figure for software. Single payments against a yearly rate. Groq designs chips; its price is for a license. Hugging Face is agreed, not closed.", "; ".join(f"{a}: {v:g} billion dollars" for a, v, *_ in items), left=.42)


def people():
    p = [r for r in Q.calc("chipmakers_in_projects.csv") if r["period"] == "2026H2"]; t = next(r for r in Q.calc("pytorch_people.csv") if r["half_year"] == "2026H2")
    get = lambda pr, co: next((int(r["commits"]), int(r["people"])) for r in p if r["project"] == pr and r["company"] == co); tor = lambda co: (int(t[f"{co}_commits"]), int(t[f"{co}_people"]))
    firms = (("AMD", X), ("Intel", C.WAIT), ("NVIDIA", N)); groups = [("vLLM", {c: get("vLLM", c) for c, _ in firms}), ("SGLang", {c: get("SGLang", c) for c, _ in firms}), ("PyTorch", {c: tor(c) for c, _ in firms})]
    H = 4.1; fig, ax = K.figure("In the open projects AMD does more than NVIDIA", "Changes from company addresses, July to December 2026. In brackets: people", h=H, left=.04, right=.97, top=.74, bottom=.12); alt = []
    for i, (g, v) in enumerate(groups):
        for k, (c, col) in enumerate(firms):
            n, m = v[c]; x = i + (k - 1) * .27; ax.bar(x, n, width=.24, color=col); ax.text(x, n + 22, f"{n:,} ({m})", ha="center", fontweight="bold" if c == "NVIDIA" else "normal", fontsize=10.3)
        alt.append(f"{g}: " + ", ".join(f"{c} {v[c][0]:,}" for c, _ in firms))
    ax.set_xticks(range(3), [g for g, _ in groups], fontweight="bold"); ax.set_yticks([]); ax.set_ylim(0, 1520); ax.grid(False); ax.spines["left"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=t_) for t_, c in firms], loc="upper left", bbox_to_anchor=(.02, .845), ncols=3, fontsize=10)
    K.save(fig, "charts/nvidia-people.svg", "Source: git history of the three projects, 1 July to 30 or 31 December 2026, our count by address. People who commit with a private address are missing, so each number is a lower limit.", "Changes by three chip makers in three open projects", "; ".join(alt))


def nim():
    q = [r for r in Q.calc("nim115_vs_vllm.csv") if r["engine"] == "tensorrt_llm"]; mid = lambda r: (float(r["slower_pct_low"]) + float(r["slower_pct_high"])) / 2; names = {"Llama 3.1 8B Instruct": "Llama 3.1 8B", "Llama 3.1 70B Instruct": "Llama 3.1 70B", "Llama 3.3 70B Instruct": "Llama 3.3 70B", "Llama-3.3-Nemotron-Super-49B-v1.5": "Nemotron Super 49B"}
    m = statistics.median(mid(r) for r in q); H = 3.7; fig, ax = K.figure(f"NVIDIA's own list: {len(q)} set-ups in which its engine did less than the free vLLM", "How much less work, percent. Each dot is one model on one kind of chip in one number format", h=H, left=.2, right=.96, top=.76, bottom=.2); alt = []
    for i, (k, n) in enumerate(names.items()):
        v = sorted(mid(r) for r in q if r["model"] == k); seen = {}
        for x in v:
            j = seen.get(x, 0); seen[x] = j + 1; ax.scatter([x], [3 - i + .13 * j], s=62, color=N, edgecolors="white", linewidths=1, zorder=3)
        alt.append(f"{n}: {len(v)} set-ups from {v[0]:g} to {v[-1]:g} percent")
    ax.axvline(m, color=C.INK2, ls=(0, (6, 4)), lw=1.4); ax.text(m + .8, 3.62, f"middle {m:g}%", fontsize=10, color=C.INK2); ax.set_yticks(range(4), list(names.values())[::-1]); ax.set_ylim(-.4, 3.95); ax.set_xlim(0, 85); ax.set_xticks([0, 20, 40, 60, 80], ["same", "20% less", "40%", "60%", "80%"]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/nvidia-nim.svg", "Source: release notes of NVIDIA NIM 1.15.0 to 1.15.5, known problems, last changed in August 2026; our count, data/calc/nim115_vs_vllm.csv. 100 users or more at once. The version of vLLM is not stated. A list of problems leaves out what went well.", "Work of NVIDIA's engine against open vLLM, by NVIDIA's own notes", f"{len(q)} set-ups, middle {m:g} percent less. " + "; ".join(alt))


def advantage():
    Q.advantage("charts/nvidia-advantage.svg", ME, "NVIDIA's inference software", "Strong through its chips and its money, weaker through the software itself")


TIMELINE = [("l39-ms-cuda06", "CUDA, a language for its chips", N), ("h-tensorrt16", "TensorRT, a compiler for finished models", N), ("h-trtis18", "The server program later called Triton", N), ("h-trtllm23", "TensorRT-LLM, with a closed core", N), ("h8-ms-nim24", "NIM: models and engines in a container, for money", M),
            ("c319-4-rev-nvsw-2024-11", "$1.5B a year with software: the last figure", M), ("deal_nvidia_runai", "Buys Run:ai for a reported $700M", X), ("h-dynamo25", "Dynamo appears, free", G), ("f33-ms-open25", "TensorRT-LLM fully open", G), ("deal_nvidia_groq", "License and team of Groq, $17B", X),
            ("f33-ms-nim26", "NIM drops its own engine for vLLM", B), ("nv9-ms-nim-free", "NIM free of charge", G), ("h8-ms-hfnvidia26", "Agrees to buy Hugging Face", X), ("nv9-ms-runai-open", "Run:ai opened", G), ("nv9-ms-fee2000", "Huang names $2,000 for each chip and year, as an example", M)]


def timeline():
    column_timeline("svg/nvidia-timeline.svg", "Years of selling, then two years of giving away", "Blue: product. Orange: money. Green: opened or free. Violet: purchase. Red: own engine dropped.", "Timeline of NVIDIA's inference software from 2006 to October 2026.", TIMELINE,
                    "Source: data/milestones.csv, data/deals.csv and data/revenue.csv; NVIDIA posts, documentation, code history and filings, 2006 to 2026.")


if __name__ == "__main__":
    doors(); stack(); money(); people(); nim(); advantage(); timeline()
