"""Pictures for technique card 2.7. Data: benchmarks.csv, milestones.csv; formulas from labs/speculative-decoding/lab.py."""
import importlib.util
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import numpy as np
import palette as C
from svgkit import SVG
import chartkit as K
from timeline import column_timeline

_s = importlib.util.spec_from_file_location("lab", K.ROOT / "labs/speculative-decoding/lab.py")
lab = importlib.util.module_from_spec(_s); _s.loader.exec_module(lab)
B = {r["benchmark_id"]: r for r in K.rows("benchmarks.csv")}


def before_after():
    s = SVG(960, 380, "Plain decoding compared with speculative decoding",
            "Before: four passes of the large model give four tokens. After: a small model guesses four tokens, one large-model pass checks them, keeps three and corrects the fourth.")
    s.heading("One expensive pass can yield four tokens instead of one", "Same large model, same four words of output")
    s.text(28, 96, "Before: one pass, one token", 14.5, bold=True)
    for i, w in enumerate(["jumps", "over", "the", "lazy"]):
        x = 28 + i * 226
        s.box(x, 106, 126, 60, "Large model", "reads all its weights", C.COMPUTE, size=13, body_size=11.5)
        s.line(x + 128, 136, x + 146, 136, arrow=True)
        s.rect(x + 148, 118, 60, 36, C.GOOD, r=6); s.text(x + 178, 141, w, 13, "#ffffff", True, "middle")
    s.text(28, 208, "After: guess, check together, keep what matches", 14.5, bold=True)
    s.box(28, 224, 150, 60, "Small draft model", "guesses 4 tokens", C.DRAFT, size=13, body_size=12)
    s.line(180, 254, 198, 254, arrow=True)
    for i, w in enumerate(["jumps", "over", "the", "quick"]):
        s.rect(200 + i * 66, 236, 62, 36, C.TINT[C.DRAFT], C.DRAFT, 1.5, 6); s.text(231 + i * 66, 259, w, 13, bold=True, anchor="middle")
    s.line(466, 254, 484, 254, arrow=True)
    s.box(486, 224, 160, 60, "Large model", "one pass checks all 4", C.COMPUTE, size=13, body_size=12)
    s.line(648, 254, 666, 254, arrow=True)
    for i, (w, m, c) in enumerate([("jumps", "✓", C.GOOD), ("over", "✓", C.GOOD), ("the", "✓", C.GOOD), ("lazy", "✕ quick", C.COMPUTE)]):
        s.rect(668 + i * 66, 236, 62, 36, c, r=6); s.text(699 + i * 66, 259, w, 13, "#ffffff", True, "middle")
        s.text(699 + i * 66, 290, m, 12, C.INK2, anchor="middle")
    s.text(28, 326, "The first miss is replaced by the large model's own choice, so the text is what the large model would have written.", 13.5, C.INK2)
    s.source("Source: schematic of the method in Leviathan et al. (arXiv 2211.17192, 30 November 2022). Words are illustrative.")
    s.save("svg/spec-before-after.svg")


