"""Pictures for technique card 2.4. Data: models.csv, benchmarks.csv, milestones.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K


def before_after():
    s = SVG(960, 372, "Two ways to shrink the notes of a finished model",
            "The cache is drawn as a grid of tokens by numbers. One way keeps every token and stores each number in fewer bits. The other keeps the numbers as they are and throws whole tokens away.")
    s.heading("Keep every token in fewer bits, or keep fewer tokens", "The cache as a grid. Each column is one token, each cell some of its numbers.")
    def grid(x, y, cell, gap, cols, rows, fill, skip=()):
        for c in range(cols):
            for r in range(rows):
                dead = c in skip
                s.rect(x + c * (cell + gap), y + r * (cell + gap), cell, cell, "#ffffff" if dead else fill, C.WAIT if dead else "none", 1, 2, "2 2" if dead else "")
    s.text(28, 100, "Before", 14.5, bold=True); grid(28, 114, 20, 4, 11, 6, C.MEMORY); s.text(28, 280, "16 bits for each number", 13, C.INK2)
    s.text(356, 100, "Fewer bits", 14.5, bold=True); grid(356 + 7, 114 + 7, 9, 15, 11, 6, C.MEMORY); s.text(356, 280, "4 bits for each number, plus a scale", 13, C.INK2); s.text(356, 300, "Every token is still there, a little blurred.", 13, C.INK2)
    s.text(684, 100, "Fewer tokens", 14.5, bold=True); grid(684, 114, 20, 4, 10, 6, C.MEMORY, (2, 3, 5, 6, 7)); s.text(684, 280, "16 bits, half of the tokens", 13, C.INK2); s.text(684, 300, "What was dropped cannot be found again.", 13, C.INK2)
    s.source("Source: schematic, December 2026.")
    s.save("svg/kvc-before-after.svg")


def animation():
    s = SVG(960, 366, "The same memory holds more users as the notes shrink",
            "One block of memory holds four users with 16-bit notes, eight with 8-bit notes and fourteen with 4-bit notes. The 4-bit case falls short of sixteen because each group of numbers also stores a scale.")
    s.heading("Half the bits, twice the users, until the scales start to count", "One chip's memory after the model is loaded. Each box is one user with a long conversation.")
    x0, y0, W, H = 28, 92, 904, 150
    steps = [(16, 4, "16 bits: four users fit."), (8, 8, "8 bits: eight users fit."), (4, 14, "4 bits: fourteen, not sixteen. Each group of numbers also needs its scale.")]
    frames = [(b, k, m, tot) for b, tot, m in steps for k in ([max(1, tot // 2), tot, tot])]

    def draw(i):
        bits, k, msg, tot = frames[i]
        s.rect(x0, y0, W, H, C.PANEL, C.GRID)
        slot = W / {16: 4, 8: 8, 4: 14.2}[bits]
        for j in range(k):
            s.rect(x0 + j * slot + 3, y0 + 6, slot - 6, H - 12, C.MEMORY, r=6)
            if slot > 80:
                s.text(x0 + (j + .5) * slot, y0 + H / 2 + 5, f"user {j + 1}", 13, "#ffffff", True, "middle")
            else:
                s.text(x0 + (j + .5) * slot, y0 + H / 2 + 5, str(j + 1), 13, "#ffffff", True, "middle")
        s.text(28, 276, f"{bits} bits for each number", 18, bold=True); s.text(932, 276, f"{k} users", 18, bold=True, anchor="end")
        s.rect(28, 292, 904, 34, C.PANEL); s.text(42, 314, msg if k == tot else "Filling the memory.", 14)
    s.frames(draw, len(frames), 1.1)
    s.source("Source: schematic, December 2026. The 4-bit case assumes 4.5 bits for each number, with its scale included.")
    s.save("anim/kv-compression-seats.svg")


if __name__ == "__main__":
    before_after(); animation()
