"""Pictures for page 1.2. Model from labs/roofline; chip figures from data/hardware_generations.csv; bandwidth use from data/benchmarks.csv notes."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "labs/roofline"))
import palette as C
import chartkit as K
import lab


def roof():
    import numpy as np
    m, h = lab.LLAMA_8B, lab.H100_FP16
    F, B = h["flops"] / 1e12, h["bandwidth"] / 1e12; bal = F / B
    fig, ax = K.figure("The roof has two parts: a slope set by memory and a flat top set by arithmetic", "Llama 3.1 8B in 16-bit on one H100. Each mark is ten times the last.", h=5.3, bottom=.21, right=.96)
    ax.axvspan(.3, bal, color=C.TINT[C.MEMORY], alpha=.6, lw=0); ax.axvspan(bal, 5e4, color=C.TINT[C.COMPUTE], alpha=.7, lw=0)
    x = np.logspace(-.52, 4.7, 200); ax.plot(x, np.minimum(F, x * B), color=C.INK, lw=2.4)
    for (o, b), n, c, dx, dy, ha in [(lab.decode_step(m, 1, 1000), "write, 1 user", C.MEMORY, 1.35, .62, "left"), (lab.decode_step(m, 32, 1000), "write, 32 users", C.MEMORY, .72, 1.5, "right"),
                                 (lab.decode_step(m, 128, 1000), "write, 128 users", C.MEMORY, .72, 1.5, "right"), (lab.prefill_step(m, 1000), "read 1,000 tokens", C.COMPUTE, 1.1, .5, "left")]:
        q = o / b; y = min(F, q * B)
        ax.plot([q], [y], "o", ms=11, color=c, mec="white", mew=1.8, zorder=5); ax.text(q * dx, y * dy, f"{n}: {100 * y / F:.0f}% used" if y / F > .01 else f"{n}: {100 * y / F:.1f}% used", ha=ha, va="center", fontsize=10.5, fontweight="bold")
    ax.text(.42, 2100, "waiting for memory", fontsize=11, color=C.INK2); ax.text(4.2e4, 2100, "limited by arithmetic", fontsize=11, color=C.INK2, ha="right"); ax.axvline(bal, color=C.INK2, lw=1.2, ls=(0, (6, 4))); ax.text(bal * .93, .62, f"balance point: {bal:.0f}", ha="right", fontsize=10.5, color=C.INK2)
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(.3, 5e4); ax.set_ylim(.5, 4000); ax.minorticks_off(); ax.set_yticks([1, 10, 100, 1000], ["1", "10", "100", "1,000"]); ax.set_xticks([1, 10, 100, 1000, 10000], ["1", "10", "100", "1,000", "10,000"])
    ax.set_xlabel("Operations for each byte read from memory"); ax.set_ylabel("Trillion operations a second")
    K.save(fig, "charts/roof-h100.svg", "Source: this repo's model in labs/roofline/lab.py, after Williams, Waterman and Patterson (2009); H100 data sheet: 989 trillion 16-bit operations a second and 3.35 TB/s. Peaks, not measured speeds.",
           "Roofline of an H100 with four jobs marked", "Writing for one user uses 0.3 percent of the arithmetic, 32 users 9 percent and 128 users 22 percent. Reading a 1,000-token prompt uses all of it. The balance point is 295 operations per byte.")


def measured():
    d = json.loads((Path(lab.__file__).parent / "measured.json").read_text()); r = d["rows"]
    top = max(q["gops"] for q in r)
    fig, ax = K.figure(f"On an ordinary processor, sharing each read gave {top / r[0]['gops']:.0f} times more arithmetic", "Billion operations a second when one large matrix is multiplied by 1 to 256 vectors at once", h=4.5, bottom=.2, right=.95)
    for i, q in enumerate(r):
        ax.bar(i, q["gops"], width=.62, color=C.COMPUTE); ax.text(i, q["gops"] + top * .02, f"{q['gops']:.0f}", ha="center", fontweight="bold", fontsize=10.5)
    ax.set_xticks(range(len(r)), [q["vectors"] for q in r]); ax.set_xlabel("Vectors sharing one read of the matrix (like users sharing one step)"); ax.set_ylim(0, top * 1.14); ax.grid(axis="x", visible=False)
    K.save(fig, "charts/roof-measured.svg", f"Source: labs/roofline/lab.py on a {d['computer']}; matrix {d['matrix']}; 29 December 2026. Your numbers will differ; the shape should not.",
           "Measured operations per second against sharing", "; ".join(f"{q['vectors']} vectors: {q['gops']:.0f}" for q in r))


def balance():
    h = {q["hardware_id"]: q for q in K.rows("hardware_generations.csv")}
    ids = [("nvidia-a100-80gb", "NVIDIA A100, 2020"), ("nvidia-h100-sxm", "NVIDIA H100, 2022"), ("nvidia-h200-sxm", "NVIDIA H200, 2023"), ("nvidia-b200-sxm", "NVIDIA B200, 2024"), ("nvidia-gb300-nvl72-gpu", "NVIDIA GB300, 2025"), ("nvidia-rubin", "NVIDIA Rubin, 2026"), ("amd-mi355x", "AMD MI355X, 2025"), ("amd-mi455x", "AMD MI455X, 2026"), ("google-tpu7x-ironwood", "Google TPU 7x, 2025")]
    fig, ax = K.figure("Smaller numbers raise the bar: each format needs more work for every byte", "Operations a chip must do with each byte to stay busy. Peak dense arithmetic divided by memory bandwidth.", h=5.4, left=.23, bottom=.2, right=.95, top=.8)
    out = []
    for i, (k, n) in enumerate(ids[::-1]):
        b = float(h[k]["bandwidth_tb_s"]); vals = [(f, float(h[k][c]) / b) for f, c in (("16-bit", "fp16_tflops"), ("8-bit", "fp8_tflops"), ("4-bit", "fp4_tflops")) if h[k][c]]
        ax.plot([vals[0][1], vals[-1][1]], [i, i], color=C.GRID, lw=4, zorder=1)
        for f, v in vals:
            mk = {"16-bit": "o", "8-bit": "s", "4-bit": "D"}[f]
            ax.plot([v], [i], mk, ms=9 if mk != "D" else 8, color=C.COMPUTE, mec="white", mew=1.2, zorder=3); ax.text(v, i + .24, f"{v:,.0f}", ha="center", fontsize=9.5)
        out.append(n + ": " + ", ".join(f"{f} {v:.0f}" for f, v in vals))
    ax.set_yticks(range(len(ids)), [q[1] for q in ids[::-1]]); ax.set_ylim(-.5, len(ids) - .3); ax.set_xlim(0, 2050); ax.grid(axis="y", visible=False); ax.xaxis.set_major_formatter(lambda v, _: f"{v:,.0f}"); ax.set_xlabel("Operations for each byte")
    fig.legend(handles=[K.plt.Line2D([], [], marker=m, color=C.COMPUTE, ls="", ms=8, label=l) for m, l in (("o", "16-bit"), ("s", "8-bit"), ("D", "4-bit"))], loc="upper left", bbox_to_anchor=(.02, .86), ncols=3, fontsize=10)
    K.save(fig, "charts/roof-balance.svg", "Source: data/hardware_generations.csv, vendor pages opened 29 December 2026. Rubin uses 19.2 TB/s; another NVIDIA page says 22. Writing for one user offers 1 to 4 operations for each byte.",
           "Balance point by chip and number format", "; ".join(out[::-1]))


def reached():
    b = lambda i, f="throughput": round(K.bench(i, f))
    small = [b(f"f-bm-dram-{m}") for m in ("opt13b", "opt27b", "llama27b", "llama213b")]
    one = lambda n, v, e: (n, v, v, e)
    items = [one("Simple read loop, H100", round(100 * K.bench("f-bm-ix-membw-h100", "gain_x")), "the practical ceiling"), ("Four small models, one H100, full batches", min(small), max(small), "vLLM, 2024"), one("Qwen 2.5 7B, one user, L4 (a slow chip)", b("f-bm-b1-l4"), "Transformers"),
             one("Qwen 2.5 7B, one user, H100", b("f-bm-b1-h100"), "Transformers"), one("Llama 70B, four H100s, 32 users", b("f-bm-rpu-h100"), "vLLM with Dynamo"), one("Qwen3 32B, one H100, 32 users", b("f-bm-qwen32b-vllm"), "vLLM")]
    fig, ax = K.figure("Real engines leave much of the memory bandwidth unused", "Share of peak memory bandwidth in use while writing", h=4.7, left=.4, bottom=.16, right=.94)
    for i, (n, a, b, e) in enumerate(items[::-1]):
        c = C.INK3 if "ceiling" in e else C.MEMORY
        ax.barh(i, b, height=.5, color=c); 
        if a != b:
            ax.barh(i, b - a, left=a, height=.5, color=C.TINT[C.MEMORY], edgecolor=C.MEMORY, lw=1)
        ax.text(b + 1.5, i, (f"{a} to {b}%" if a != b else f"{b}%"), va="center", fontweight="bold", fontsize=10.5)
    ax.set_yticks(range(len(items)), [f"{q[0]}\n{q[3]}" for q in items[::-1]], fontsize=9.8); ax.set_xlim(0, 104); ax.set_xticks(range(0, 101, 25), [f"{v}%" for v in range(0, 101, 25)]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/roof-reached.svg", "Source: InferenceX uBenchX (October 2026); arXiv 2503.08311, 2605.30571, 2602.18568 and 2610.13325 (2025 to 2026). Setups differ, so compare the general level only.",
           "Share of memory bandwidth used while writing", "; ".join(f"{n}: {a}{'' if a == b else f' to {b}'} percent" for n, a, b, _ in items))


if __name__ == "__main__":
    roof(); measured(); balance(); reached()
