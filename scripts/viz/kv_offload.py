"""Pictures for technique card 2.5. Data: models.csv, benchmarks.csv, milestones.csv, prices.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K
import card_charts as CC
from timeline import column_timeline

M = {r["model_id"]: r for r in K.rows("models.csv")}
kv = lambda m: float(M[m]["kv_bytes_per_token"])
curve = lambda c: [(int(r["input_tokens"]), float(r["ttft_median_s"])) for r in K.rows("curves.csv") if r["curve_id"] == c]


def before_after():
    s = SVG(960, 396, "A user pauses: notes thrown away, or moved to slower memory",
            "Before: when the chip needs room, the notes of a waiting user are dropped, and the whole conversation is read again when the user returns. After: the notes move to processor memory or disk and are copied back.")
    s.heading("A pause no longer means starting over", "What happens to one user's notes while the user thinks, runs a test or has lunch")
    for y, t, after in ((86, "Before: notes live only in the chip's memory", False), (232, "After: notes move down to slower, cheaper memory", True)):
        s.text(28, y, t, 14, bold=True)
        s.box(28, y + 14, 190, 64, "User active", "notes on the chip", C.MEMORY, size=13.5)
        s.line(220, y + 46, 262, y + 46, arrow=True)
        if after:
            s.box(264, y + 14, 260, 64, "User pauses", "notes copied to processor memory, disk or network storage", C.NETWORK, size=13.5, body_size=12)
            s.line(526, y + 46, 568, y + 46, arrow=True)
            s.box(570, y + 14, 200, 64, "User returns", "notes copied back", C.NETWORK, size=13.5)
        else:
            s.box(264, y + 14, 260, 64, "User pauses", "✕ notes dropped to make room", C.BAD, size=13.5, dash="5 4")
            s.line(526, y + 46, 568, y + 46, arrow=True)
            s.box(570, y + 14, 200, 64, "User returns", "everything is read again", C.COMPUTE, size=13.5)
        s.line(772, y + 46, 802, y + 46, arrow=True)
        s.box(804, y + 14, 128, 64, "Next word", "sooner" if after else "late", C.GOOD if after else C.WAIT, size=13.5)
    s.source("Source: schematic, December 2026. Copying back wins only if the link is fast enough for the size of the notes.")
    s.save("svg/off-before-after.svg")


def animation():
    tiers = [("Chip memory", "fastest, dearest, tens to hundreds of GB", C.MEMORY), ("Processor memory", "about a hundred times slower to reach than chip memory", C.NETWORK), ("Local disk", "slower again, terabytes", C.NETWORK), ("Network storage", "shared by all machines", C.NETWORK)]
    frames = [([(0, "A"), (0, "B")], "Two users are active. Their notes are on the chip."), ([(0, "A"), (1, "B")], "B pauses. B's notes move to processor memory, and the seat is free."),
              ([(0, "A"), (0, "C"), (1, "B")], "C takes the free seat."), ([(0, "A"), (0, "C"), (2, "B")], "B is still away. The notes move down to disk."),
              ([(0, "A"), (0, "C"), (2, "B"), (3, "A")], "A copy of A's notes goes to shared storage, for other machines."), ([(0, "C"), (1, "A"), (0, "B"), (3, "A")], "B returns. The notes are copied up, and nothing is read again."),]
    s = SVG(960, 414, "Notes move down as a user goes quiet and come back up on return",
            "Four levels of memory. As user B pauses, B's notes move from the chip to processor memory and then to disk. When B returns the notes are copied back to the chip.")
    s.heading("Notes sink while a user is quiet and rise when they return", "Each block is one user's notes")

    def draw(i):
        at, msg = frames[i]
        for j, (t, sub, c) in enumerate(tiers):
            y = 82 + j * 62
            s.rect(28, y, 904, 52, C.TINT[c], c, 1.4); s.text(44, y + 22, t, 14, bold=True); s.text(44, y + 40, sub if j != 1 else "larger and cheaper; a few tens of GB a second", 12, C.INK2)
            for k, u in enumerate([u for q, u in at if q == j]):
                s.rect(440 + k * 130, y + 9, 118, 34, c, r=6); s.text(499 + k * 130, y + 31, f"user {u}", 13.5, "#ffffff", True, "middle")
        s.rect(28, 338, 904, 34, C.PANEL); s.text(42, 360, msg, 14)
    s.frames(draw, len(frames), 1.8)
    s.source("Source: schematic of the tiers offered by vLLM, SGLang HiCache, LMCache and Mooncake, December 2026.")
    s.save("anim/kv-offload-tiers.svg")


def timeline():
    P, E, X, O = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/off-timeline.svg", "From one graphics card to a hundred petabytes of drives", "Blue: technical step. Green: released code or production use. Red: dropped or a problem admitted. Orange: money.",
                    "Timeline of KV cache offloading from FlexGen in March 2023 to December 2026.",
                    [("c25-ms-flexgen23", "FlexGen runs a giant model on one small GPU, very slowly", P), ("c25-ms-cachegen23", "CacheGen sends compressed notes over a network", P), ("c25-ms-pensieve23", "Pensieve keeps finished turns in processor memory", P),
                     ("c25-ms-attentionstore24", "AttentionStore adds disks and loads ahead of time", P), ("c25-ms-trt090", "TensorRT-LLM ships a host-memory tier", E), ("c25-ms-lmcache24", "LMCache: first commit of an open cache layer", E),
                     ("h-mooncake24", "Mooncake: Kimi runs around a shared store", E), ("h-dscache24", "DeepSeek keeps notes on disk and cuts the price of a hit by 90%", O), ("c25-ms-sglang-hicache25", "SGLang adds HiCache", E),
                     ("c25-ms-vllm011", "vLLM gets its own offloading", E), ("c25-ms-llamacpp25", "llama.cpp switches it on by default", E), ("c25-ms-icms26", "NVIDIA announces a flash tier for notes", P),
                     ("vllm-m28", "vLLM adds tiers below processor memory", E), ("c25-ms-deepinfer26", "DeepSeek describes 100 PiB of SSD for notes", E), ("c25-ms-kvbm-removed26", "NVIDIA removes its own cache manager from Dynamo", X)],
                    "Source: data/milestones.csv; first versions of papers, tagged code and company posts, 2023 to 2026.")


def crossover():
    a, b = curve("c25-cv-recompute"), curve("c25-cv-load")
    fig, ax = K.figure("Computing again curves upward. Loading stays a straight line", "Seconds until the first new word. Llama 3.1 8B on one H100, notes kept in processor memory", h=4.8, right=.8, bottom=.18)
    ax.plot([q[0] / 1000 for q in a], [q[1] for q in a], color=C.COMPUTE, marker="o", ms=6, mec="white"); ax.plot([q[0] / 1000 for q in b], [q[1] for q in b], color=C.NETWORK, marker="o", ms=6, mec="white")
    ax.text(102, a[-1][1], f"read again\n{a[-1][1]:.2f} s", va="center", fontweight="bold"); ax.text(102, b[-1][1] + .1, f"load\n{b[-1][1]:.2f} s", va="center", fontweight="bold")
    ax.set_xlim(0, 100); ax.set_ylim(0, 7.4); ax.set_xticks([0, 25, 50, 75, 100], ["0", "25K", "50K", "75K", "100K"]); ax.set_xlabel("Tokens of conversation"); ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0f} s")
    K.save(fig, "charts/off-crossover.svg", "Source: vLLM and IBM Research, 8 January 2026; values read from the published chart. One request, GPU cache off, precision not stated.", "Time to first token: recompute against load",
           "Recomputing takes " + ", ".join(f"{q[1]:g} s at {q[0] // 1000}K" for q in a[::3]) + f". Loading takes {b[0][1]:g} s at 10K and {b[1][1]:g} s at 100K.")


def agents():
    ids = [("32", "c25-bm-glm54-offload-32"), ("64", "c25-bm-glm54-offload-64"), ("128", "c25-bm-glm54-offload-128")]
    fig, ax = K.figure("Without a second tier, this server collapses as agents arrive", "Tokens handled a second by each chip, prompts and cached text included. GLM-5.4 on eight AMD MI355X chips", h=4.8, left=.13, bottom=.17, right=.96, top=.76)
    for i, (n, k) in enumerate(ids):
        on = K.bench(k); off = K.bench(k.replace("offload", "chiponly"))
        ax.bar(i - .2, off, width=.37, color=C.WAIT); ax.bar(i + .2, on, width=.37, color=C.NETWORK)
        ax.text(i - .2, off + 250, f"{off:,.0f}", ha="center", fontsize=10.5); ax.text(i + .2, on + 250, f"{on:,.0f}\n{K.bench(k, 'gain_x'):g}×", ha="center", fontsize=10.5, fontweight="bold")
    ax.set_xticks(range(3), [f"{n} agents" for n, _ in ids]); ax.set_ylim(0, 17500); ax.set_yticks([0, 5000, 10000, 15000], ["0", "5,000", "10,000", "15,000"]); ax.grid(axis="x", visible=False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.WAIT, "Notes on the chips only"), (C.NETWORK, "Plus processor memory"))], loc="upper left", bbox_to_anchor=(.02, .85), ncols=2, fontsize=10)
    K.save(fig, "charts/off-agents.svg", "Source: InferenceX, recorded coding-agent sessions, 24 December 2026, vLLM, 8-bit; rows c25-bm-glm54-offload in data/benchmarks.csv. One run for each bar.", "Throughput with and without offloading at three loads",
           "; ".join(f"{n} agents: {K.bench(k.replace('offload', 'chiponly')):,.0f} without and {K.bench(k):,.0f} with offloading, {K.bench(k, 'gain_x'):g} times" for n, k in ids))


def evidence():
    CC.evidence("charts/off-evidence.svg", "From 22 times faster to 6 times slower, for the same idea", "Gain over the same system without the tier, on a scale that multiplies. Letter is the evidence grade. Red: worse.",
                [("", [("c25-bm-vllm-cpu-ttft-100k", "First word: 100K tokens from processor memory"), ("c25-bm-mori-k26-tiers-nvme", "First word: 128K tokens from drives"), ("c25-bm-lmcache-rdma-wins-16", "First word: 7K tokens, fast network path"), ("c25-bm-mori-k26-tiers-short", "First word: 4K tokens from processor memory"), ("c25-bm-lmcache-tcp-loses-16", "First word: 7K tokens, slow network path")]),
                 ("", [("c25-bm-glm54-offload-128", "Tokens handled: GLM-5.4, 128 agents"), ("c25-bm-vllm-tier-nvme", "Requests: drives behind memory, 512 chats"), ("c25-bm-glm54-offload-32", "Tokens handled: GLM-5.4, 32 agents"), ("c25-bm-kimik3-h200-offload-16", "Tokens handled: Kimi K3, 16 agents")])],
                "Source: data/benchmarks.csv, January to December 2026. Models, chips and loads differ; conditions are in the table on the page.", left=.42, log=True)


def two_races():
    a = dict(curve("c25-cv-recompute"))[100000]; b = dict(curve("c25-cv-load"))[100000]
    n1 = kv("llama-3.1-8b") * 100_000 / 50e9
    size = 2 * 36 * 8 * 128 * 2 * 7000; n2 = size / 2.3e9 + size / 41e9 + .012            # Qwen3 8B: 36 layers, 8 key/value heads of 128 numbers, 16-bit
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.2)); fig.subplots_adjust(top=.7, bottom=.2, left=.17, right=.96, wspace=.5)
    fig.text(.03, 1 - .32 / 4.2, "The same sum predicts a win on one link and a loss on another", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 4.2, "Seconds to the first new word, one request", fontsize=10.5, color=C.INK2, va="center")
    for ax, t, v in ((axs[0], "100,000 tokens from processor memory\n50 GB a second", [("Read again", a, C.COMPUTE), ("Load, sum", n1, C.TINT[C.NETWORK]), ("Load, measured", b, C.NETWORK)]), (axs[1], "7,000 tokens from another server\n2.3 GB a second", [("Read again", .22, C.COMPUTE), ("Load, sum", n2, C.TINT[C.NETWORK]), ("Load, measured", .57, C.NETWORK)])):
        ax.set_title(t, loc="left", fontsize=11, fontweight="bold"); m = max(q[1] for q in v)
        for i, (n, x, c) in enumerate(v[::-1]):
            ax.barh(i, x, height=.56, color=c, edgecolor=C.NETWORK if "sum" in n else c, lw=1); ax.text(x + m * .03, i, f"{x:.2f} s", va="center", fontweight="bold", fontsize=10.5)
        ax.set_yticks(range(3), [q[0] for q in v[::-1]]); ax.set_xlim(0, m * 1.25); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/off-two-races.svg", "Source: left, vLLM and IBM Research, 8 January 2026 (Llama 3.1 8B, H100). Right, LMCache, 15 December 2026 (Qwen3 8B, H200, TCP). The sums are ours: size of the notes ÷ speed of the link.", "Two worked examples",
           f"Llama 3.1 8B: read again {a:.2f} s, predicted load {n1:.2f} s, measured {b:.2f} s. Qwen3 8B over TCP: read again 0.22 s, predicted load {n2:.2f} s, measured 0.57 s.")


def capacity():
    tb = 14.4e12; it = [("DeepSeek V4.1 Flash", "deepseek-v4.1-flash"), ("DeepSeek-V3", "deepseek-v3"), ("Llama 3.1 70B", "llama-3.1-70b")]
    v = [(n, tb / kv(m) / 1e6) for n, m in it]
    fig, ax = K.figure("Small notes turn a disk tier from a luxury into a bargain", "Millions of tokens that 14.4 TB of storage can hold, DeepSeek's stated amount for each GPU", h=3.7, left=.24, bottom=.17, right=.9, top=.78)
    for i, (n, x) in enumerate(v[::-1]):
        ax.barh(i, x, height=.56, color=C.NETWORK); ax.text(x + 180, i, f"{x:,.0f} million", va="center", fontweight="bold", fontsize=10.5)
    ax.set_yticks(range(3), [q[0] for q in v[::-1]]); ax.set_xlim(0, 19500); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/off-capacity.svg", "Source: 14.4 TB from DeepSeek's DeepInfer deployment notes, December 2026; bytes for each token from data/models.csv. Our division.", "Tokens held by 14.4 TB", "; ".join(f"{n}: {x:,.0f} million tokens" for n, x in v))


def adoption():
    CC.adoption("charts/off-adoption.svg", "Four months to the first engine, 22 to vLLM, and still off in most", "Months after the first paper that reused finished turns from processor memory, December 2023",
                [("c25-ms-pensieve23", "Paper (Pensieve)"), ("c25-ms-trt090", "TensorRT-LLM"), ("c25-ms-sglang-hicache25", "SGLang"), ("c25-ms-vllm011", "vLLM; five days later on\nby default in llama.cpp"), ("vllm-m28", "Disk tiers in vLLM")],
                "Source: data/milestones.csv: arXiv first version and tagged code, 2023 to 2026.")


if __name__ == "__main__":
    before_after(); animation(); timeline(); crossover(); agents(); evidence(); two_races(); capacity(); adoption()
