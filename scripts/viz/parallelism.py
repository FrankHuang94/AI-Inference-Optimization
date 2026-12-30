"""Pictures for card 2.10, parallelism and rack-scale serving."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import palette as C
from svgkit import SVG


def before_after():
    s = SVG(960, 430, "Four ways to divide one model over four chips",
            "One chip cannot hold the model. Copies: each of four machines holds everything. Tensor parallel: every layer is cut into four parts. Pipeline: each chip holds a quarter of the layers. Expert parallel: shared layers everywhere, experts spread out.")
    s.heading("One model, four chips, four ways to cut it", "Rows are layers. Color shows which chip holds the part. Under each drawing: what must travel between chips")
    shade = ["#0b4a94", C.COMPUTE, "#7fb4ef", "#c3dcf8"]      # four strengths of the compute color, one for each chip
    cols = [("Before: one chip", "the model does not fit, or is slow", "nothing"), ("Cut every layer", "tensor parallel", "sums, twice in each layer"), ("Cut between layers", "pipeline parallel", "one handover between stages"), ("Spread the experts", "expert parallel", "each token goes to its expert")]
    for i, (t, sub, net) in enumerate(cols):
        x = 28 + i * 231; w = 211; s.rect(x, 80, w, 290, C.PANEL); s.text(x + w / 2, 104, t, 14, bold=True, anchor="middle"); s.text(x + w / 2, 122, sub, 12, C.INK2, anchor="middle")
        for l in range(8):
            y = 138 + l * 22
            if i == 0:
                s.rect(x + 20, y, 171, 18, C.WAIT, r=3)
            elif i == 1:
                for c in range(4):
                    s.rect(x + 20 + c * 43.2, y, 41, 18, shade[c], r=3)
            elif i == 2:
                s.rect(x + 20, y, 171, 18, shade[l // 2], r=3)
            elif l % 2 == 0:
                for c in range(4):
                    s.rect(x + 20 + c * 43.2, y, 41, 18, "#ffffff", shade[c], 1.6, 3)
            else:
                for c in range(8):
                    s.rect(x + 20 + c * 21.6, y, 19.6, 18, shade[c // 2], r=3)
        s.text(x + w / 2, 334, "between chips:", 12, C.INK2, anchor="middle"); s.text(x + w / 2, 352, net, 12.5, bold=True, anchor="middle", maxw=w - 8)
    s.legend([(shade[c], f"chip {c + 1}") for c in range(4)], 28, 394)
    s.text(380, 394, "White with a colored edge: small shared layers, a copy on every chip", 12.5, C.INK2)
    s.source("Source: schematic after Megatron-LM (2019), GPipe (2018), GShard (2020) and Pope et al. (2022).")
    s.save("svg/par-four-ways.svg")


def animation():
    s = SVG(960, 366, "Twice the chips halve the arithmetic and not the talking",
            "Four chips and eight chips work on the same six layers. Each layer is arithmetic followed by an exchange. With eight chips the arithmetic takes half as long, the exchange as long as before, so the whole is 1.5 times faster and not 2.")
    s.heading("Twice the chips halve the arithmetic, and the talking stays", "The same six layers. After each layer, all chips must add up their partial results")
    rows = [("4 chips", 80, 40, 110), ("8 chips", 40, 40, 210)]; n = 6; end = 720

    def draw(i):
        t = (i + 1) * 90
        for name, a, b, y in rows:
            s.text(28, y + 24, name, 14, bold=True); s.rect(110, y, end, 38, C.PANEL, r=4); x = 0
            for l in range(n):
                for w, c in ((a, C.COMPUTE), (b, C.NETWORK)):
                    d = max(0, min(w, t - x))
                    if d > 0:
                        s.rect(110 + x, y, max(d - 1.5, .5), 38, c, r=3)
                    x += w
            if t >= x:
                s.text(110 + x, y - 8, f"done after {x} units", 13, C.INK, True, "end")
        s.line(110 + min(t, end), 92, 110 + min(t, end), 262, C.INK2, 1.4, "5 4")
        s.rect(28, 290, 904, 34, C.PANEL); s.text(42, 312, ["Each layer starts with arithmetic.", "Then the chips exchange their partial sums.", "Eight chips spend half of their time talking.", "Four chips spend a third.", "Eight chips are done first.", "They finish 1.5 times sooner, not 2.", "The share of talking grows with every doubling.", "The share of talking grows with every doubling."][i], 14)
    s.frames(draw, 8, 1.2)
    s.legend([(C.COMPUTE, "arithmetic"), (C.NETWORK, "exchange")], 700, 86)
    s.source("Source: schematic of tensor parallelism, this repo, December 2026. Units are illustrative.")
    s.save("anim/parallel-talking.svg")


if __name__ == "__main__":
    before_after(); animation()