def animation():
    truth = ["jumps", "over", "the", "lazy", "dog", ".", "It", "runs"]
    rounds = [(["jumps", "over", "a", "fence"], 2), (["lazy", "dog", ".", "The"], 3)]
    # frame list: (stage, round, number of guesses shown)
    F = [("start", 0, 0)] + [("guess", 0, i) for i in (1, 2, 3, 4)] + [("check", 0, 4), ("result", 0, 4)] + [("guess", 1, i) for i in (1, 2, 3, 4)] + [("check", 1, 4), ("result", 1, 4), ("end", 1, 4)]
    clock = [0, .06, .12, .18, .24, 1.24, 1.24, 1.30, 1.36, 1.42, 1.48, 2.48, 2.48, 2.48]
    s = SVG(960, 400, "Speculative decoding, step by step",
            "Two rounds. In round one the draft guesses four tokens, the large model keeps two and corrects the third. In round two it keeps three and corrects the fourth. Seven tokens take two large-model passes.")
    s.heading("Two passes of the large model, seven tokens", "The same clock drives both rows. One guess is drawn as 6% of a large-model pass.")
    s.text(28, 98, "Prompt", 13, C.INK2); s.rect(96, 80, 190, 28, C.PANEL, r=6); s.text(191, 99, "The quick brown fox", 13, anchor="middle")
    s.text(28, 142, "Speculative", 14.5, bold=True); s.text(28, 322, "Plain", 14.5, bold=True)

    def tok(x, y, w, fill, color="#ffffff", stroke="none", mark=""):
        s.rect(x, y, 72, 34, fill, stroke, 1.6, 6); s.text(x + 36, y + 22, w, 13.5, color, True, "middle")
        if mark:
            s.text(x + 36, y + 51, mark, 12.5, C.INK2, anchor="middle")

    def draw(i):
        stage, r, g = F[i]
        done = 0
        if stage in ("result", "end"):
            done = 3 if r == 0 else 7
        elif r == 1:
            done = 3
        for j in range(done):
            tok(150 + j * 78, 122, truth[j], C.GOOD)
        guesses, ok = rounds[r]
        if stage in ("guess", "check"):
            for j in range(g):
                tok(150 + j * 78, 190, guesses[j], C.TINT[C.DRAFT], C.INK, C.DRAFT)
        if stage == "result":
            for j in range(4):
                if j < ok:
                    tok(150 + j * 78, 190, guesses[j], C.GOOD, mark="✓ kept")
                elif j == ok:
                    tok(150 + j * 78, 190, guesses[j], C.BAD, mark=f"✕ → {truth[(0 if r == 0 else 3) + ok]}")
                else:
                    tok(150 + j * 78, 190, guesses[j], C.TINT[C.WAIT], C.INK3, C.WAIT, "dropped")
        msg = {"start": "The small model is about to guess.", "guess": f"The small model guesses token {g} of 4. This is cheap.", "check": "The large model checks all four guesses in one pass.",
               "result": ["Two guesses kept, the third corrected, the fourth dropped: 3 tokens from one pass.", "Three guesses kept, the fourth corrected: 4 more tokens from one pass."][r],
               "end": "Seven tokens in the time plain decoding needs for two and a half."}[stage]
        s.box(560, 184, 172, 48, "Large model pass", "", C.COMPUTE if stage == "check" else C.WAIT, size=13.5, fill=C.COMPUTE if stage == "check" else C.PANEL) if stage != "check" else s.rect(560, 184, 172, 48, C.COMPUTE, r=8).text(646, 213, "Large model pass", 13.5, "#ffffff", True, "middle")
        s.rect(150, 254, 782, 34, C.PANEL, r=8); s.text(164, 276, msg, 14)
        for j in range(int(clock[i] + 1e-6)):
            tok(150 + j * 78, 302, truth[j], C.GOOD)
        s.text(150, 362, "elapsed", 12, C.INK2); s.rect(204, 353, 600, 9, C.PANEL, r=4); s.rect(204, 353, max(4, 600 * clock[i] / 2.6), 9, C.COMPUTE, r=4)
        s.text(814, 362, f"{clock[i]:.1f} large passes", 12, C.INK2)
    s.frames(draw, len(F), 1.0)
    s.source("Source: schematic of Algorithm 1 in Leviathan et al. (arXiv 2211.17192, 2022). Words and the 6% are illustrative.")
    s.save("anim/speculative-decoding.svg")


