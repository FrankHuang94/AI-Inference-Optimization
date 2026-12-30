"""Pictures for technique card 2.1. Data: benchmarks.csv, milestones.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K


def before_after():
    s = SVG(960, 400, "Attention as separate steps and as one fused program",
            "Before: four separate programs each read their input from slow memory and write a large table back. After: one program works tile by tile inside fast on-chip memory, and reads and writes slow memory once.")
    s.heading("Same arithmetic, far fewer trips to slow memory", "One attention step for a prompt, drawn two ways")
    s.text(28, 96, "Before: four small programs, each hands a big table to the next through slow memory", 14, bold=True)
    for i, (t, b) in enumerate([("Multiply", "compare all pairs"), ("Mask", "hide later tokens"), ("Softmax", "turn scores into shares"), ("Multiply", "mix the values")]):
        x = 28 + i * 232
        s.box(x, 108, 190, 52, t, b, C.COMPUTE, size=13.5, body_size=12)
        if i < 3:
            s.path(f"M{x + 150},162 L{x + 150},182", C.MEMORY, 2.2, arrow=True); s.path(f"M{x + 262},184 L{x + 262},164", C.MEMORY, 2.2, arrow=True)
    s.rect(28, 184, 886, 26, C.TINT[C.MEMORY], C.MEMORY); s.text(471, 202, "slow memory (HBM): the full table of scores is written and read again at each arrow", 12.5, anchor="middle")
    s.text(28, 248, "After: one fused program (the idea of FlashAttention)", 14, bold=True)
    s.box(260, 260, 422, 62, "One program, tile by tile", "each small tile stays in fast on-chip memory until it is finished", C.COMPUTE, size=14, body_size=12.5)
    s.path("M200,338 C200,291 230,291 257,291", C.MEMORY, 2.2, arrow=True); s.path("M684,291 C720,291 742,300 742,336", C.MEMORY, 2.2, arrow=True)
    s.text(150, 300, "read once", 12.5, C.INK2, anchor="middle"); s.text(800, 300, "write once", 12.5, C.INK2, anchor="middle")
    s.rect(28, 338, 886, 26, C.TINT[C.MEMORY], C.MEMORY); s.text(471, 356, "slow memory (HBM): the full table of scores is never stored", 12.5, anchor="middle")
    s.source("Source: schematic of the method in Dao et al. (arXiv 2205.14135, 27 May 2022).")
    s.save("svg/kern-before-after.svg")


def animation():
    n, L, R = 8, 1.0, 1.0                                     # eight small programs; each takes 1 unit to launch and 1 to run
    total_a, total_b = n * (L + R), L + n * R
    s = SVG(960, 372, "Launching programs one by one, or replaying a recorded list",
            "Top: the processor launches eight small programs one at a time and the chip waits between them. Bottom: the processor sends one recorded list, and the chip runs the eight programs back to back. The bottom row finishes after 9 units, the top after 16.")
    s.heading("The chip waits for instructions, unless it gets the whole list at once", "Eight small programs. Launching one is drawn as long as running it. Illustrative.")
    x0, u = 150, 47.5

    def draw(i):
        t = min(i, total_a)
        for y, name, sub in ((86, "One by one", ""), (206, "Recorded list", "")):
            s.text(28, y + 4, name, 14.5, bold=True); s.text(28, y + 32, "processor", 12.5, C.INK2); s.text(28, y + 66, "chip", 12.5, C.INK2)
            for q in (y + 16, y + 50):
                s.rect(x0, q, total_a * u, 24, C.PANEL, r=4)
        for j in range(n):
            a = j * (L + R)
            if t > a:
                s.rect(x0 + a * u, 102, min(L, t - a) * u - 1, 24, C.INK3, r=3); s.rect(x0 + a * u, 136, min(L, t - a) * u - 1, 24, C.TINT[C.WAIT], C.WAIT, 1, 3)
            if t > a + L:
                s.rect(x0 + (a + L) * u, 136, min(R, t - a - L) * u - 1, 24, C.COMPUTE, r=3); s.text(x0 + (a + L + .5) * u, 153, str(j + 1), 12.5, "#ffffff", True, "middle")
        if t > 0:
            s.rect(x0, 222, min(L, t) * u - 1, 24, C.INK3, r=3); s.rect(x0, 256, min(L, t) * u - 1, 24, C.TINT[C.WAIT], C.WAIT, 1, 3)
        for j in range(n):
            if t > L + j:
                s.rect(x0 + (L + j) * u, 256, u - 1, 24, C.COMPUTE, r=3); s.text(x0 + (L + j + .5) * u, 273, str(j + 1), 12.5, "#ffffff", True, "middle")
        if t >= total_b:
            s.text(x0 + total_b * u + 12, 273, "✓ done after 9", 13, C.INK, True)
        if t >= total_a:
            s.text(x0 + total_a * u, 180, "✓ done after 16", 13, C.INK, True, "end")
        s.path(f"M{x0 + t * u:.1f},96 L{x0 + t * u:.1f},168 M{x0 + min(t, total_b) * u:.1f},216 L{x0 + min(t, total_b) * u:.1f},288", C.INK, 1.2, "3 3")
    s.frames(draw, 19, .6)
    s.legend([(C.INK3, "launching"), (C.WAIT, "chip waits"), (C.COMPUTE, "chip computes")], x0, 316)
    s.source("Source: schematic of CUDA graphs as described in NVIDIA's and vLLM's documentation, December 2026. Times are illustrative.")
    s.save("anim/kernel-launch.svg")


if __name__ == "__main__":
    before_after(); animation()
