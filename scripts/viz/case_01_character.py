"""Pictures for case 2.19.1, Character.AI. Numbers come from scripts/calc/character_ai.py and data/."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "calc"), str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import card_charts as CC
import character_ai as T
from timeline import column_timeline
from svgkit import SVG


def layers():
    s = SVG(960, 392, "Three ways to shrink the notes in one model", "Six layers of a model, shown four times. First: each layer keeps eight sets of notes on the whole chat. Second: one set in each layer. Third: five of six layers look back only 1,024 tokens. Fourth: neighboring layers share their notes.")
    s.heading("Three design choices, each on top of the one before", "Six of a model's layers and the notes that they keep on one chat. Longer bars reach further back in the chat")
    X = (28, 262, 496, 730); H = ("The usual open model", "1. One shared head", "2. Windows", "3. Shared by neighbors"); N = ("eight sets of notes in each layer", "one set in each layer: 8 times less", "five layers in six forget early", "two to three layers use one set")
    for k, (x, h, n) in enumerate(zip(X, H, N)):
        s.text(x, 94, h, 14, bold=True); s.text(x, 112, n, 11.5, C.INK2)
        for i in range(6):
            y = 126 + i * 32; w = 190 if k < 2 or i == 0 else 62; th = 24 if k == 0 else 9; o = 0 if k == 0 else 7
            if k == 3 and i in (2, 4, 5):
                s.rect(x, y + 6, 62, 11, "#ffffff", C.INK3, 1, 3, "3 3"); s.path(f"M{x + 68},{y + 11} C{x + 84},{y + 11} {x + 84},{y - 19} {x + 68},{y - 19}", C.INK3, 1.2, arrow=True); continue
            s.rect(x, y + o, w, th, C.TINT[C.MEMORY] if k == 0 else C.MEMORY, C.MEMORY, 1.1, 3)
            if k == 0:
                for j in range(1, 8):
                    s.line(x, y + j * 3, x + 190, y + j * 3, C.MEMORY, .5)
    s.text(28, 342, "In a chat of 5,600 tokens the three together store 50 to 75 times less. The company wrote \"more than 20X\".", 12.5, C.INK2)
    s.source("Source: Character.AI, 20 June 2024, simplified; scripts/calc/character_ai.py. Dashed: this layer reads the notes of the layer above it.")
    s.save("svg/char-layers.svg")


def size():
    L = (1024, 4096, 5600, 8192, 32768); fig, ax = K.figure("\"More than 20 times\" is true for a short chat, and too modest for a long one", "How many times smaller the notes become, by length of the chat. Bars show the range for sharing by two or three layers", h=4.3, left=.07, bottom=.16, right=.96, top=.80); say = []
    for i, t in enumerate(L):
        a, b = T.smaller(t); ax.bar(i, b - a, bottom=a, width=.5, color=C.MEMORY); ax.text(i, b + 3, f"{a:.0f} to {b:.0f}", ha="center", fontweight="bold"); say.append(f"{t} tokens: {a:.0f} to {b:.0f} times")
    ax.axhline(20, color=C.INK2, lw=1.4, ls=(0, (5, 4))); ax.text(4.42, 22, "the company's \"20X\"", ha="right", fontsize=10.3, color=C.INK2)
    ax.set_xticks(range(5), [f"{t:,} tokens" for t in L]); ax.set_ylim(0, 142); ax.set_yticks((0, 50, 100), ("0", "50×", "100×")); ax.grid(axis="x", visible=False)
    K.save(fig, "charts/char-size.svg", "Source: scripts/calc/character_ai.py, from the parts named in the company's post of June 2024. 8-bit storage is not counted; it would halve the notes again.", "How many times smaller", "; ".join(say))


def cost():
    a = T.HISTORY * .25e-6 + 140 * 1.25e-6; b = T.HISTORY * (.95 * .03e-6 + .05 * .30e-6) + 140 * 1.25e-6; r = a / b
    CC.hbars("charts/char-cost.svg", "Most of the lead over rivals could be bought two months later", "How many times cheaper than a rival's service, by our model", [("June 2024: rivals charged full price for old text", 13.5, C.MONEY), ("August 2024: with the first cached prices", 13.5 / r, C.GOOD)], "Source: the claim is the company's, June 2024, grade D. The second bar is our model with Claude 3 Haiku's prices of August 2024 and 95% found in the cache.", fmt="{:.1f}×", left=.42, h=2.7)


def bill():
    fig, ax = K.figure("Computing got cheaper, and still cost more than the business earned", "Million dollars a month", h=4.2, left=.05, bottom=.14, right=.97, top=.73); say = []
    for i, (n, (r, c)) in enumerate(T.SWORN.items()):
        ax.bar(i - .19, r, width=.34, color=C.GOOD); ax.bar(i + .19, c, width=.34, color=C.MONEY); ax.text(i - .19, r + .25, f"{r:.1f}", ha="center", fontweight="bold"); ax.text(i + .19, c + .25, f"{c:.1f}", ha="center", fontweight="bold"); say.append(f"{n}: revenue {r:.1f}, compute {c:.1f}")
    ax.set_xticks(range(3), ("Second half of 2024", "2025", "August 2026")); ax.set_ylim(0, 16); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.GOOD, "revenue"), (C.MONEY, "computing, training included"))], loc="upper left", bbox_to_anchor=(.02, .85), ncols=2, fontsize=10)
    K.save(fig, "charts/char-bill.svg", "Source: sworn declaration of the chief executive, 13 October 2026, grade A. Revenue of 2024 is the average of the year; computing of 2026 is the average of January to August.", "Revenue and computing", "; ".join(say))


def life():
    P, E, X = C.COMPUTE, C.GOOD, C.BAD
    column_timeline("svg/char-life.svg", "A design that others kept, and its owner gave up", "Blue: paper or post. Green: used by others. Red: given up or ended.", "Timeline from November 2019 to October 2026.",
                    [("h-mqa19", "Shazeer's paper on one shared head", P), ("h-characterai24", "The company describes its design", P), ("h-gcache24", "Google sells cached text", E), ("e01-ms-partdeux24", "Own 8-bit kernels described", P), ("e01-ms-gemma3-25", "Google's Gemma 3: same ratio, same window", E), ("e01-ms-openmodels25", "Switches to tuned open models", X), ("e01-ms-kaiju25", "Describes the retired design", P), ("e01-ms-amd26", "Rents AMD chips with vLLM", X), ("e01-ms-ch11-26", "Files for bankruptcy", X)],
                    "Source: data/milestones.csv: papers, company posts and court filings, 2019 to 2026.")


if __name__ == "__main__":
    layers(); size(); cost(); bill(); life()