def timeline():
    P, E, X = C.COMPUTE, C.GOOD, C.BAD
    column_timeline("svg/spec-timeline.svg", "Eight years from a translation trick to a standard switch", "Blue: idea. Green: released code or production use. Red: dropped or paused.",
                    "Timeline of speculative decoding from 2018 to December 2026.",
                    [("ms-sd-stern18", "Google Brain and Berkeley: guess several tokens, check them in one pass", P), ("ms-sd-gad22", "Peking University and Microsoft: a separate draft model", P),
                     ("ms-sd-lev22", "Google: a rule that keeps the output exact when sampling", P), ("ms-sd-chen23", "DeepMind finds the same rule, on a 70-billion model", P), ("ms-sd-hf23", "Hugging Face ships it as assisted generation", E),
                     ("ms-sd-specinfer23", "SpecInfer checks a tree of guesses", P), ("ms-sd-eagle24", "EAGLE drafts from the large model's own inner state", P), ("ms-sd-vllm24", "vLLM merges it", E),
                     ("ms-sd-mtp24", "Meta trains models to predict several tokens at once", P), ("ms-sd-google24", "Google: it runs in AI Overviews in Search", E), ("ms-sd-dsv3-24", "DeepSeek-V3 ships with a built-in predictor", E),
                     ("ms-sd-vllm-drop25", "vLLM 0.10 pauses separate draft models", X), ("ms-sd-dflash26", "DFlash guesses a whole block at once", P), ("ms-sd-dspark26", "DeepSeek replaces its first predictor in production", E),
                     ("ms-sd-vllm-medusa26", "vLLM removes Medusa heads", X)],
                    "Source: data/milestones.csv; first versions of papers, tagged code and company posts, 2018 to 2026.")


def family():
    s = SVG(960, 520, "Family tree of drafters", "Five families: copy from text, separate model, extra heads, built-in predictor and block drafters, with the engines' current state.")
    s.heading("Five answers to one question: where do the guesses come from?", "Read each column downward in time. Year of first public version.")
    s.box(350, 74, 260, 46, "Guess, check, keep (2018)", "Stern, Shazeer, Uszkoreit", C.INK, size=13.5, body_size=12)
    cols = [("Copy from the text", [("Copy the input", "2021"), ("Prompt lookup", "2023"), ("Suffix matching", "in vLLM today")], C.DRAFT),
            ("Separate small model", [("Aggressive decoding", "2022, Peking, Microsoft"), ("Exact rule", "2022 Google, 2023 DeepMind"), ("Paused, then back", "vLLM 0.10 to 0.15")], C.DRAFT),
            ("Heads on the big model", [("Medusa", "2023; dropped by vLLM in Oct 2026"), ("EAGLE 1 and 2", "2023, 2024"), ("EAGLE-3", "2025")], C.DRAFT),
            ("Trained in from the start", [("Meta MTP", "2024"), ("DeepSeek-V3 MTP", "2024"), ("DSpark", "2026, replaces MTP")], C.DRAFT),
            ("Whole block at once", [("DFlash", "2026"), ("DFly, DFlash 2", "2026"), ("DSpine2", "Dec 2026")], C.DRAFT)]
    for i, (t, items, c) in enumerate(cols):
        x = 28 + i * 184
        s.path(f"M480,122 C480,150 {x + 84},140 {x + 84},164", C.INK2, 1.5, arrow=True)
        s.rect(x, 166, 168, 34, C.INK, r=8); s.text(x + 84, 188, t, 12.5, "#ffffff", True, "middle")
        for j, (a, b) in enumerate(items):
            dead = a in ("Medusa",)
            s.box(x, 216 + j * 82, 168, 64, a, b, C.WAIT if dead else c, size=13, body_size=11.5, dash="5 4" if dead else "")
            if j:
                s.line(x + 84, 216 + j * 82 - 16, x + 84, 216 + j * 82 - 1, arrow=True)
    s.text(28, 478, "Block drafting revived Medusa's idea of guessing in parallel, but its guesses can take account of each other and of the text.", 13, C.INK2)
    s.source("Source: data/milestones.csv, first versions of the papers; vLLM commits 8530aed2b7 and 4a5299c93f.")
    s.save("svg/spec-family-tree.svg")


