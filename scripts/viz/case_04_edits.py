"""Pictures for case 2.19.4, speculative edits. Numbers come from scripts/calc/speculative_edits.py and data/."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "calc"), str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import card_charts as CC
import speculative_edits as T
from timeline import column_timeline
from svgkit import SVG


def loop():
    s = SVG(960, 356, "How speculative edits work", "The old file serves as the guess. The model checks a long chunk at once. Where the text matches, the chunk is kept. At the first difference the model writes word by word until its text matches the old file again, and then the copying resumes.")
    s.heading("The old file is the guess", "Merging a change into a file: most lines stay as they are")
    old = [("def total(items):", 0), ("    s = 0", 0), ("    for i in items:", 0), ("        s += i.price", 1), ("    return s", 0)]
    new = [("def total(items):", 0), ("    s = 0", 0), ("    for i in items:", 0), ("        s += i.price * i.count", 1), ("    return s", 0)]
    s.text(28, 90, "Old file: the guess", 13.5, bold=True); s.text(372, 90, "New file: what the model writes", 13.5, bold=True)
    for k, ((a, x), (b, _)) in enumerate(zip(old, new)):
        y = 100 + k * 34; s.rect(28, y, 270, 29, C.TINT[C.DRAFT], C.DRAFT, 1.1, 4); s.text(40, y + 19, a.replace(" ", "\u00a0"), 12.5, mono=True)
        c = C.BAD if x else C.GOOD; s.rect(372, y, 300, 29, C.TINT[c], c, 1.1, 4); s.text(384, y + 19, b.replace(" ", "\u00a0"), 12.5, mono=True); s.line(301, y + 14, 369, y + 14, c, 1.6, "" if not x else "4 3", arrow=not x)
    for y, h, t, b, c in ((100, 97, "1. Copy", "Three lines checked in one pass, all kept", C.GOOD), (202, 29, "", "2. Miss: written word by word", C.BAD), (236, 29, "", "3. It matches again: copy on", C.GOOD)):
        s.box(700, y, 232, h, t, b, c, size=13.5, body_size=12)
    s.text(28, 300, "The result is exactly what the model would have written without the guess, at a temperature of zero.", 12.5, C.INK2)
    s.source("Source: schematic, this repo, after Cursor's post of 14 May 2024 and the method published in June 2021 for grammar correction.")
    s.save("svg/edit-loop.svg")


def speeds():
    it = [("Fine-tuned Llama 3 70B with speculative edits", T.ON, C.GOOD), ("GPT-4o writing only the changes, not on the chart", T.GPT4O_DIFF, C.BAD), ("Claude 3 Opus writing only the changes", T.OPUS_DIFF, C.WAIT), ("GPT-4 Turbo with speculative edits", T.TURBO_SPEC, C.COMPUTE), ("The same Llama without", T.OFF, C.WAIT), ("GPT-4 Turbo without", T.TURBO, C.WAIT)]
    CC.hbars("charts/edit-speeds.svg", "Thirteen times against itself, 1.4 times against the rival in a footnote", "Characters of the finished file for each second of waiting", it, "Source: Cursor, 14 May 2024, read from its charts and text, grade D: chips, load and precision not stated.", fmt="{:,.0f}", left=.42)


def changed():
    x = (0, .02, .05, .1, .25, .5, 1); v = [T.rewrite(q) for q in x]
    fig, ax = K.figure("The trick lives from the lines that do not change", "Speed-up over writing the whole file, by the share that must be written anew. Our model", h=4.0, left=.05, bottom=.16, right=.97, top=.80)
    for i, (q, y) in enumerate(zip(x, v)):
        ax.bar(i, y, width=.62, color=C.GOOD if q <= .05 else C.COMPUTE); ax.text(i, y + .7, f"{y:.0f}×" if y >= 10 else f"{y:.1f}×", ha="center", fontweight="bold")
    ax.set_xticks(range(len(x)), [f"{q:.0%}" for q in x]); ax.set_ylim(0, 41); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.text(2.35, 24, "Cursor's 13 times fits a file\nof which 5% is new", fontsize=10.5, color=C.INK2)
    K.save(fig, "charts/edit-changed.svg", "Source: scripts/calc/speculative_edits.py, December 2026, a model: 4,000 tokens, guesses of 64 tokens, 0.7 s of reading.", "Speed-up by share of new text", "; ".join(f"{q:.0%}: {y:.1f}" for q, y in zip(x, v)))


def baseline():
    CC.hbars("charts/edit-baseline.svg", "The slow version was not a weak rival", "Tokens a second for one user, a model with 70 billion weights in 16 bits", [("Formula, 8 A100, from Cursor's post of July 2023", T.server(8), C.WAIT), ("The version without the trick, May 2024", T.OFF / T.CHARS, C.COMPUTE)], "Source: Cursor, 20 July 2023 and 14 May 2024; scripts/calc/speculative_edits.py. The formula gives 18.6 for 2 chips, measured were 19.1.", fmt="{:.0f}", left=.42, h=2.5)


def life():
    P, E, X, M = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/edit-life.svg", "Invented, famous, copied, and no longer needed", "Blue: paper. Green: product. Orange: money. Red: replaced or ended.", "Timeline from June 2021 to January 2027.",
                    [("ms-sd-sad21", "The same loop, for grammar", P), ("e04-ms-apply24", "Cursor: 1,000 tokens a second", E), ("e04-ms-fwapi24", "Fireworks opens it to others", E), ("e04-ms-predicted24", "OpenAI: Predicted Outputs", E), ("e04-ms-zeta25", "Zed uses it, too", E), ("e04-ms-gpt41-25", "GPT-4.1 learns to write changes", X),
                     ("e04-ms-sr25", "Cursor adds search and replace", X), ("e04-ms-spacex26", "SpaceX completes the purchase of Cursor", M), ("e04-ms-predend26", "OpenAI announces the end of its version", X)],
                    "Source: data/milestones.csv: papers, posts, changelogs and filings, 2021 to 2026.")


if __name__ == "__main__":
    loop(); speeds(); changed(); baseline(); life()
