"""Pictures for card 2.14, multimodal and media generation."""
import random
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import palette as C
from svgkit import SVG

W, H = 18, 12


def scene(c, r):
    """A small landscape: sky, sun, hill. Returns red, green, blue from 0 to 255."""
    if (c - 13) ** 2 + (r - 3) ** 2 <= 4:
        return (244, 178, 60)
    top = 7.2 - 2.6 * (1 - ((c - 6) / 7) ** 2) if abs(c - 6) < 7 else 7.6
    if r >= top + 1.2:
        return (52, 140, 82)
    if r >= top:
        return (96, 176, 110)
    return (150 + r * 8, 196 + r * 5, 236)


NOISE = random.Random(3)
NOISE = [[(NOISE.randrange(40, 230),) * 3 for _ in range(W)] for _ in range(H)]


def picture(s, x, y, clean, px=8):
    """clean: 0 is pure noise, 1 the finished picture."""
    s.rect(x - 2, y - 2, W * px + 4, H * px + 4, "#ffffff", C.INK3, 1, 3)
    for r in range(H):
        for c in range(W):
            v = [round(a * clean + b * (1 - clean)) for a, b in zip(scene(c, r), NOISE[r][c])]
            s.raw(f'<path d="M{x + c * px:g},{y + r * px:g}h{px + .3:g}v{px + .3:g}h-{px + .3:g}" fill="#{v[0]:02x}{v[1]:02x}{v[2]:02x}"/>')


def before_after():
    s = SVG(960, 396, "Fifty small steps, and four large ones", "Both rows start from the same noise and end with the same kind of picture. Before: fifty passes of the whole network, each removing a little noise. After: a model trained to take larger steps needs four passes.")
    s.heading("An image model runs its whole network at every step. Train it to take fewer", "Each blue block is one pass of the whole network")
    for y, t, n, marks in ((86, "Before: 50 steps", 50, [0, .35, .7, 1]), (232, "After: 4 steps", 4, [0, .35, .7, 1])):
        s.text(28, y, t, 14.5, bold=True)
        xs = [28, 281, 534, 787]
        for k, (x, m) in enumerate(zip(xs, marks)):
            picture(s, x + 1, y + 14, m)
            if k < 3:
                a = x + W * 8 + 12; b = xs[k + 1] - 10; per = 17 if n == 50 else [1, 1, 2][k]; per = [17, 17, 16][k] if n == 50 else per
                for q in range(per):
                    s.rect(a + q * (b - a) / per if n == 50 else (a + b) / 2 - per * 12 + 2 + q * 24, y + 50, 3.6 if n == 50 else 20, 24, C.COMPUTE, r=1.5 if n == 50 else 4)
                s.text((a + b) / 2, y + 94, f"{per} passes" if per > 1 else "1 pass", 12.5, C.INK2, anchor="middle")
    s.source("Source: schematic, this repo, December 2026. A blurred drawing, not the output of a model. Step counts are typical of image models before and after step distillation.")
    s.save("svg/media-before-after.svg")


def animation():
    s = SVG(960, 330, "The same clock, fifty steps against four", "Two pictures form out of noise at the same time. The left one takes fifty passes and changes slowly. The right one takes four passes and is finished after a fraction of the time.")
    s.heading("Same clock, same network, fewer passes", "Time runs in passes of the network")
    T = [0, 1, 2, 3, 4, 15, 30, 50]

    def draw(i):
        t = T[i]
        for x, name, n in ((120, "50-step model", 50), (590, "4-step model", 4)):
            d = min(t, n); s.text(x, 90, name, 14.5, bold=True); picture(s, x, 102, d / n, 11)
            s.text(x, 256, f"pass {d} of {n}" + ("   ✓ done" if d == n else ""), 13.5, C.INK, True); s.rect(x, 266, 198, 12, C.PANEL, r=4); s.rect(x, 266, max(1, 198 * d / n), 12, C.GOOD if d == n else C.COMPUTE, r=4)
    s.frames(draw, len(T), 1.2)
    s.source("Source: schematic, this repo, December 2026. A blurred drawing, not the output of a model.")
    s.save("anim/media-steps.svg")


if __name__ == "__main__":
    before_after(); animation()
