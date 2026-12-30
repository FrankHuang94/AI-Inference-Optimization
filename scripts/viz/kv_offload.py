"""Pictures for technique card 2.5. Data: models.csv, benchmarks.csv, milestones.csv, prices.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K


def before_after():
    s = SVG(960, 396, "A user pauses: notes thrown away, or moved to slower memory",
            "Before: when the chip needs room, the notes of a waiting user are dropped, and the whole conversation is read again when the user returns. After: the notes move to processor memory or disk and are copied back.")
    s.heading("A pause no longer means starting over", "What happens to one user's notes while the user thinks, runs a test or has lunch")
    for y, t, after in ((86, "Before: notes live only in the chip's memory", False), (232, "After: notes move down to slower, cheaper memory", True)):
        s.text(28, y, t, 14, bold=True)
        s.box(28, y + 14, 190, 64, "User active", "notes on the chip", C.MEMORY, size=13.5)
        s.line(220, y + 46, 262, y + 46, arrow=True)
        if after:
            s.box(264, y + 14, 260, 64, "User pauses", "notes copied to processor memory, disk or network storage", C.NETWORK, size=13.5, body_size=12)
            s.line(526, y + 46, 568, y + 46, arrow=True)
            s.box(570, y + 14, 200, 64, "User returns", "notes copied back", C.NETWORK, size=13.5)
        else:
            s.box(264, y + 14, 260, 64, "User pauses", "✕ notes dropped to make room", C.BAD, size=13.5, dash="5 4")
            s.line(526, y + 46, 568, y + 46, arrow=True)
            s.box(570, y + 14, 200, 64, "User returns", "everything is read again", C.COMPUTE, size=13.5)
        s.line(772, y + 46, 802, y + 46, arrow=True)
        s.box(804, y + 14, 128, 64, "Next word", "sooner" if after else "late", C.GOOD if after else C.WAIT, size=13.5)
    s.source("Source: schematic, December 2026. Copying back wins only if the link is fast enough for the size of the notes.")
    s.save("svg/off-before-after.svg")


def animation():
    tiers = [("Chip memory", "fastest, dearest, tens to hundreds of GB", C.MEMORY), ("Processor memory", "about a hundred times slower to reach than chip memory", C.NETWORK), ("Local disk", "slower again, terabytes", C.NETWORK), ("Network storage", "shared by all machines", C.NETWORK)]
    frames = [([(0, "A"), (0, "B")], "Two users are active. Their notes are on the chip."), ([(0, "A"), (1, "B")], "B pauses. B's notes move to processor memory, and the seat is free."),
              ([(0, "A"), (0, "C"), (1, "B")], "C takes the free seat."), ([(0, "A"), (0, "C"), (2, "B")], "B is still away. The notes move down to disk."),
              ([(0, "A"), (0, "C"), (2, "B"), (3, "A")], "A copy of A's notes goes to shared storage, for other machines."), ([(0, "C"), (1, "A"), (0, "B"), (3, "A")], "B returns. The notes are copied up, and nothing is read again."),]
    s = SVG(960, 414, "Notes move down as a user goes quiet and come back up on return",
            "Four levels of memory. As user B pauses, B's notes move from the chip to processor memory and then to disk. When B returns the notes are copied back to the chip.")
    s.heading("Notes sink while a user is quiet and rise when they return", "Each block is one user's notes")

    def draw(i):
        at, msg = frames[i]
        for j, (t, sub, c) in enumerate(tiers):
            y = 82 + j * 62
            s.rect(28, y, 904, 52, C.TINT[c], c, 1.4); s.text(44, y + 22, t, 14, bold=True); s.text(44, y + 40, sub if j != 1 else "larger and cheaper; a few tens of GB a second", 12, C.INK2)
            for k, u in enumerate([u for q, u in at if q == j]):
                s.rect(440 + k * 130, y + 9, 118, 34, c, r=6); s.text(499 + k * 130, y + 31, f"user {u}", 13.5, "#ffffff", True, "middle")
        s.rect(28, 338, 904, 34, C.PANEL); s.text(42, 360, msg, 14)
    s.frames(draw, len(frames), 1.8)
    s.source("Source: schematic of the tiers offered by LMCache, SGLang HiCache, Dynamo and vLLM, December 2026.")
    s.save("anim/kv-offload-tiers.svg")


if __name__ == "__main__":
    before_after(); animation()
