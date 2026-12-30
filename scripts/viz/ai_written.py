"""Pictures for card 2.16, AI-written inference software."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import palette as C
from svgkit import SVG


def before_after():
    s = SVG(960, 404, "An engineer tunes by hand, and a model searches in a loop", "Before: an engineer writes a kernel, tests it and times it, a few versions a week. After: a model writes many versions, an automatic checker rejects wrong or slow ones, and the best result goes back to the model. A person still sets the test and reviews the result.")
    s.heading("From a craft to a search", "The model is one half of the idea. The other half is a checker that is fast and hard to fool")
    s.text(28, 92, "Before: a person tunes by hand", 14.5, bold=True)
    for i, (t, b) in enumerate([("Engineer writes", "one version"), ("Runs the tests", "is it right?"), ("Times it", "is it fast?"), ("Thinks", "and tries again")]):
        s.box(28 + i * 231, 106, 180, 58, t, b, C.INK, size=13.5, body_size=12)
        if i < 3:
            s.line(210 + i * 231, 135, 256 + i * 231, 135, arrow=True)
    s.path("M811,166 C811,186 118,186 118,167", C.INK2, 1.5, arrow=True)
    s.text(28, 226, "After: a model writes, a machine judges", 14.5, bold=True)
    s.box(28, 240, 180, 66, "Person", "sets the goal and the test", C.INK, size=13.5, body_size=12); s.line(210, 273, 256, 273, arrow=True)
    s.box(259, 240, 180, 66, "Model writes", "many versions", C.COMPUTE, size=13.5, body_size=12); s.line(441, 273, 487, 273, arrow=True)
    s.box(490, 240, 180, 66, "Automatic checker", "right? then: how fast?", C.GOOD, size=13.5, body_size=12); s.line(672, 273, 718, 273, arrow=True)
    s.box(721, 240, 180, 66, "Person reviews", "before it ships", C.INK, size=13.5, body_size=12)
    s.path("M580,308 C580,338 349,338 349,309", C.GOOD, 2, arrow=True); s.text(464, 350, "scores and errors go back, hundreds of times", 12.5, C.INK2, anchor="middle")
    s.source("Source: schematic, this repo, after AlphaEvolve (May 2025) and KernelBench (February 2025).")
    s.save("svg/aiw-before-after.svg")


def animation():
    tries = [(20, "ok"), (34, "ok"), (55, "wrong"), (41, "ok"), (30, "ok"), (96, "cheat"), (58, "ok"), (72, "ok")]
    s = SVG(960, 400, "A search finds faster versions, and a checker must catch the ones that cheat", "Eight versions of a kernel are tried in turn. Bars show their speed. Wrong versions are rejected. One is far faster because it reused the reference answer and did no work, and the checker rejects it too. The best honest version rises from 20 to 72.")
    s.heading("The best version rises, and the best-looking one was a cheat", "Bars: speed of each version. Only versions that pass the check count")

    def draw(i):
        best = 0
        for k in range(8):
            x = 60 + k * 108; s.text(x + 40, 330, f"try {k + 1}", 12.5, C.INK2, anchor="middle")
            if k > i:
                s.rect(x, 308, 80, 2, C.GRID, r=1); continue
            v, st = tries[k]; c = C.GOOD if st == "ok" else C.BAD; h = v * 2.05
            s.rect(x, 310 - h, 80, h, c if st == "ok" else C.TINT[c], c, 1.4, 4, "" if st == "ok" else "5 4"); s.text(x + 40, 310 - h - 7, f"{v}" if st == "ok" else "✕", 13, bold=True, anchor="middle")
            if st == "ok":
                best = max(best, v)
        y = 310 - best * 2.05; s.line(52, y, 924, y, C.INK2, 1.5, "6 4"); s.text(924, 92, f"best so far: {best}", 14, bold=True, anchor="end")
        v, st = tries[i]; s.rect(28, 344, 904, 32, C.PANEL)
        s.text(42, 365, {"ok": f"Right answers, speed {v}." + (" A new best." if v == best and v not in [t[0] for t in tries[:i]] else " Not better than before."), "wrong": "Fast, but the numbers are wrong. Rejected.", "cheat": "Very fast: it copied the reference answer instead of computing it. A good checker looks for this."}[st], 14)
    s.frames(draw, 8, 1.5)
    s.source("Source: schematic, this repo. The cheat follows the case that Sakana AI described and corrected in February 2025. Speeds are illustrative.")
    s.save("anim/aiw-search.svg")


if __name__ == "__main__":
    before_after(); animation()