def insight():
    s = SVG(960, 400, "Why the output stays exact", "Bars show how likely each word is for the large and small model. The overlap is accepted. On a miss the replacement is drawn from what the small model under-supplied.")
    s.heading("The breakthrough: keep the overlap, then repay the shortfall", "How likely each next word is, according to the two models. Illustrative numbers.")
    W, p, q = ["the", "a", "his", "every"], [.50, .20, .20, .10], [.30, .50, .15, .05]
    base, scale = 296, 340
    for i, w in enumerate(W):
        x = 60 + i * 118
        s.rect(x, base - q[i] * scale, 40, q[i] * scale, C.DRAFT, r=3); s.rect(x + 44, base - p[i] * scale, 40, p[i] * scale, C.COMPUTE, r=3)
        s.text(x + 20, base - q[i] * scale - 7, f"{q[i]:.0%}", 12, C.INK2, anchor="middle"); s.text(x + 64, base - p[i] * scale - 7, f"{p[i]:.0%}", 12, C.INK2, anchor="middle")
        s.text(x + 42, base + 20, w, 14, bold=True, anchor="middle")
    s.line(48, base, 520, base, C.WAIT)
    s.legend([(C.DRAFT, "small model guesses"), (C.COMPUTE, "large model wants")], 60, 346)
    ov = sum(min(a, b) for a, b in zip(p, q))
    s.text(560, 104, "1. Guess", 14.5, bold=True); s.text(560, 124, "The small model picks a word by its own odds.", 13, C.INK2, maxw=370)
    s.text(560, 156, "2. Keep in proportion", 14.5, bold=True); s.text(560, 176, "Guessed “the”: always keep it, because the large model likes it more. Guessed “a”: keep it 20 ÷ 50 = 40% of the time.", 13, C.INK2, maxw=370)
    s.text(560, 246, "3. Repay on a miss", 14.5, bold=True); s.text(560, 266, "Draw the replacement only from words the small model offers too rarely: “the”, “his”, “every”.", 13, C.INK2, maxw=370)
    s.rect(560, 306, 372, 52, C.TINT[C.GOOD], C.GOOD); s.text(574, 328, f"Kept on average: 30 + 20 + 15 + 5 = {ov:.0%}", 13.5, bold=True); s.text(574, 347, "Final odds of every word: exactly the large model's", 13, C.INK2)
    s.source("Source: rule from Leviathan et al., section 2.3 and Theorem 3.5 (arXiv 2211.17192, 2022); same rule in Chen et al. (arXiv 2302.01318, 2023).")
    s.save("svg/spec-exact-rule.svg")


def tokens_per_round():
    a = np.linspace(.2, .97, 200)
    fig, ax = K.figure("High acceptance matters more than long guesses", "Expected tokens per large-model pass, if every position is accepted equally often", h=4.6, right=.84)
    for k, st in [(2, (0, (1, 1.5))), (4, (0, (5, 2))), (8, "-")]:
        y = [lab.expected_tokens(x, k) for x in a]
        ax.plot(a * 100, y, color=C.COMPUTE, ls=st); ax.text(97.8, y[-1], f"{k} guesses", va="center", fontsize=10.5)
    for x in (.5, .7, .9):
        v = lab.expected_tokens(x, 8); ax.plot([x * 100], [v], "o", ms=8, color=C.COMPUTE, mec="white", mew=1.6); ax.text(x * 100 - 1, v + .35, f"{v:.1f}", ha="right", fontweight="bold")
    ax.axhline(1, color=C.INK2, lw=1.5, ls=(0, (6, 4))); ax.text(21, .52, "plain decoding = 1", fontsize=10, color=C.INK2)
    ax.set_xlim(20, 97); ax.set_ylim(0, 9); ax.set_xlabel("Chance that each guess is accepted"); ax.xaxis.set_major_formatter(lambda v, _: f"{v:.0f}%"); ax.set_ylabel("tokens per pass")
    K.save(fig, "charts/spec-tokens-per-round.svg", "Source: equation 1 of Leviathan et al. (arXiv 2211.17192, 2022), computed in labs/speculative-decoding/lab.py. A model: real acceptance falls with position.",
           "Tokens per pass against acceptance", "With 8 guesses, 50 percent acceptance gives 2.0 tokens per pass, 70 percent gives 3.2 and 90 percent gives 6.1.")


