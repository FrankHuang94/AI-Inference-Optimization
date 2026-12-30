"""Pictures for technique card 2.2. Data: models.csv, benchmarks.csv, milestones.csv."""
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


def before_after():
    s = SVG(960, 392, "Four ways to store what attention needs",
            "Eight reading heads. In the original design each head has its own notes. In grouped-query attention four heads share one set. In multi-query attention all eight share one. In latent attention one small compressed note is stored, and the unpacking is folded into each question.")
    s.heading("Fewer notes for the same number of readers", "One layer, one token. Blue: heads that look things up. Aqua: notes kept in memory.")
    cols = [("Every head keeps its own", "original design, 2017", 8), ("Groups share", "grouped-query, 2023", 2), ("All share one", "multi-query, 2019", 1), ("One compressed note", "latent, 2024", 0)]
    for i, (t, sub, g) in enumerate(cols):
        x = 28 + i * 231; w = 211
        s.rect(x, 80, w, 246, C.PANEL); s.text(x + w / 2, 104, t, 14, bold=True, anchor="middle"); s.text(x + w / 2, 122, sub, 12, C.INK2, anchor="middle")
        hx = [x + 22 + j * 24 for j in range(8)]
        for h in hx:
            s.circle(h, 156, 9, C.COMPUTE)
        if g:
            for j, h in enumerate(hx):
                k = j * g // 8; nx = x + 22 + (k + .5) * (168 / g) + (12 - 84 / g if g == 8 else -12 + 12)
                nx = hx[j] if g == 8 else x + 22 + 168 * (k + .5) / g
                s.line(h, 167, nx, 214, C.WAIT, 1.2)
            for k in range(g):
                nx = hx[k] if g == 8 else x + 22 + 168 * (k + .5) / g
                bw = 18 if g == 8 else 30
                s.rect(nx - bw / 2, 216, bw, 42, C.MEMORY, r=3)
        else:
            for h in hx:
                s.line(h, 167, h, 184, C.WAIT, 1.2)
            s.rect(x + 14, 186, w - 28, 24, "#ffffff", C.COMPUTE, 1.4, 4, "4 3"); s.text(x + w / 2, 203, "unpacking folded into the question", 10.8, C.INK2, anchor="middle")
            s.line(x + w / 2, 228, x + w / 2, 213, C.COMPUTE, 1.5, arrow=True); s.rect(x + w / 2 - 21, 232, 42, 26, C.MEMORY, r=3)
        s.text(x + w / 2, 284, ["8 notes", "2 notes", "1 note", "1 small note"][i], 14.5, bold=True, anchor="middle")
        s.text(x + w / 2, 306, ["largest cache", "every new model in 2023", "small, some quality lost", "costs extra arithmetic"][i], 12, C.INK2, anchor="middle")
    s.text(28, 352, "Real models have more heads and dozens of layers. The ratio is what matters.", 13, C.INK2)
    s.source("Source: schematic after arXiv 1911.02150 (2019), 2305.13245 (2023) and 2405.04434 (2024).")
    s.save("svg/attn-before-after.svg")


def animation():
    rows = [("Llama 3.1 70B", "llama-3.1-70b", "groups of 8 heads share, 2024"), ("DeepSeek-V3", "deepseek-v3", "compressed notes, 2024"), ("DeepSeek V4.1 Flash", "deepseek-v4.1-flash", "compressed, in 4 of 40 layers, 2026")]
    s = SVG(960, 330, "The cache of three models as a conversation grows",
            "A conversation grows from 10,000 to 100,000 tokens. " + " ".join(f"{n} ends at {kv(m) * 1e5 / 1e9:.2g} gigabytes." for n, m, _ in rows))
    s.heading("The same conversation, three designs", "Memory for one user's notes as the conversation grows to 100,000 tokens. Computed from published configuration files.")
    x0, W, top = 262, 560, 35.0

    def draw(i):
        t = 10_000 * (i + 1)
        s.text(28, 98, f"{t:,} tokens", 18, bold=True)
        for j, (n, m, sub) in enumerate(rows):
            y = 122 + j * 52; gb = kv(m) * t / 1e9
            s.text(28, y + 15, n, 14, bold=True); s.text(28, y + 32, sub, 11.5, C.INK2)
            s.rect(x0, y, W, 30, C.PANEL, r=4); s.rect(x0, y, max(2, W * gb / top), 30, C.MEMORY, r=4)
            s.text(x0 + max(2, W * gb / top) + 10, y + 20, f"{gb:.1f} GB" if gb >= 1 else f"{gb * 1000:.0f} MB", 14, bold=True)
    s.frames(draw, 10, .9)
    s.source("Source: data/models.csv, December 2026. Each maker's own number format: 16-bit for Llama and DeepSeek-V3, 4-bit for V4.1 Flash.")
    s.save("anim/attention-cache-growth.svg")


