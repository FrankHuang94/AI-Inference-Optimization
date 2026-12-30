"""Pictures for card 2.15, structured output, tool calls and agents."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import palette as C
from svgkit import SVG


def before_after():
    s = SVG(960, 392, "The model picks freely, or only from what the format allows", "The model has written an opening brace, the word temp and a colon. Before: any next token is possible, and the likeliest is a word that breaks the format. After: tokens that would break the format are crossed out, and the model picks the best of the rest.")
    s.heading("Cross out what would break the format, then let the model choose", "The model must fill in a form. It has written {\"temp\": and now picks the next piece of text")
    opts = [("about", .46, False), ("21", .31, True), ("\"warm\"", .12, False), ("null", .06, False), ("-", .05, True)]
    for k, (x, t) in enumerate(((28, "Before: anything goes"), (500, "After: only a number is allowed here"))):
        s.text(x, 92, t, 14.5, bold=True)
        for i, (w, p, ok) in enumerate(opts):
            y = 108 + i * 38; off = k == 1 and not ok; pick = (k == 0 and i == 0) or (k == 1 and i == 1)
            s.rect(x, y, 432, 32, C.TINT[C.GOOD] if pick and k else C.TINT[C.BAD] if pick else C.PANEL, (C.GOOD if k else C.BAD) if pick else "none", 1.6)
            s.text(x + 12, y + 21, w, 14, C.INK3 if off else C.INK, pick, mono=True)
            s.rect(x + 130, y + 9, 230 * p / .46, 14, C.TINT[C.WAIT] if off else C.COMPUTE, r=3)
            s.text(x + 420, y + 21, "✕ not allowed" if off else ("picked" if pick else ""), 12.5, C.INK2, anchor="end")
        s.rect(x, 306, 432, 34, C.PANEL); s.text(x + 14, 328, '{"temp": about ...' if k == 0 else '{"temp": 21 ...', 14, C.INK, mono=True); s.text(x + 420, 328, "✕ program fails" if k == 0 else "✓ program reads it", 13, C.INK, True, "end")
    s.text(28, 362, "Bars: how likely the model finds each piece. Real models choose among 100,000 or more.", 12.5, C.INK2)
    s.source("Source: schematic, this repo, after Willard and Louf (arXiv 2307.09702, July 2023). Probabilities are illustrative.")
    s.save("svg/struct-before-after.svg")


def animation():
    toks = [('{"', 0), ('city', 0), ('": "', 0), ('Par', 1), ('is', 1), ('", "', 0), ('days', 0), ('": ', 0), ('3', 1), ('}', 0)]
    s = SVG(960, 330, "Much of a form is already decided", "A tool call is written piece by piece. Gray pieces are forced by the format, so no choice is needed. Blue pieces are chosen by the model. Of ten pieces, three are real choices.")
    s.heading("In a tool call, most of the text is not a choice", "Gray: the format allows only one way to go on. Blue: the model decides")

    def draw(i):
        x = 60
        for k, (t, free) in enumerate(toks[:i + 1]):
            w = 26 + len(t) * 11; s.rect(x, 110, w, 54, C.COMPUTE if free else C.TINT[C.WAIT], C.COMPUTE if free else C.WAIT, 1.4, 6); s.text(x + w / 2, 144, t, 16, "#ffffff" if free else C.INK, True, "middle", mono=True); x += w + 6
        f = sum(q for _, q in toks[:i + 1]); s.rect(28, 196, 904, 34, C.PANEL)
        s.text(42, 218, "Forced by the format. Nothing to decide." if not toks[i][1] else "A real choice. The model has to run.", 14)
        s.text(60, 266, f"forced: {i + 1 - f}", 14, bold=True); s.rect(150, 254, 40 * (i + 1 - f) + 1, 16, C.WAIT, r=3); s.text(560, 266, f"chosen: {f}", 14, bold=True); s.rect(660, 254, 40 * f + 1, 16, C.COMPUTE, r=3)
    s.frames(draw, len(toks), 1.0)
    s.source("Source: schematic, this repo, after the jump-forward idea of SGLang (February 2024). Most engines still run the model for forced pieces; see the card.")
    s.save("anim/struct-forced.svg")


if __name__ == "__main__":
    before_after(); animation()