def load_chart():
    fig, ax = K.figure("The gain shrinks as the server fills, and some designs turn into a loss", "Speed against the same engine without speculation. Each line joins two load levels from one published test.", h=5.2, right=.68, bottom=.2)
    series = [("EAGLE, 3 guesses\nLlama 3.1 8B, H100, vLLM", ["sd-illusion-gsm8k-bs1", "sd-illusion-gsm8k-bs128"], [1, 128], "-", "o"),
              ("DFlash\nQwen3 8B, B200, SGLang", ["sd-dflash-sglang-c1", "sd-dflash-sglang-c32"], [1, 32], (0, (5, 2)), "s"),
              ("EAGLE-3, 60-token tree\nQwen3 8B, H800, SGLang", [None, "sd-bdu-eagle3tree-c64"], [1, 64], (0, (1, 1.5)), "^"),
              ("DFlash2, 7 guesses\nKimi K3, 8 × GB300", ["sd-torchspec-k3-c1", "sd-torchspec-k3-c32"], [1, 32], (0, (3, 1, 1, 1)), "D")]
    for i, (n, ids, xs, ls, mk) in enumerate(series):
        y = [2.49 if j is None else float(B[j]["gain_x"]) for j in ids]
        ax.plot(xs, y, color=C.COMPUTE, ls=ls, marker=mk, ms=8, mec="white", mew=1.4)
        yy = {0: 2.3, 1: 3.4, 2: .2, 3: 1.25}[i]
        ax.annotate(f"{n}\n{y[0]:g}× to {y[1]:g}×", (xs[1], y[1]), xytext=(165, yy), fontsize=9.5, va="center", color=C.INK, arrowprops=dict(arrowstyle="-", color=C.WAIT, lw=1, relpos=(0, .5)), annotation_clip=False)
    ax.axhline(1, color=C.INK2, lw=1.5, ls=(0, (6, 4))); ax.text(1.05, .72, "below this line it is slower", fontsize=10, color=C.INK2)
    ax.set_xscale("log", base=2); ax.set_xticks([1, 4, 16, 64, 128], ["1", "4", "16", "64", "128"]); ax.minorticks_off(); ax.set_xlim(.9, 150); ax.set_ylim(0, 5.5); ax.set_xlabel("Requests served at the same time"); ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0f}×")
    K.save(fig, "charts/spec-load.svg", "Source: data/benchmarks.csv: arXiv 2601.11580 (Berkeley), 2602.06036 (DFlash authors), 2610.24993 (independent re-test), 2612.40677. Models, chips and prompts differ, so compare slopes, not levels.",
           "Speedup against load for four published tests", "EAGLE falls from 1.73 to 1.21 times between 1 and 128 requests. DFlash falls from 5.1 to 2.8 at 32. A 60-token tree falls from 2.49 to 0.34 at 64. DFlash2 on Kimi K3 falls from 2.10 to 1.16 at 32.")


