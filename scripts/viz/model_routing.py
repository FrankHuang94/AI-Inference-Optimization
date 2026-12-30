"""Pictures for card 2.12, model routing, cascades and smaller models."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import palette as C
from svgkit import SVG


def before_after():
    s = SVG(960, 400, "One model for everything, a router, and a cascade",
            "Before: all ten questions go to the large model. Router: a small judge reads each question and sends seven to a small model and three to the large one. Cascade: all ten go to the small model first, and three answers that look weak are done again by the large one.")
    s.heading("Three ways to answer ten questions", "Dots are questions. Orange bars: relative cost, with a small model at a tenth of the price")
    cols = [("Before: large model for all", [("large", 10)], 100, "10 large"), ("Router: choose before answering", [("small", 7), ("large", 3)], 37, "3 large + 7 small"), ("Cascade: try small, then check", [("small", 10), ("large", 3)], 40, "3 large + 10 small")]
    for i, (t, ms, cost, sum_) in enumerate(cols):
        x = 28 + i * 308; w = 288; s.rect(x, 80, w, 262, C.PANEL); s.text(x + w / 2, 104, t, 14, bold=True, anchor="middle")
        for k, (m, n) in enumerate(ms):
            y = 122 + k * 74 if len(ms) > 1 else 152
            big = m == "large"; s.rect(x + 20, y, w - 40, 58, C.COMPUTE if big else C.TINT[C.COMPUTE], C.COMPUTE, 1.4, 8); s.text(x + 34, y + 24, f"{m} model", 13, "#ffffff" if big else C.INK, True)
            for d in range(n):
                s.circle(x + 40 + d * 21, y + 41, 6, "#ffffff" if big else C.COMPUTE)
            if i == 2 and k == 1:
                s.text(x + w - 34, y + 24, "3 weak answers again", 12, "#ffffff", anchor="end")
        s.rect(x + 20, 286, (w - 40) * cost / 100, 20, C.MONEY, r=4)
        s.text(x + 20, 328, f"cost {cost}: {sum_}", 13, bold=True)
    s.text(28, 366, "The judge itself costs a little, and it can be wrong. Neither is drawn here.", 12.5, C.INK2)
    s.source("Source: schematic and sum, this repo: a small model at one tenth of the price of the large one, equal text lengths.")
    s.save("svg/mroute-before-after.svg")


def animation():
    s = SVG(960, 392, "A cascade answers with the small model and passes on what it is unsure about",
            "Four questions arrive one by one. The small model answers each. A check accepts three answers. One is judged weak and goes to the large model. The meter shows the money spent against always using the large model.")
    s.heading("Try the small model, check, and pay for the large one only when needed", "Cost: small model 1, large model 10. The check is free here, which real checks are not")
    Q = [("Translate a menu", True), ("Sum up an email", True), ("Prove a theorem", False), ("Fix a typo", True)]
    F = []
    for k, (q, ok) in enumerate(Q):
        F += [(k, 1), (k, 2)] + ([] if ok else [(k, 3)])

    def draw(i):
        k, st = F[i]; q, ok = Q[k]
        s.box(28, 150, 170, 60, q, f"question {k + 1} of 4", C.INK, size=13.5, body_size=12)
        s.box(250, 150, 150, 60, "Small model", "cost 1", C.COMPUTE, size=14); s.line(200, 180, 247, 180, arrow=True)
        c = C.WAIT if st == 1 else C.GOOD if ok else C.BAD
        s.box(452, 150, 150, 60, "Check", "" if st == 1 else "✓ good enough" if ok else "✕ not sure", c, size=14); s.line(402, 180, 449, 180, arrow=True)
        s.box(700, 90, 200, 56, "Large model", "cost 10", C.COMPUTE, size=14, fill=C.COMPUTE if False else (C.TINT[C.COMPUTE] if st == 3 else "#ffffff"), dash="" if st == 3 else "5 4")
        s.box(700, 214, 200, 56, "Answer to the user", "", C.GOOD, size=14, fill=C.TINT[C.GOOD] if st > 1 and (ok or st == 3) else "#ffffff", dash="" if st > 1 and (ok or st == 3) else "5 4")
        if st >= 2 and ok:
            s.path("M604,180 C650,180 650,242 697,242", C.GOOD, 2.4, arrow=True)
        if st == 3:
            s.path("M604,180 C650,180 650,118 697,118", C.BAD, 2.4, arrow=True); s.line(800, 148, 800, 211, C.GOOD, 2.4, arrow=True)
        spent = sum(1 + (0 if a else 10) for _, a in Q[:k]) + 1 + (10 if st == 3 else 0); full = 10 * (k + 1)
        s.text(28, 306, f"spent {spent}", 13, bold=True); s.rect(110, 293, spent * 17, 18, C.MONEY, r=4)
        s.text(28, 336, f"all large {full}", 13); s.rect(110, 323, full * 17, 18, C.TINT[C.MONEY], C.MONEY, 1.2, 4)
    s.frames(draw, len(F), 1.3)
    s.source("Source: schematic of a cascade after FrugalGPT (arXiv 2305.05176, May 2023). Questions and prices are illustrative.")
    s.save("anim/mroute-cascade.svg")


if __name__ == "__main__":
    before_after(); animation()
