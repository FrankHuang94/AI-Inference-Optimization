"""Pictures for card 2.13, pruning, sparsity and distillation."""
import random
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import palette as C
from svgkit import SVG


def grid(s, x, y, cols, rows, keep, size=17, gap=3, done=None, color=C.COMPUTE):
    for r in range(rows):
        for c in range(cols):
            k = r * cols + c; full = keep(r, c); hit = done is not None and k < done
            fill = (color if hit else C.TINT[color]) if full else ("#ffffff" if not hit else C.TINT[C.WAIT])
            s.rect(x + c * (size + gap), y + r * (size + gap), size, size, fill, color if full else C.WAIT, 1.1, 3, "" if full else "2 3")


def before_after():
    rnd = random.Random(4); holes = {(r, c) for r in range(8) for c in range(8) if rnd.random() < .5}
    s = SVG(960, 386, "Three ways to a smaller model", "The original model as a grid of 64 weights. Pruning single weights leaves a grid of the same size with holes. Pruning whole rows and columns leaves a smaller full grid. Distillation trains a new, smaller model on the answers of the large one.")
    s.heading("Holes save little. A smaller grid saves work", "Each square is a weight. A chip works through the whole grid, holes included, unless it was built to skip them")
    cols = [("Before", "the full model", "64 steps"), ("Prune single weights", "half are zero, at random places", "still 64 steps on a normal chip"), ("Prune whole parts", "drop rows, heads or layers", "36 steps"), ("Distill", "learn from the large model", "25 steps")]
    for i, (t, sub, st) in enumerate(cols):
        x = 28 + i * 231; w = 211; s.rect(x, 80, w, 262, C.PANEL); s.text(x + w / 2, 104, t, 14, bold=True, anchor="middle"); s.text(x + w / 2, 123, sub, 12, C.INK2, anchor="middle", maxw=w - 12)
        if i == 0:
            grid(s, x + 27, 144, 8, 8, lambda r, c: True)
        elif i == 1:
            grid(s, x + 27, 144, 8, 8, lambda r, c: (r, c) not in holes)
        elif i == 2:
            grid(s, x + 27, 144, 8, 8, lambda r, c: False); grid(s, x + 27, 144, 6, 6, lambda r, c: True)
        else:
            s.rect(x + 24, 150, 72, 72, C.TINT[C.COMPUTE], C.COMPUTE, 1.4); s.text(x + 60, 190, "teacher", 12.5, bold=True, anchor="middle"); s.path(f"M{x + 60},226 C{x + 60},262 {x + 74},270 {x + 92},270", C.INK2, 1.8, arrow=True); s.text(x + 20, 296, "its answers", 12, C.INK2)
            grid(s, x + 98, 218, 5, 5, lambda r, c: True)
        s.text(x + w / 2, 330, st, 12.5, bold=True, anchor="middle")
    s.source("Source: schematic, this repo, after SparseGPT (January 2023), Minitron (July 2024) and Hinton et al. (March 2015).")
    s.save("svg/slim-before-after.svg")


def animation():
    rnd = random.Random(9); holes = {(r, c) for r in range(8) for c in range(8) if rnd.random() < .5}
    s = SVG(960, 372, "A chip walks through holes as slowly as through weights", "Two grids are processed at the same rate. The left has 64 places of which half are empty, and takes 64 steps. The right has 32 full places and takes 32 steps. Both have the same number of real weights.")
    s.heading("Both have 32 weights. Only one is faster", "A normal chip multiplies row by row and does not look for zeros")
    steps = [0, 8, 16, 24, 32, 40, 48, 56, 64]

    def draw(i):
        k = steps[i]
        s.text(100, 96, "Half the weights are zero", 14, bold=True); grid(s, 100, 110, 8, 8, lambda r, c: (r, c) not in holes, 21, 3, k)
        s.text(560, 96, "Half the rows are gone", 14, bold=True); grid(s, 560, 110, 8, 4, lambda r, c: True, 21, 3, min(k, 32))
        s.text(310, 200, f"{k} of 64 steps", 14, bold=True); s.text(770, 200, f"{min(k, 32)} of 32 steps", 14, bold=True)
        if k >= 32:
            s.text(770, 222, "✓ done", 14, C.GOOD, True)
        if k >= 64:
            s.text(310, 222, "✓ done", 14, C.GOOD, True)
    s.frames(draw, len(steps), 1.0)
    s.source("Source: schematic, this repo, December 2026. Some chips can skip zeros in fixed patterns; see the card.")
    s.save("anim/slim-holes.svg")


if __name__ == "__main__":
    before_after(); animation()
