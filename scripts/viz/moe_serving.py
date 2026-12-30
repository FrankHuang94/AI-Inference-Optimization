"""Pictures for card 2.9, serving mixture-of-experts models."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import palette as C
import chartkit as K
import card_charts as CC
from card_trees import tree
from svgkit import SVG
from timeline import column_timeline

sys.path.insert(0, str(K.ROOT / "scripts/calc"))
import expert_reading as T


def before_after():
    s = SVG(960, 440, "Experts copied on every chip, and experts spread over all chips",
            "Before: four chips each hold all eight experts, so each copy works on one token at a time. After: each chip holds two experts, tokens travel to their expert, and each expert works on four tokens at once.")
    s.heading("Spread the experts, and each one gets a full plate", "Four chips, eight experts, 32 tokens. Dots are the tokens that one expert works on at once")
    for row, (y, head, sub) in enumerate([(88, "Before: every chip holds all eight experts", "Each copy works on one token at a time. Most of the chip's speed is wasted."), (262, "After: each chip holds two experts", "Tokens travel to their expert. Each expert works on four tokens at once, and memory holds one copy instead of four.")]):
        s.text(28, y, head, 14, bold=True); s.text(28, y + 19, sub, 12.5, C.INK2)
        for c in range(4):
            x = 28 + c * 231
            s.rect(x, y + 32, 211, 92, C.PANEL); s.text(x + 10, y + 50, f"chip {c + 1}", 12, C.INK2)
            ids = range(8) if row == 0 else (2 * c, 2 * c + 1)
            for k, e in enumerate(ids):
                w = 22 if row == 0 else 88; ex = x + 9 + k * (24.5 if row == 0 else 98)
                s.rect(ex, y + 60, w, 54, C.TINT[C.COMPUTE], C.COMPUTE, 1.3, 5); s.text(ex + w / 2, y + 76, f"{e + 1}" if row == 0 else f"expert {e + 1}", 11.5 if row == 0 else 12, bold=True, anchor="middle")
                for d in range(1 if row == 0 else 4):
                    s.circle(ex + (w / 2 if row == 0 else 17 + d * 18), y + 98, 5.5, C.MEMORY)
    for c in range(3):
        s.line(28 + c * 231 + 212, 262 + 78, 28 + (c + 1) * 231 - 2, 262 + 78, C.NETWORK, 2.2)
    s.legend([(C.COMPUTE, "expert"), (C.MEMORY, "token waiting for it"), (C.NETWORK, "fast link that carries tokens")], 28, 412)
    s.source("Source: schematic, this repo, after the serving design of DeepSeek (March 2025). Real models use 4 to 16 experts for each token.")
    s.save("svg/moe-before-after.svg")


def animation():
    s = SVG(960, 420, "One busy expert holds up everyone, and a second copy fixes it",
            "Four chips hold two experts each. First the work is even. Then the topic of the traffic changes and expert 3 gets most tokens, so all chips wait for one. A copy of expert 3 is placed on the least busy chip and the work is even again.")
    s.heading("The slowest expert sets the pace, so popular experts get copies", "Bar height: tokens for each chip in one step. All chips must finish before the next step can start")
    names = [["1", "2"], ["3", "4"], ["5", "6"], ["7", "8"]]
    F = [([[4, 4], [4, 4], [4, 4], [4, 4]], names, "Even traffic. Every chip has 8 tokens, and all finish together."),
         ([[2, 3], [13, 2], [3, 4], [3, 2]], names, "Many users now ask about code, and expert 3 is the one that knows it."),
         ([[2, 3], [13, 2], [3, 4], [3, 2]], names, "Chip 2 needs 15 units of time. The other three wait for it."),
         ([[2, 3], [13, 2], [3, 4], [3, 2]], [["1", "2"], ["3", "4"], ["5", "6"], ["7", "8", "3 (copy)"]], "The balancer copies expert 3 to the least busy chip, in spare memory."),
         ([[2, 3], [6, 2], [3, 4], [3, 2, 7]], [["1", "2"], ["3", "4"], ["5", "6"], ["7", "8", "3 (copy)"]], "The two copies share the work. The step now takes 12 units, not 15.")]

    def draw(i):
        load, lab, msg = F[i]; top = max(map(sum, load))
        for c in range(4):
            x = 60 + c * 220; y = 318; s.line(x - 8, 319, x + 168, 319, C.INK2, 1.2)
            for k, n in enumerate(load[c]):
                hot = lab[c][k].startswith("3") and n > 5
                s.rect(x, y - n * 14 + 1, 160, n * 14 - 2, C.COMPUTE if hot else C.TINT[C.COMPUTE], C.COMPUTE, 1.2, 3)
                if n * 14 > 20:
                    s.text(x + 80, y - n * 7 + 5, f"expert {lab[c][k]}: {n}", 12, "#ffffff" if hot else C.INK, True, "middle")
                y -= n * 14
            if i in (2, 3, 4) and top - sum(load[c]) > 0:
                g = (top - sum(load[c])) * 14; s.rect(x, y - g + 1, 160, g - 2, "none", C.WAIT, 1.4, 3, "5 4")
                if g > 20:
                    s.text(x + 80, y - g / 2 + 5, "waiting", 12, C.INK2, anchor="middle")
            if i == 3 and c == 3:
                s.text(x + 80, 96, "+ copy of expert 3", 12.5, C.INK, True, "middle")
            s.text(x + 80, 337, f"chip {c + 1}", 12.5, C.INK2, anchor="middle")
        s.rect(28, 350, 904, 34, C.PANEL); s.text(42, 372, msg, 14)
    s.frames(draw, len(F), 2.2)
    s.source("Source: schematic of expert load balancing (EPLB) as published by DeepSeek, February 2025. Token counts are illustrative.")
    s.save("anim/moe-balance.svg")


def timeline():
    P, E, X = C.COMPUTE, C.GOOD, C.GOOD
    column_timeline("svg/moe-timeline.svg", "The idea is from 2017. Serving it well took eight more years", "Blue: paper. Green: software or live service.",
                    "Timeline of mixture-of-experts serving from 2013 to December 2026.",
                    [("c29-eigen13", "Stacked layers of experts", P), ("c29-shazeer17", "Google pools tokens for each expert", P), ("h-gshard20", "GShard: experts at scale", P), ("c29-dsmoe22", "DeepSpeed-MoE: first serving system", P), ("c29-lina22", "Lina copies the busy experts", P),
                     ("h-mixtral23", "Mixtral, a popular open model", X), ("c29-ktrans24", "KTransformers: experts at home", E), ("c29-dsv3-plan24", "DeepSeek V3: spare copies, live", X), ("c29-deepep25", "DeepEP, open code for the transfer", E), ("c29-vllm-ep25", "vLLM spreads experts", E),
                     ("c29-sgl-eplb25", "SGLang balances experts", E), ("c29-megamoe26", "Transfer and math in one program", E), ("c29-deepinfer-ep64", "DeepSeek shows writing over 64 chips", E), ("c29-paged26", "SGLang pages experts for one chip", E), ("c29-adaptive-eplb26", "NVIDIA balances while writing", E)],
                    "Source: data/milestones.csv: papers and tagged code, 2013 to 2026.")


def family():
    tree("svg/moe-family-tree.svg", "Four ways to serve experts, and two of them now work together", "Each row is one idea. The last box says where it stands in December 2026",
         "Four branches. Split every expert over all chips: still best for few users. Spread whole experts: standard for many users. Copy busy experts: common on wide groups. Keep experts in ordinary memory: for one user.",
         [("Split each expert", [("2018", "Split every layer"), ("Dec 2026", "DualCol")], "wait", "standard for few users"),
          ("Spread the experts", [("Jan 2017", "Pooled tokens"), ("Jan 2022", "DeepSpeed MoE"), ("Feb 2025", "DeepEP"), ("April 2026", "One program")], "good", "standard for many users"),
          ("Copy busy ones", [("Oct 2022", "Lina"), ("Dec 2024", "DeepSeek V3"), ("July 2025", "In vLLM"), ("Dec 2026", "While writing")], "good", "needed on wide groups"),
          ("Ordinary memory", [("Feb 2024", "Fiddler"), ("July 2024", "KTransformers"), ("Oct 2026", "Paged Experts")], "new", "for one user at home")],
         "Source: papers and tagged code in data/milestones.csv and data/framework_features.csv, rows c29.")


def pool():
    import numpy as np
    x = np.array([1, 4, 16, 64, 256, 1024, 4096, 16384]); y = np.array([T.mb_per_token(v) for v in x])
    fig, ax = K.figure("The more tokens share a step, the less each one costs to fetch", "Megabytes of experts fetched for each token. DeepSeek V4.1 Flash, if all experts are equally popular", h=4.4, left=.1, bottom=.19)
    ax.plot(x, y, color=C.MEMORY, marker="o", ms=8, mec="white")
    for v, dx, ha in ((1, 1.25, "left"), (256, 1.25, "left"), (16384, .8, "right")):
        ax.text(v * dx, T.mb_per_token(v) * (1.12 if v != 16384 else .72), f"{T.mb_per_token(v):,.0f} MB", fontweight="bold", ha=ha, va="bottom" if v != 16384 else "top")
    ax.set_xscale("log", base=4); ax.set_yscale("log"); ax.set_xticks(x, [f"{v:,}" for v in x]); ax.set_ylim(8, 9000); ax.set_yticks([10, 100, 1000], ["10", "100", "1,000"]); ax.minorticks_off(); ax.set_xlabel("Tokens that pass through the experts in one step")
    K.save(fig, "charts/moe-pool.svg", "Source: scripts/calc/expert_reading.py, December 2026, a model from the shape in config.json. Real traffic is less even and needs fewer experts at small sizes.", "Megabytes of experts fetched per token against tokens in a step", "; ".join(f"{v:,} tokens: {T.mb_per_token(v):,.0f} MB each" for v in x))


def worked():
    m = T.measured(); fig, ax = K.figure("Spreading wider cuts the fetching, and nothing else", "Milliseconds for one step, by chips in the group. 64 requests on each chip", h=4.6, left=.14, bottom=.12, top=.74, right=.96); say = []
    for k, (g, (n, e, step, out)) in enumerate(reversed(m.items())):
        f = n * T.ONE_SLOT_MS; x = 0
        for v, c, ink in ((f, C.MEMORY, "white"), (e - f, C.COMPUTE, "white"), (step - e, C.WAIT, "white")):
            ax.barh(k, v, left=x, height=.6, color=c, edgecolor="white", lw=1.5)
            if v > 1.1: ax.text(x + v / 2, k, f"{v:.1f}", ha="center", va="center", color=ink, fontweight="bold")
            x += v
        ax.text(x + .25, k, f"{step:.1f} ms", va="center", fontweight="bold"); say.append(f"{g} chips: fetching {f:.1f}, other expert work {e - f:.1f}, rest {step - e:.1f} ms")
    ax.set_yticks(range(4), [f"{g} chips" for g in reversed(m)]); ax.set_xlim(0, 27); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.MEMORY, "fetching experts (our sum)"), (C.COMPUTE, "rest of the expert layers"), (C.WAIT, "rest of the model and waiting"))], loc="upper left", bbox_to_anchor=(.02, .84), ncols=3, fontsize=10)
    K.save(fig, "charts/moe-worked.svg", "Source: vLLM, 23 October 2026, GB200, grade D: engine version not stated. Split of the expert time: scripts/calc/expert_reading.py.", "Time of one step by group size", "; ".join(reversed(say)))


def layouts():
    P = {k: {int(r["concurrency"]): float(r["output_tps_per_gpu"]) for r in K.rows("curves.csv") if r["curve_id"] == f"c29-cv-h200-{k}-none"} for k in ("tp", "ep")}
    x = sorted(P["tp"]); y = [P["ep"][v] / P["tp"][v] for v in x]
    y = [K.bench(f"c29-bm-ix-h200-none-{v}", "gain_x") if v in (1, 32, 64, 128, 256) else q for v, q in zip(x, y)]      # from unrounded results where we have them
    fig, ax = K.figure("With few users, spreading experts halves the output. With many, it wins a little", "Output of spread experts against split experts. DeepSeek V4 Pro on the same eight H200", h=4.3, left=.09, bottom=.19)
    ax.bar(range(len(x)), y, width=.62, color=[C.GOOD if v >= 1 else C.BAD for v in y])
    for i, v in enumerate(y): ax.text(i, v + (.03 if v != .99 else .05), f"{v:.2f}×", ha="center", fontweight="bold")
    ax.axhline(1, color=C.INK2, lw=1.3, ls=(0, (6, 4)), zorder=0); ax.set_xticks(range(len(x)), x); ax.set_ylim(0, 1.35); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.set_xlabel("Users at once")
    K.save(fig, "charts/moe-layouts.svg", "Source: InferenceX, 14 July 2026, vLLM 0.25.1, 8-bit, 1,024 tokens in and out, grade A. Points in data/curves.csv, c29-cv-h200.", "Spread experts against split experts by users", "; ".join(f"{a} users: {b:.2f} times" for a, b in zip(x, y)))


def balance():
    g = [8, 16, 32, 64]; b = [K.bench(f"c29-bm-load-plain-{v}") for v in g]
    fig, ax = K.figure("The wider the group, the more one busy chip holds up the rest", "Work of the busiest chip, where 1 is the average. DeepSeek V4.1 Flash, agent benchmark with artificial text", h=4.2, left=.06, bottom=.19, right=.96, top=.76)
    ax.bar(range(4), b, width=.5, color=C.BAD)
    for i, (n, v) in enumerate(zip(g, b)):
        ax.text(i, v + .12, f"{v:.1f}", ha="center", fontweight="bold")
    ax.axhline(1, color=C.GOOD, lw=2.5);
    ax.text(3.45, 1.14, "1.0", ha="right", fontweight="bold")
    ax.set_xticks(range(4), [f"{v} chips" for v in g]); ax.set_ylim(0, 7); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=C.BAD, label="experts in their original order"), K.plt.Line2D([], [], color=C.GOOD, lw=2.5, label="placed by past load, with one spare copy on each chip")], loc="upper left", bbox_to_anchor=(.02, .85), ncols=2, fontsize=10)
    K.save(fig, "charts/moe-load.svg", "Source: our sums from the expert counts in vLLM 0.36.0, 31 minutes of InferenceX's AgentX, December 2026. The plan saw the same traffic: a best case.", "Load of the busiest chip by group size", "; ".join(f"{n} chips: {v} without copies" for n, v in zip(g, b)) + "; about 1.0 with one spare expert on each chip")


def evidence():
    CC.evidence("charts/moe-evidence.svg", "Large gains on wide groups. Losses where the load or the network is wrong", "Output against the alternative named on the left. Letter is the evidence grade.",
                [("", [("c29-bm-pplx-ep16-80", "16 chips against 8, one rack (Perplexity)"), ("c29-bm-deepinfer-ep64-200", "64 against 8, 200 tokens/s (DeepSeek)"), ("c29-bm-deepinfer-ep64-105", "64 against 8, 105 tokens/s (DeepSeek)"), ("c29-bm-ix-h200-none-256", "Spread against split, 256 users"), ("c29-bm-ix-h200-none-1", "Spread against split, 1 user"), ("c29-bm-pplx-h200-ep16", "16 against 8, two servers, 55 tokens/s")]),
                 ("", [("c29-bm-lmsys-eplb-decode", "Balancer on, 72 chips (SGLang)"), ("c29-bm-vllm-eplb-dep32-72", "Balancer on, 32 chips (vLLM)"), ("c29-bm-ascend-eplb", "Balancer on, 8 chips (Huawei)"), ("c29-bm-alcor-eplb", "Balancer on, 16 chips (Baidu)")])],
                "Source: data/benchmarks.csv, 2025 and 2026. Loads differ; conditions are in the table on the page.", left=.36, log=True)


def case():
    pts = {k: sorted((float(r["speed_per_user_tps"]), float(r["output_tps_per_gpu"])) for r in K.rows("curves.csv") if r["curve_id"] == f"c29-cv-pplx-gb200-ep{k}") for k in (4, 8, 16)}
    fig, ax = K.figure("At high speed, sixteen chips do what eight cannot", "Output of one chip against the speed that each user gets. Perplexity, Qwen3 235B on GB200", h=4.6, left=.1, bottom=.16, right=.86); say = []
    for (k, p), c in zip(pts.items(), ("#a9cdf5", C.COMPUTE, "#0b4a94")):
        ax.plot([q[0] for q in p], [q[1] for q in p], color=c, marker="o", ms=7, mec="white"); ax.text(p[2][0] - 1.5 if k != 16 else p[2][0] + 1.5, p[2][1], f"{k} chips", va="center", ha="right" if k != 16 else "left", fontweight="bold"); say.append(f"{k} chips: " + ", ".join(f"{b:,.0f} at {a:.0f}" for a, b in p))
    ax.axvline(80, color=C.INK2, lw=1.2, ls=(0, (5, 4))); ax.text(81, ax.get_ylim()[1] * .96, "80 tokens/s for each user", fontsize=10.5, va="top"); ax.set_xlabel("Tokens a second for each user"); ax.set_ylabel("Tokens a second per chip"); ax.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}"); ax.set_ylim(0, None)
    K.save(fig, "charts/moe-case.svg", "Source: Perplexity, 12 May 2026, read from its chart, grade D: load and lengths not stated.", "Output per chip against speed per user, by group size", "; ".join(say))


def together():
    b = lambda i: K.bench(i, "gain_x"); lay, spec, both = b("c29-bm-ix-h200-none-256"), b("c29-bm-ix-combine-spec-tp"), K.bench("c29-bm-ix-combine-spec-ep") / (K.bench("c29-bm-ix-combine-spec-tp") / b("c29-bm-ix-combine-spec-tp"))
    it = [("Spread\nexperts", lay, C.COMPUTE), ("Guessing\nahead", spec, C.BAD), ("Multiplied", lay * spec, "none"), ("Both,\nmeasured", both, C.GOOD)]
    fig, ax = K.figure("At a full server, guessing hurts a split model and helps a spread one", "Output against split experts without guessing. DeepSeek V4 Pro, eight H200, 256 users", h=4.1, left=.08, bottom=.2, right=.96)
    for i, (n, v, c) in enumerate(it):
        ax.bar(i, v, width=.58, color=c if c != "none" else "white", edgecolor=C.WAIT if c == "none" else "none", ls=(0, (4, 3)) if c == "none" else "-", lw=1.5); ax.text(i, v + .04, f"{v:.2f}×", ha="center", fontweight="bold")
    ax.axhline(1, color=C.INK2, lw=1.3, ls=(0, (6, 4))); ax.set_xticks(range(4), [q[0] for q in it]); ax.set_ylim(0, 1.75); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/moe-together.svg", "Source: InferenceX, 14 July 2026, vLLM 0.25.1, 1,024 tokens in and out, grade A.", "Spread experts and speculation, alone and together", "; ".join(f"{n.replace(chr(10), ' ')}: {v:.2f} times" for n, v, _ in it))


def adoption():
    CC.adoption("charts/moe-adoption.svg", "Open code in ten weeks. vLLM and SGLang took three years", "Months after DeepSpeed-MoE, 14 January 2022",
                [("c29-dsmoe22", "Paper"), ("c29-ds061", "Open code,\nDeepSpeed"), ("c29-lina22", "Copies of\nbusy experts"), ("c29-trt071", "TensorRT-\nLLM"), ("c29-deepep25", "DeepEP"), ("c29-megamoe26", "One\nprogram"), ("c29-adaptive-eplb26", "Balanced\nwhile writing")], "Source: data/milestones.csv: papers and tagged code, 2022 to 2026.")


if __name__ == "__main__":
    before_after(); animation(); timeline(); family(); pool(); worked(); layouts(); balance(); evidence(); case(); together(); adoption()
