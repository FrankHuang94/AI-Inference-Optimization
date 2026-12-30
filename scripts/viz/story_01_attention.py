"""Pictures for story 2.18.1, shrinking attention memory. Numbers come from data/."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import card_charts as CC
from story_kit import two_panels
from timeline import column_timeline
from svgkit import SVG


def before_after():
    def heads(s, x, y, notes, label):
        for i in range(8):
            s.rect(x + i * 54, y + 8, 46, 34, C.TINT[C.COMPUTE], C.COMPUTE, 1.3, 5); s.text(x + 23 + i * 54, y + 30, f"{i + 1}", 13, bold=True, anchor="middle")
        s.text(x, y + 62, "eight heads, each with its own question", 12.5, C.INK2)
        for i in range(notes):
            w = 46 if notes == 8 else 432
            s.rect(x + i * 54, y + 86, w, 44, C.TINT[C.MEMORY], C.MEMORY, 1.4, 5)
            s.text(x + i * 54 + w / 2, y + 113, "notes" if notes == 8 else "one set of notes for all", 11.5 if notes == 8 else 13, bold=notes == 1, anchor="middle")
        s.text(x, y + 150, label, 12.5, C.INK2)
    two_panels("svg/mem-before-after.svg", "Many questions do not need many sets of notes", "A model looks back at the text with several heads. For each token, every head stored its own notes", "Before: eight heads and eight sets of notes. After: eight heads ask their questions of one shared set.",
               ("Before: a set of notes for each head", lambda s, x, y: heads(s, x, y, 8, "All of it is fetched from memory for every new word"), "One step took 47 milliseconds", C.BAD), ("November 2019: one set for all", lambda s, x, y: heads(s, x, y, 1, "An eighth of the notes, and no head loses its question"), "One step took 3.9 milliseconds", C.GOOD),
               "Source: Shazeer, arXiv 1911.02150, November 2019, section 4.3: a model with 8 heads, 1,024 texts at once on a TPU v2 board.", h=342)


def split():
    it = [("Every head has its own notes", 1320, C.WAIT), ("One shared set, split over chips the usual way", 660, C.BAD), ("One shared set, split a new way", 43000, C.GOOD)]
    CC.hbars("charts/mem-split.svg", "On many chips the saving vanished, until the work was split anew", "Longest text for each request, in tokens. A model with 540 billion weights on 64 chips", it, "Source: Pope and others, Google, November 2022, table 1, grade C: 128 requests at once.", fmt="{:,.0f}", left=.42, h=3.2)


def quality():
    P = [("Google 2019,\ntranslation", 27.7, 27.5), ("AlphaCode 2022,\nproblems solved", 17.0, 17.3), ("Meta 2023,\nknowledge", 28.0, 26.5), ("DeepSeek 2024,\nknowledge", 45.2, 37.9)]
    fig, ax = K.figure("Does one shared set make a model worse? Four makers, four answers", "Score with a set for each head (gray) and with one shared set (colored). Four different tests", h=4.3, left=.04, bottom=.2, right=.97, top=.80)
    for i, (n, a, b) in enumerate(P):
        ax.bar(i - .2, a, width=.36, color=C.WAIT); ax.bar(i + .2, b, width=.36, color=C.GOOD if b >= a else C.BAD); ax.text(i - .2, a + .8, f"{a:g}", ha="center"); ax.text(i + .2, b + .8, f"{b:g}", ha="center", fontweight="bold")
    ax.set_xticks(range(4), [q[0] for q in P]); ax.set_ylim(0, 52); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/mem-quality.svg", "Source: Shazeer 2019, table 1; AlphaCode, table 6; Llama 2, table 18; DeepSeek-V2, table 8. Models from 0.2 to 30 billion weights, grade C.", "Scores with and without sharing", "; ".join(f"{n.replace(chr(10), ' ')}: {a} and {b}" for n, a, b in P))


def spread():
    P, E, M = C.COMPUTE, C.GOOD, C.MONEY
    column_timeline("svg/mem-timeline.svg", "Ignored for two years, common in four, squeezed again in 2024", "Blue: paper. Green: a model in use. Orange: price.", "Timeline of shared and compressed attention from 2019 to September 2026.",
                    [("h-mqa19", "One set of notes for all heads", P), ("b01-ms-alphacode22", "AlphaCode uses it", E), ("b01-ms-palm22", "PaLM, 540 billion weights", E), ("h-gqa23", "Google: a set for each group", P), ("b01-ms-starcoder23", "StarCoder, open, 15.5 billion weights", E), ("h-falcon23", "Falcon, open, 40 billion weights", E), ("h-llama2-23", "Llama 2 uses groups", E),
                     ("b01-ms-dsv2price", "DeepSeek-V2 on sale", M), ("h-mla24", "DeepSeek-V2 paper: compressed notes", P), ("h-dscache24", "Reused text at a tenth of the price", M), ("c22-ms-kimik2-25", "Kimi K2 compresses, too", E), ("c22-ms-dsv41-26", "DeepSeek: 890 bytes a token", E)],
                    "Source: data/milestones.csv: papers, model releases, press and price pages, 2019 to 2026.")


def sizes():
    d = {r["model"]: float(r["numbers_per_token"]) for r in K.rows("attention_designs.csv") if r["numbers_per_token"]}
    it = [("Llama 3.1 70B, groups, 2024", 163840, C.WAIT), ("DeepSeek-V2, compressed, 2024", 34560, C.MEMORY), ("V4.1 Flash, 4 layers of 40, 2026", d["DeepSeek V4.1 Flash"], C.GOOD)]
    CC.hbars("charts/mem-sizes.svg", "A hundredfold in two years, most of it from storing in fewer layers", "Numbers stored for each token of the text", it, "Source: published model settings; data/attention_designs.csv. The newest design also keeps 2.6 million fixed numbers for each request.", fmt="{:,.0f}", left=.34, h=3.1)


if __name__ == "__main__":
    before_after(); split(); quality(); spread(); sizes()