D = K.rows("attention_designs.csv")
Q = {r["test_id"]: r for r in K.rows("attention_quality.csv")}


def timeline():
    P, E, X, O = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/attn-timeline.svg", "A few early ideas, then a new design every few months", "Blue: paper. Green: open model or engine. Red: a retreat. Orange: a price.",
                    "Timeline of efficient attention from 2019 to December 2026.",
                    [("c22-ms-sparse19", "OpenAI: look at a chosen part of the past", P), ("h-mqa19", "Google: all heads share one set of notes", P), ("c22-ms-linear20", "Linear attention: a memory of fixed size", P), ("h-gqa23", "Google: groups of heads share", P), ("h-llama2-23", "Llama 2 makes shared notes normal", E),
                     ("h-mla24", "DeepSeek-V2: one compressed note", E), ("c22-ms-minimax01", "MiniMax ships linear attention at full size", E), ("c22-ms-nsa25", "DeepSeek and Moonshot: learn what to look at", P), ("h-dsa25", "DeepSeek's sparse attention, and a price cut", O), ("c22-ms-m2-full25", "MiniMax goes back to full attention", X),
                     ("c22-ms-dsv4-26", "DeepSeek V4: one entry for 4 or 128 tokens", E), ("c22-ms-msa26", "MiniMax returns to sparse attention", E), ("h-kimik3-26", "Kimi K3: three linear layers in four", E), ("c22-ms-dsv41-26", "DeepSeek V4.1: 890 bytes a token", O), ("c22-ms-qwen4-26", "Qwen4: linear layers plus selection", E)],
                    "Source: data/milestones.csv; papers, model releases and price pages, 2019 to 2026.")


def family():
    s = SVG(960, 420, "Four ways to spend less on attention", "Four branches: smaller entries, fewer entries, fewer layers that keep notes, and reading only a chosen part. The first three shrink storage, the last shrinks reading.")
    s.heading("Three branches store less. The fourth reads less", "Read each column downward in time. Leading models of 2026 combine two or three.")
    cols = [("Smaller notes", C.MEMORY, [("Share among heads", "2019, 2023: MQA, GQA"), ("Compress each note", "2024: DeepSeek-V2 (MLA)"), ("Wider single head", "2026: Mistral 5, MiniMax M4")]),
            ("Fewer notes", C.MEMORY, [("Keep a recent window", "2020: Longformer"), ("One note for 4 or 128 tokens", "April 2026: DeepSeek V4"), ("One note for 1 or 2 tokens", "Sept 2026: V4.1, in 4 layers")]),
            ("Fewer layers with notes", C.MEMORY, [("Share across layers", "2024: YOCO, CLA"), ("Mostly linear layers", "2025: Qwen3-Next, Kimi Linear"), ("Three in four", "2026: Kimi K3, Qwen4")]),
            ("Read only a part", C.COMPUTE, [("Fixed patterns", "2019: Sparse Transformers"), ("Learned in training", "2025: NSA, MoBA"), ("Learned selection", "2025: DSA; now in 14 of 20")])]
    for i, (t, c, items) in enumerate(cols):
        x = 28 + i * 231; s.rect(x, 78, 211, 36, c, r=8); s.text(x + 105, 101, t, 13.5, "#ffffff", True, "middle")
        for j, (a, b) in enumerate(items):
            s.box(x, 130 + j * 84, 211, 66, a, b, c, size=13.5, body_size=12)
            if j:
                s.line(x + 105, 130 + j * 84 - 17, x + 105, 130 + j * 84 - 1, arrow=True)
    s.source("Source: papers and model configuration files, 2019 to 2026, in data/milestones.csv and data/attention_designs.csv.")
    s.save("svg/attn-family-tree.svg")


