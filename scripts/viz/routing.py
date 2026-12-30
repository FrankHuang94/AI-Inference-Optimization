"""Pictures for card 2.11, scheduling and cache-aware routing."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import palette as C
from svgkit import SVG


def servers(s, x, y, held, hot=None, load=None, w=196):
    for i, h in enumerate(held):
        yy = y + i * 62
        s.rect(x, yy, w, 52, C.PANEL, C.INK3, 1.2); s.text(x + 10, yy + 20, f"server {i + 1}", 12.5, bold=True)
        for k, n in enumerate(h):
            s.rect(x + 10 + k * 46, yy + 27, 42, 19, C.MEMORY if hot and n == hot[0] and i == hot[1] else C.TINT[C.MEMORY], C.MEMORY, 1.2, 4); s.text(x + 31 + k * 46, yy + 41, n, 11.5, "#ffffff" if hot and n == hot[0] and i == hot[1] else C.INK, True, "middle")
        if load is not None:
            for k in range(load[i]):
                s.circle(x + w - 14 - k * 13, yy + 16, 4.6, C.COMPUTE)


def before_after():
    s = SVG(960, 390, "A router that takes turns, and a router that knows where the notes are",
            "Before: the next step of agent A is sent to server 2 because it is its turn. Its notes are on server 1, so 100,000 tokens are read again. After: the router compares stored notes with waiting lines and sends the step to server 1, where only 2,000 tokens are new.")
    s.heading("The same request, sent to the wrong server and to the right one", "Agent A sends its next step: 98,000 tokens that were seen before, and 2,000 new ones")
    held = [["A", "D"], ["B", "E"], ["C", "F"]]
    for k, (x0, t, to, txt, c) in enumerate([(28, "Before: servers take turns", 1, "100,000 tokens to read", C.BAD), (500, "After: look for the notes first", 0, "2,000 tokens to read", C.GOOD)]):
        s.text(x0, 92, t, 14.5, bold=True); s.box(x0, 170, 96, 56, "Agent A", "next step", C.COMPUTE, size=13, body_size=12)
        s.box(x0 + 126, 170, 80, 56, "Router", "", C.INK, size=13); s.line(x0 + 98, 198, x0 + 124, 198, arrow=True)
        servers(s, x0 + 236, 110, held, ("A", 0)); s.path(f"M{x0 + 208},198 C{x0 + 222},198 {x0 + 214},{136 + to * 62} {x0 + 234},{136 + to * 62}", c, 2.6, arrow=True)
        s.rect(x0, 306, 432, 34, C.TINT[c], c, 1.4); s.text(x0 + 216, 328, ("✕ " if c == C.BAD else "✓ ") + txt, 14, bold=True, anchor="middle")
    s.text(28, 360, "Green blocks: notes that a server still holds for a conversation.", 12.5, C.INK2)
    s.source("Source: schematic, this repo, December 2026. Text lengths are illustrative for a coding agent.")
    s.save("svg/route-before-after.svg")


def animation():
    s = SVG(960, 432, "A cache-aware router fills a hot server, and then has to look at the queue as well",
            "Requests arrive. First each goes to the server that holds its notes. Then many requests share the same notes on server 1 and its line grows. The router then weighs the saved reading against the waiting line and sends one to a free server, which gets its own copy of the notes.")
    s.heading("Follow the notes, but watch the waiting line", "Dots are requests waiting at each server. Blocks are stored notes")
    F = [([["A"], ["B"], ["C"]], [0, 0, 0], None, None, "Three servers, each with notes for one customer's instructions."),
         ([["A"], ["B"], ["C"]], [1, 0, 0], "A", 0, "A request with A's instructions goes to server 1. The notes are there."),
         ([["A"], ["B"], ["C"]], [1, 1, 0], "B", 1, "B's request goes to server 2, for the same reason."),
         ([["A"], ["B"], ["C"]], [5, 1, 0], "A", 0, "Customer A gets busy. Following the notes alone, everything lands on server 1."),
         ([["A"], ["B"], ["C"]], [6, 1, 0], "A", 0, "The line at server 1 now costs more time than reading A's text again."),
         ([["A"], ["B"], ["C", "A"]], [6, 1, 1], "A", 2, "So the next one goes to server 3, which reads the text once and keeps the notes."),
         ([["A"], ["B"], ["C", "A"]], [4, 1, 3], "A", 2, "Two servers can now serve customer A. The line gets shorter.")]

    def draw(i):
        held, load, who, to, msg = F[i]
        s.box(296, 180, 118, 66, "Router", "saved reading − waiting", C.INK, size=13, body_size=11)
        servers(s, 560, 96, held, (who, to) if who else None, load, 300)
        if who:
            s.box(90, 186, 120, 56, f"request {who}", "", C.COMPUTE, size=14); s.line(212, 214, 293, 214, arrow=True)
            s.path(f"M416,214 C480,214 480,{122 + to * 62} 557,{122 + to * 62}", C.GOOD if i != 4 else C.BAD, 2.6, arrow=True)
        s.rect(28, 330, 904, 34, C.PANEL); s.text(42, 352, msg, 14)
    s.frames(draw, len(F), 1.9)
    s.legend([(C.COMPUTE, "request waiting"), (C.MEMORY, "stored notes")], 28, 392)
    s.source("Source: schematic of the scoring rules in llm-d, NVIDIA Dynamo and SGLang's router, December 2026.")
    s.save("anim/route-hot-spot.svg")


if __name__ == "__main__":
    before_after(); animation()