def evidence():
    ids = [("sd-lev22-ende-t0", "T5 11B, translation, 2022"), ("sd-chen23-humaneval", "Chinchilla 70B, code, 2023"), ("sd-specbench-eagle-3090", "EAGLE, Spec-Bench, 2024"), ("sd-bdu-dflash-remeasured", "DFlash, independent re-test, 2026"),
           ("sd-dsv3-mtp", "DeepSeek-V3 predictor, load not stated"), ("sd-speedbench-mtp-r1", "DeepSeek-R1 predictor, 32 users"), ("sd-illusion-gsm8k-bs128", "EAGLE, 128 users"), ("sd-speedbench-ngram-llama", "Copying, Llama 3.3 70B, 32 users"), ("sd-speedbench-ngram-gptoss", "Copying, GPT-OSS 120B, 32 users")]
    fig, ax = K.figure("Claims run high at one user; careful tests under load run lower", "Speed against the same system without speculation. Letter is the evidence grade.", h=5.0, left=.36, bottom=.12, right=.95)
    for i, (k, n) in enumerate(ids[::-1]):
        r = B[k]; v = float(r["gain_x"])
        ax.plot([1, v], [i, i], color=C.GRID, lw=3, zorder=1, solid_capstyle="butt"); ax.scatter([v], [i], s=230, color=C.COMPUTE if v >= 1 else C.BAD, zorder=3, edgecolors="white", linewidths=1.5)
        ax.text(v, i, r["evidence"], ha="center", va="center", color="white", fontweight="bold", fontsize=9.5, zorder=4)
        ax.text(max(v, 1) + (.13 if v >= 1 else .06), i, f"{v:.2f}×", va="center", fontsize=10.5, fontweight="bold")
    ax.axhline(4.5, color=C.GRID, lw=1); ax.text(.45, 6.5, "One\nuser", ha="center", va="center", fontsize=11, color=C.INK2); ax.text(.45, 3, "Under load,\nor not stated", ha="center", va="center", fontsize=11, color=C.INK2)
    ax.axvline(1, color=C.INK2, lw=1.5); ax.set_yticks(range(len(ids)), [q[1] for q in ids[::-1]]); ax.set_xlim(-.15, 4.5); ax.set_xticks([0, 1, 2, 3, 4], ["0", "1×", "2×", "3×", "4×"]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/spec-evidence.svg", "Source: data/benchmarks.csv, papers dated 2022 to 2026. Conditions are in the evidence table below.", "Nine measured speedups with evidence grades",
           "Speedups range from 3.4 times for T5 translation at one user to 0.29 times for n-gram copying on GPT-OSS at 32 users.")


def speed_tiers():
    pairs = [("GLM-5, B200\nSGLang, FP4", "sdp-003", "sdp-004"), ("Qwen3.5 397B, B200\nSGLang, FP8", "sdp-001", "sdp-002"), ("DeepSeek-V4-Pro, B200\nDynamo + SGLang, FP4", "sdp-005", "sdp-006"), ("DeepSeek-V4-Pro, H200\nvLLM, FP8", "sdp-008", "sdp-009")]
    fig, ax = K.figure("Built-in predictors pay most where each user is served fast", "Tokens per chip with the predictor on, divided by the same with it off, at one speed per user", h=4.8, left=.24, bottom=.14, right=.95)
    for i, (n, a, b) in enumerate(pairs[::-1]):
        for dy, k, c in [(.19, a, C.TINT[C.COMPUTE]), (-.19, b, C.COMPUTE)]:
            v, u = float(B[k]["gain_x"]), B[k]["speed_per_user_tps"]
            ax.barh(i + dy, v, height=.34, color=c, edgecolor=C.COMPUTE, lw=1); ax.text(v + .06, i + dy, f"{v:.2f}×  at {u} tokens/s per user", va="center", fontsize=10.5, fontweight="bold" if dy < 0 else "normal")
    ax.axvline(1, color=C.INK2, lw=1.5, ls=(0, (6, 4))); ax.text(1.04, 3.62, "1× = no gain", fontsize=10, color=C.INK2); ax.set_yticks(range(4), [q[0] for q in pairs[::-1]]); ax.set_xlim(0, 6.6); ax.set_ylim(-.5, 3.85); ax.set_xticks(range(5), ["0", "1×", "2×", "3×", "4×"]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/spec-speed-tiers.svg", "Source: InferenceX on-and-off comparison pages (SemiAnalysis), June to September 2026, in data/benchmarks.csv. Curves are interpolated by the site. In the H200 low-speed point the two sides use different engines.",
           "Gain from built-in predictors at low and high speed per user", "GLM-5 gains 1.17 then 2.44 times; Qwen3.5 1.79 then 3.25; DeepSeek-V4-Pro on B200 1.09 then 4.15; on H200 0.96 then 1.96.")