def insight():
    ids = [("MMLU", "c22-q-v2-mla-mmlu"), ("BBH", "c22-q-v2-mla-bbh"), ("C-Eval", "c22-q-v2-mla-ceval"), ("CMMLU", "c22-q-v2-mla-cmmlu")]
    fig, ax = K.figure("With 4% of the notes, the model scored higher on all four tests", "Test scores of two models trained alike. The second also has slightly fewer active weights", h=4.3, left=.08, bottom=.15, right=.96, top=.76)
    for i, (n, k) in enumerate(ids):
        a, b = float(Q[k]["score_baseline"]), float(Q[k]["score_design"])
        ax.bar(i - .2, a, width=.37, color=C.WAIT); ax.bar(i + .2, b, width=.37, color=C.MEMORY); ax.text(i - .2, a + 1, f"{a:g}", ha="center", fontsize=10.5); ax.text(i + .2, b + 1, f"{b:g}", ha="center", fontsize=10.5, fontweight="bold")
    ax.set_xticks(range(4), [q[0] for q in ids]); ax.set_ylim(0, 73); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.WAIT, "Every head keeps its own: 860,200 numbers a token"), (C.MEMORY, "One compressed note: 34,600"))], loc="upper left", bbox_to_anchor=(.02, .855), ncols=2, fontsize=10)
    K.save(fig, "charts/attn-insight.svg", "Source: DeepSeek-V2 (arXiv 2405.04434, May 2024), table 9, grade C: the maker's own test of two models with about 250 billion weights.", "Scores with full and latent attention", "; ".join(f"{n}: {Q[k]['score_baseline']} full, {Q[k]['score_design']} latent" for n, k in ids))


def worked():
    old = 95 * 2 * 8 * 128 * 2; mid = 60 * 576 * 2; new = 60 * 576 * .75
    fig, ax = K.figure("The famous 93% is two savings, not one", "Bytes of notes for each token", h=3.5, left=.3, bottom=.17, right=.94, top=.76)
    for i, (n, v, c, t) in enumerate([("DeepSeek-V2, stored in 6 bits", new, C.MEMORY, f"{new:,.0f}   93.3% less"), ("DeepSeek-V2, if stored in 16 bits", mid, C.MEMORY, f"{mid:,.0f}   82.2% less"), ("DeepSeek 67B, the model before", old, C.WAIT, f"{old:,}")]):
        ax.barh(i, v, height=.56, color=c); ax.text(v + 5000, i, t, va="center", fontweight="bold", fontsize=10.5)
    ax.set_yticks(range(3), ["DeepSeek-V2, stored in 6 bits", "DeepSeek-V2, if stored in 16 bits", "DeepSeek 67B, the model before"]); ax.set_xlim(0, 450000); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/attn-worked.svg", "Source: computed from both models' published settings; the paper (arXiv 2405.04434, May 2024) gives 93.3% and does not show the split.", "Where the 93.3 percent comes from", f"Old model {old:,} bytes; new design in 16 bits {mid:,.0f}, 82.2% less; in 6 bits {new:,.0f}, 93.3% less.")


FAM = ["linear layers + few global", "window layers + few global", "learned selection in every layer", "compressed entries"]
NAME = {"linear layers + few global": "Mostly linear layers,\na few full ones", "window layers + few global": "Mostly windows,\na few full layers", "learned selection in every layer": "Learned selection\nin every layer", "compressed entries": "Compressed notes\n(DeepSeek V4, V4.1)"}


