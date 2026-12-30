"""Pictures for technique card 2.6. Data: benchmarks.csv, milestones.csv, models.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K


def before_after():
    s = SVG(960, 380, "The same model in 16, 8 and 4 bits",
            "A model of 70 billion weights takes 140 gigabytes in 16-bit, 70 in 8-bit and about 39 in 4-bit with scales. Fewer chips can hold it and each step reads less memory.")
    s.heading("Fewer bits: less to store, and less to read for every token", "A model of 70 billion weights. Bar length is memory.")
    for i, (b, gb, n, c) in enumerate([("16 bits", 140, "two 80 GB chips", 65536), ("8 bits", 70, "one 80 GB chip, almost no room for notes", 256), ("4 bits", 39.4, "one 80 GB chip, half of it free", 16)]):
        y = 92 + i * 78
        s.text(28, y + 22, b, 16, bold=True); s.text(28, y + 42, f"{c:,} possible values", 12, C.INK2)
        s.rect(190, y, 560, 46, C.PANEL, r=4); s.rect(190, y, 560 * gb / 140, 46, C.MEMORY, r=4)
        s.text(202, y + 28, f"{gb:g} GB", 15, "#ffffff", True); s.text(766, y + 20, n, 12.5, C.INK2, maxw=180)
    s.text(28, 340, "The 4-bit figure includes a small scale for each block of 16 numbers, as in NVFP4: 4.5 bits for each weight.", 13, C.INK2)
    s.source("Source: arithmetic, 70 billion × bits ÷ 8. H100 memory from NVIDIA's data sheet. December 2026.")
    s.save("svg/quant-before-after.svg")


def animation():
    vals = [.8, -1.3, 2.1, .4, -2.6, 1.7, -.6, 3.0, 1.1, -2.2, 38.0, .9, -1.8, 2.7, -.3, 1.4]
    def snap(v, scale): return round(v / scale) * scale
    one = 38.0 / 7
    blocks = [vals[i:i + 4] for i in range(0, 16, 4)]
    sc = [max(abs(x) for x in b) / 7 for b in blocks]
    s = SVG(960, 432, "One scale for all numbers, or a scale for each small block",
            "Sixteen numbers, one of them 38 and the others between minus 3 and 3. With one shared scale of 4-bit steps, every small number is rounded to zero. With a scale for each block of four, only the block that holds the 38 is spoiled.")
    s.heading("One huge number ruins the rounding of all others, unless scales are local", "Sixteen numbers stored in 4 bits. Whole steps from −7 to 7, times a scale. Illustrative.")
    x0, w = 134, 49.5

    def cells(y, f, colors, label, sub):
        s.text(28, y + 20, label, 13.5, bold=True); s.text(28, y + 37, sub, 11.5, C.INK2)
        for j in range(16):
            v = f[j]
            if v is None:
                s.rect(x0 + j * w, y, w - 4, 40, C.PANEL, r=4); continue
            fill, ink = colors[j]
            s.rect(x0 + j * w, y, w - 4, 40, fill, r=4); s.text(x0 + (j + .5) * w - 2, y + 25, f"{v:.1f}".replace("-0.0", "0.0").replace("-", "−"), 13, ink, True, "middle")

    def draw(i):
        big = [(C.DRAFT if abs(v) > 9 else C.TINT[C.MEMORY], C.INK) for v in vals]
        cells(86, vals, big, "Original", "16 bits")
        a = [snap(v, one) for v in vals] if i >= 1 else [None] * 16
        cells(166, a, [((C.GOOD, "#ffffff") if abs(v - o) < .55 else (C.BAD, "#ffffff")) if v is not None else None for v, o in zip(a, vals)], "One scale", "for all 16")
        if i >= 1:
            s.text(x0, 224, f"scale {one:.1f}: nearly every small number becomes 0. Red: off by more than 0.55.", 12.5, C.INK2)
        b = []
        for k in range(4):
            b += [snap(v, sc[k]) for v in blocks[k]] if i >= 2 + k else [None] * 4
        cells(262, b, [((C.GOOD, "#ffffff") if abs(v - o) < .55 else (C.BAD, "#ffffff")) if v is not None else None for v, o in zip(b, vals)], "Own scale", "for each block")
        for k in range(4):
            if i >= 2 + k:
                s.path(f"M{x0 + k * 4 * w},308 L{x0 + k * 4 * w},314 L{x0 + (k * 4 + 4) * w - 5},314 L{x0 + (k * 4 + 4) * w - 5},308", C.INK2, 1.3); s.text(x0 + (k * 4 + 2) * w - 2, 330, f"scale {sc[k]:.1f}", 12.5, C.INK2, anchor="middle")
        msg = ["One of the sixteen numbers is far larger than the rest.", "A single scale must reach 38, so its steps are too coarse for everything else.", "Now each block of four gets its own scale.", "The first two blocks survive.", "The block with the 38 still suffers.", "Twelve of sixteen numbers are safe.", "Real formats use blocks of 16 or 32 numbers, and the chip handles the scales."][i]
        s.rect(28, 352, 904, 34, C.PANEL); s.text(42, 374, msg, 14)
    s.frames(draw, 7, 1.7)
    s.source("Source: schematic of block scaling, the idea behind MX formats and NVFP4. Numbers are illustrative; computed in scripts/viz/quantization.py.")
    s.save("anim/quant-block-scale.svg")


if __name__ == "__main__":
    before_after(); animation()