def tier_cost():
    sys.path.insert(0, str(K.ROOT / "scripts/calc"))
    import speculation_cost
    d = speculation_cost.run()
    fig, ax = K.figure("Speculation cuts the cost penalty of a fast tier from 7.6 times to 2.0 times", "GPU rent per million tokens, DeepSeek-V4-Pro on NVIDIA B200 at $9.98 per GPU-hour, chip always full".replace("$", "\\$"), h=4.3, left=.24, bottom=.16, right=.95, top=.77)
    for i, (k, n) in enumerate([("fast", "Fast tier\n80 tokens/s per user"), ("slow", "Slow tier\n33 tokens/s per user")]):
        a, b = d[k]["usd_per_mtok_off"], d[k]["usd_per_mtok_on"]
        ax.barh(i + .19, a, height=.34, color=C.TINT[C.MONEY], edgecolor=C.MONEY, lw=1); ax.barh(i - .19, b, height=.34, color=C.MONEY)
        ax.text(a + .04, i + .19, f"\\${a:.2f} without", va="center", fontsize=10.5); ax.text(b + .04, i - .19, f"\\${b:.2f} with speculation", va="center", fontsize=10.5, fontweight="bold")
    ax.set_yticks([0, 1], ["Fast tier\n80 tokens/s per user", "Slow tier\n33 tokens/s per user"]); ax.set_xlim(0, 3.6); ax.xaxis.set_major_formatter(lambda v, _: f"\\${v:.0f}"); ax.set_xticks([0, 1, 2, 3]); ax.grid(axis="y", visible=False)
    K.save(fig, "charts/spec-tier-cost.svg", "Source: our model in scripts/calc/speculation_cost.py, from InferenceX runs (September 2026, 8K tokens in, 1K out) and a public list price (29 December 2026). Input and output tokens counted together.",
           "Cost per million tokens for slow and fast tiers", "Slow tier 0.38 dollars without and 0.35 with speculation. Fast tier 2.87 without and 0.69 with.")


def bottleneck():
    fig, ax = K.figure("It spends spare arithmetic to save trips to memory", "One round of speculation against plain decoding of the same tokens = 100. Acceptance 80%, five guesses.", h=3.9, left=.27, bottom=.15, top=.74)
    a, k = .8, 5; e = lab.expected_tokens(a, k)
    vals = [("Reads of the large\nmodel's weights", 100 / e, C.MEMORY), ("Arithmetic in the\nlarge model", 100 * (k + 1) / e, C.COMPUTE)]
    for i, (n, v, c) in enumerate(vals[::-1]):
        ax.barh(i + .17, 100, height=.28, color=C.TINT[c], edgecolor=c, lw=1); ax.barh(i - .17, v, height=.28, color=c)
        ax.text(101.5, i + .17, "plain 100", va="center", fontsize=10, color=C.INK2); ax.text(v + 1.5, i - .17, f"speculative {v:.0f}", va="center", fontsize=10.5, fontweight="bold")
    ax.set_yticks([0, 1], [v[0] for v in vals[::-1]]); ax.set_xlim(0, 195); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False); ax.set_ylim(-.5, 1.5)
    K.save(fig, "charts/spec-bottleneck.svg", "Source: theorem 3.11 and table 1 of Leviathan et al. (arXiv 2211.17192, 2022): 3.69 times the speed for 1.63 times the operations. Draft model cost not included.",
           "Weight reads and arithmetic with and without speculation", f"For the same tokens, weight reads fall to {100 / e:.0f} percent and arithmetic rises to {100 * (k + 1) / e:.0f} percent of plain decoding.")