def count():
    top = [r for r in D if r["rank"]]
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.3), sharey=True); fig.subplots_adjust(top=.7, bottom=.15, left=.21, right=.95, wspace=.12)
    fig.text(.03, 1 - .32 / 4.3, "None of the 20 most used open models keeps plain full attention throughout", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 4.3, "Models by attention design, and the tokens they handled in one week", fontsize=10.5, color=C.INK2, va="center")
    n = [sum(r["family"] == f for r in top) for f in FAM]; w = [sum(float(r["weekly_tokens_trillion"]) for r in top if r["family"] == f) for f in FAM]
    for ax, t, v, c, u in ((axs[0], "Models", n, C.COMPUTE, ""), (axs[1], "Trillions of tokens in the week", w, C.MEMORY, "")):
        ax.set_title(t, loc="left", fontsize=11, fontweight="bold")
        for i, x in enumerate(v[::-1]):
            ax.barh(i, x, height=.58, color=c); ax.text(x + max(v) * .03, i, f"{x:.0f}", va="center", fontweight="bold", fontsize=10.5)
        ax.set_xlim(0, max(v) * 1.2); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    axs[0].set_yticks(range(4), [NAME[f] for f in FAM[::-1]])
    K.save(fig, "charts/attn-count.svg", "Source: OpenRouter ranking, week to 29 December 2026, and each model's configuration file; data/attention_designs.csv. One marketplace, and one model, V4.1 Flash, holds more than half of the tokens.", "Attention designs of the 20 most used open models", "; ".join(f"{NAME[f].replace(chr(10), ' ')}: {a} models, {b:.0f} trillion tokens" for f, a, b in zip(FAM, n, w)))


def decline():
    it = [("2023", "2023"), ("2024", "2024"), ("2025\nfirst half", "2025a"), ("2025\nsecond half", "2025b"), ("2026\nfirst half", "2026a"), ("2026\nsecond half", "2026b")]; v = [K.bench("c22-bm-epoch-" + k) for _, k in it]
    fig, ax = K.figure("Shared heads with full attention went from every model to none in three years", "Share of new open models whose every layer uses grouped-query or multi-head attention over the full text", h=4.1, left=.08, bottom=.19, right=.96)
    for i, x in enumerate(v):
        ax.bar(i, x, width=.6, color=C.COMPUTE); ax.text(i, x + 2, f"{x:.0f}%", ha="center", fontweight="bold"); ax.text(i, x + 11, CC.bench("c22-bm-epoch-" + it[i][1])["notes"].split(" models")[0], ha="center", fontsize=10, color=C.INK2)
    ax.set_xticks(range(6), [n for n, _ in it]); ax.set_ylim(0, 122); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/attn-decline.svg", "Source: our count from Epoch AI's data on 79 open models (CC BY), 10 December 2026; rows c22-bm-epoch in data/benchmarks.csv.", "Share of open models with classic attention in every layer", "; ".join(f"{n.replace(chr(10), ' ')}: {x:.0f}%" for (n, _), x in zip(it, v)))


def quality():
    ids = [("Learned selection, finding facts", "c22-q-glm5-squa"), ("Linear hybrid, average of eight", "c22-q-kl-average-of-eight"), ("Learned blocks, long-text test", "c22-q-msa-ruler"), ("Learned blocks, multi-step questions", "c22-q-msa-ruler-qa"), ("Learned selection, two-step questions", "c22-q-glm5-hotp"), ("Windows in every second layer", "c22-q-glm9-4493")]
    v = [(n, float(Q[k]["score_design"]) - float(Q[k]["score_baseline"])) for n, k in ids]
    fig, ax = K.figure("Long-text scores hold on average and slip on multi-step questions", "Points gained or lost against full attention, in matched pairs of models. Texts of 128,000 tokens", h=4.2, left=.37, bottom=.12, right=.95)
    for i, (n, x) in enumerate(v[::-1]):
        ax.barh(i, x, height=.58, color=C.GOOD if x > .5 else C.BAD if x < -.5 else C.WAIT); ax.text(x + (.6 if x >= 0 else -.6), i, f"{x:+.1f}".replace("-", "−"), va="center", ha="left" if x >= 0 else "right", fontweight="bold", fontsize=10.5)
    ax.axvline(0, color=C.INK2, lw=1.4); ax.set_yticks(range(len(v)), [q[0] for q in v[::-1]]); ax.set_xlim(-36, 13); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/attn-quality.svg", "Source: data/attention_quality.csv, papers of 2025 and 2026, grade C. All tests are by the makers of the models.", "Quality change by design", "; ".join(f"{n}: {x:+.1f} points" for n, x in v))


def storage():
    pick = ["Llama 3.1 70B (2024)", "MiniMax M3.1 Flash", "GLM-5.4", "Gemma 4 31B", "Kimi K3.1 Pro", "Qwen4-35B-A3B", "Mistral 5 Flash Preview", "DeepSeek V4.1 Flash"]; R = {r["model"]: r for r in D}
    CC.hbars("charts/attn-storage.svg", "Models that read little may still store a lot", "Numbers stored for each token of text, whatever the number format", [(m.replace(" Preview", ""), float(R[m]["numbers_per_token"]), C.WAIT if "Llama" in m else C.MEMORY) for m in pick],
             "Source: computed from configuration files, December 2026; data/attention_designs.csv. MiniMax and GLM both read only a chosen part of the text.", fmt="{:,.0f}", left=.24)


def case():
    P = {r["price_id"]: r for r in K.rows("prices.csv")}; it = [("Sept 2025\nV3.1", "v31", "c22-pr-v31"), ("Sept 2025\nV3.2-Exp", "v32", "c22-pr-v32"), ("April 2026\nV4 Flash", "v4f", "c22-pr-v4f"), ("Sept 2026\nV4.1 Flash", "v41", "c22-pr-v41-peak")]
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.3)); fig.subplots_adjust(top=.7, bottom=.22, left=.05, right=.97, wspace=.14)
    fig.text(.03, 1 - .32 / 4.3, "The notes shrank 79 times, and the price of reused text about 12 times", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 4.3, "DeepSeek's four designs in twelve months. Each mark on the left is ten times the last", fontsize=10.5, color=C.INK2, va="center")
    a, b = [K.bench("c22-bm-dscache-" + k) for _, k, _ in it], [float(P[p]["cached_input_usd_per_mtok"]) for *_, p in it]
    ax = axs[0]; ax.set_title("Bytes of notes for each token", loc="left", fontsize=11, fontweight="bold")
    for i, x in enumerate(a):
        ax.bar(i, x, width=.6, color=C.MEMORY); ax.text(i, x * 1.15, f"{x:,.0f}", ha="center", fontweight="bold", fontsize=10.5)
    ax.set_yscale("log"); ax.set_ylim(300, 200000); ax.set_yticks([1000, 10000, 100000], ["", "", ""]); ax.minorticks_off(); ax.set_xticks(range(4), [q[0] for q in it])
    ax = axs[1]; ax.set_title("Dollars for a million reused tokens", loc="left", fontsize=11, fontweight="bold")
    for i, x in enumerate(b):
        ax.bar(i, x, width=.6, color=C.MONEY); ax.text(i, x + .0015, f"\\${x:g}", ha="center", fontweight="bold", fontsize=10.5)
    ax.set_yticks([]); ax.set_ylim(0, .083); ax.grid(False); ax.spines["left"].set_visible(False); ax.set_xticks(range(4), [q[0] for q in it])
    K.save(fig, "charts/attn-case.svg", "Source: bytes for V3.1 from DeepSeek's hardware paper (arXiv 2505.09343), others from its V4.1 paper (arXiv 2609.19969); prices from DeepSeek's news pages, 2025 and 2026, peak hours for V4.1. Prices are not costs. V4 Flash fell to 0.014 dollars in August 2026.", "Cache size and price of reused input at DeepSeek", "; ".join(f"{n.replace(chr(10), ', ')}: {x:,.0f} bytes, {y:g} dollars" for (n, *_), x, y in zip(it, a, b)))


def adoption():
    m = lambda a, b: (CC.day(b) - CC.day(a)).days / 30.44
    CC.hbars("charts/attn-adoption.svg", "Three of four designs reached a rival's model within about a year", "Months from the first paper to the first large open model by someone else", [("Shared in groups:\nGoogle to Llama 2", m("h-gqa23", "h-llama2-23"), C.GOOD), ("Learned selection:\nDeepSeek to GLM-5", m("c22-ms-nsa25", "c22-ms-glm5-dsa26"), C.GOOD), ("Latent notes:\nDeepSeek to Kimi K2", m("h-mla24", "c22-ms-kimik2-25"), C.GOOD), ("Shared by all heads:\nGoogle to StarCoder", m("h-mqa19", "b01-ms-starcoder23"), C.GOOD)],
             "Source: data/milestones.csv: papers and model releases, 2019 to 2026.", fmt="{:.0f}", left=.25, h=3.9)


if __name__ == "__main__":
    before_after(); animation(); timeline(); family(); insight(); worked(); count(); decline(); quality(); storage(); case(); adoption()