def worked():
    s = SVG(960, 300, "Worked example", "At 75 percent acceptance and seven guesses, one pass yields 3.6 tokens and costs 1.105 passes, so the speedup is 3.3 times. The paper measured 3.4.")
    s.heading("Worked example: the formula lands within 4% of the measured result", "T5-XXL translating English to German, one user, one TPU v4")
    a, k, c = .75, 7, .015
    e, cost = lab.expected_tokens(a, k), 1 + k * c
    for i, (t, v, b, col) in enumerate([("Tokens per pass", f"{e:.1f}", "(1 − 0.75⁸) ÷ (1 − 0.75)", C.GOOD), ("Cost of a round", f"{cost:.3f}", "1 large pass + 7 guesses at 1.5% each", C.COMPUTE), ("Predicted speed", f"{e / cost:.1f}×", f"{e:.2f} ÷ {cost:.3f}", C.INK), ("Measured speed", "3.4×", "table 2 of the paper", C.INK)]):
        x = 28 + i * 231
        s.rect(x, 86, 211, 148, C.TINT[col], col); s.text(x + 105, 114, t, 14, bold=True, anchor="middle"); s.text(x + 105, 168, v, 34, bold=True, anchor="middle"); s.text(x + 105, 206, b, 12, C.INK2, anchor="middle", maxw=195)
        if i:
            s.text(x - 10, 166, ["÷", "=", "≈"][i - 1], 18, C.INK2, True, "middle")
    s.source("Source: acceptance 0.75, 7 guesses and 3.4× from table 2 of Leviathan et al. (2022). The 1.5% draft cost is our estimate; the paper says only that c was below 5% in its tests.")
    s.save("svg/spec-worked-example.svg")


def adoption():
    fig, ax = K.figure("Five months to an open-source library, twelve to a serving engine", "Months after the first exact method was published on 30 November 2022", h=3.8, left=.05, right=.96, bottom=.2, top=.72)
    from datetime import date
    M = {r["milestone_id"]: r for r in K.rows("milestones.csv")}
    ev = [("ms-sd-lev22", "Paper"), ("ms-sd-hf23", "Open-source library\n(Hugging Face)"), ("ms-sd-tgi23", "Serving engine\n(TGI)"), ("ms-sd-vllm24", "vLLM"), ("ms-sd-google24", "Search product\n(Google says so)"), ("ms-sd-dsv3-24", "Built into an\nopen model"), ("ms-sd-specv2-26", "Default engine path\n(SGLang Spec V2)")]
    d0 = date.fromisoformat(M["ms-sd-lev22"]["date"])
    ax.axhline(0, color=C.WAIT, lw=3, zorder=1)
    for i, (k, n) in enumerate(ev):
        m = (date.fromisoformat(M[k]["date"]) - d0).days / 30.44; up = i % 2 == 0
        ax.scatter([m], [0], s=130, color=C.GOOD if i else C.COMPUTE, zorder=3, edgecolors="white", linewidths=1.5); ax.plot([m, m], [0, .35 if up else -.35], color=C.WAIT, lw=1, zorder=0)
        ax.text(m, .42 if up else -.42, f"{n}\nmonth {m:.0f}", ha="left" if i == 0 else "center", va="bottom" if up else "top", fontsize=10.5)
    ax.set_xlim(-1.5, 47); ax.set_ylim(-1.5, 1.5); ax.axis("off")
    K.save(fig, "charts/spec-adoption.svg", "Source: data/milestones.csv: arXiv first version, release posts and tagged commits, 2022 to 2026.", "Adoption timeline", "Paper at month 0, Hugging Face library at month 5, TGI at month 12, vLLM at month 17, Google Search and DeepSeek-V3 around month 24 to 25, SGLang default at month 42.")


if __name__ == "__main__":
    before_after(); animation(); insight(); tokens_per_round(); bottleneck(); worked(); timeline(); family(); load_chart(); evidence(); speed_tiers(); tier_cost(); adoption()
