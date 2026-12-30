"""Pictures for technique card 2.3. Data: workloads.csv, prices.csv, benchmarks.csv, milestones.csv; formulas from labs/prefix-cache/lab.py."""
import importlib.util
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K

_s = importlib.util.spec_from_file_location("lab", K.ROOT / "labs/prefix-cache/lab.py")
lab = importlib.util.module_from_spec(_s); _s.loader.exec_module(lab)


def before_after():
    s = SVG(960, 372, "Three requests with the same opening, without and with a prefix cache",
            "Three requests start with the same instructions and tools. Without a cache all of the text is read three times. With a cache the first request reads it once and the others read only their own ending.")
    s.heading("Read the common opening once", "Three requests to the same assistant. Width is the number of tokens.")
    parts = [("instructions and tools", 420), ("file A", 130), ("question 1", 90)], [("instructions and tools", 420), ("file A", 130), ("question 2", 90)], [("instructions and tools", 420), ("question 3", 100)]
    for top, title, cached in ((86, "Before: everything is read every time", False), (226, "After: matching openings are looked up", True)):
        s.text(28, top, title, 14, bold=True)
        for r, row in enumerate(parts):
            x, y, same = 118, top + 12 + r * 34, True
            s.text(28, y + 19, f"request {r + 1}", 12.5, C.INK2); new = 0
            for j, (t, w) in enumerate(row):
                hit = cached and r > 0 and t in [q[0] for q in parts[0]] and same
                same = same and hit; new += 0 if hit else w
                s.rect(x, y, w - 3, 27, C.TINT[C.MEMORY] if hit else C.COMPUTE, C.MEMORY if hit else "none", 1.4, 4)
                s.text(x + w / 2 - 1, y + 18, t, 12, C.INK if hit else "#ffffff", not hit, "middle"); x += w
            s.text(772, y + 19, f"reads {round(new / 640 * 100)}%", 13, C.INK, True)
    s.legend([(C.COMPUTE, "read: arithmetic on the chip"), (C.MEMORY, "found in the cache")], 520, 86 - 24 + 24)
    s.source("Source: schematic, December 2026. 100% is the whole first request.")
    s.save("svg/prefix-before-after.svg")


def animation():
    s = SVG(960, 420, "A prefix tree grows, is reused, and drops its least used end",
            "Request 1 is read and stored as a chain of blocks. Request 2 shares the first two blocks, so it reads only one new block. Request 3 shares one block. When memory is full, the end that was unused for longest is dropped, and the shared start stays.")
    s.heading("The notes form a tree. Shared openings are stored once", "Each box is a block of text. Memory holds six blocks in this example.")
    pos = {"A": (60, 190, "Instructions"), "B": (250, 130, "File A"), "C": (440, 90, "Question 1"), "D": (440, 170, "Question 2"), "E": (250, 266, "Question 3"), "F": (440, 266, "Answer, file B"), "G": (630, 266, "Question 4")}
    parent = {"B": "A", "C": "B", "D": "B", "E": "A", "F": "E", "G": "F"}
    frames = [([], [], None, "The cache is empty."),
              ([], ["A", "B", "C"], None, "Request 1: nothing matches. Three blocks are read and kept."),
              (["A", "B"], ["D"], None, "Request 2 has the same opening. Two blocks are found, one is read."),
              (["A"], ["E"], None, "Request 3 shares only the instructions. One found, one read."),
              (["A", "E"], ["F"], None, "Its next step sends everything again. Two found, one read. Memory is now full."),
              (["A", "E", "F"], ["G"], "C", "The next step needs room. The end unused for longest, question 1, is dropped."),
              ([], [], None, "The instructions stay, because every request uses them.")]

    def draw(i):
        have = set()
        for a, (hit, new, drop, _) in enumerate(frames[:i + 1]):
            have |= set(new)
            if drop and (a < i):
                have.discard(drop)
        hit, new, drop, msg = frames[i]
        for k in have:
            if k in parent:
                (x1, y1, _), (x2, y2, _) = pos[parent[k]], pos[k]
                s.path(f"M{x1 + 160},{y1 + 24} C{x1 + 176},{y1 + 24} {x2 - 18},{y2 + 24} {x2 - 2},{y2 + 24}", C.WAIT, 1.8)
        for k in sorted(have):
            x, y, t = pos[k]
            if k == drop:
                s.rect(x, y, 160, 48, C.TINT[C.BAD], C.BAD, 1.8, 8, "5 4"); s.text(x + 80, y + 21, t, 13, bold=True, anchor="middle"); s.text(x + 80, y + 38, "✕ dropped", 12, C.INK2, anchor="middle")
            elif k in new:
                s.rect(x, y, 160, 48, C.COMPUTE, r=8); s.text(x + 80, y + 21, t, 13, "#ffffff", True, "middle"); s.text(x + 80, y + 38, "read now", 12, "#ffffff", anchor="middle")
            else:
                s.rect(x, y, 160, 48, C.MEMORY if k in hit else C.TINT[C.MEMORY], C.MEMORY, 1.6, 8); s.text(x + 80, y + (21 if k in hit else 29), t, 13, "#ffffff" if k in hit else C.INK, True, "middle")
                if k in hit:
                    s.text(x + 80, y + 38, "✓ found", 12, "#ffffff", anchor="middle")
        s.rect(28, 336, 904, 34, C.PANEL); s.text(42, 358, msg, 14)
        n = len(have) - (1 if drop else 0)
        s.text(932, 88, f"{n} of 6 blocks used", 13, C.INK2, anchor="end")
    s.frames(draw, len(frames), 1.8)
    s.source("Source: schematic of the tree in the SGLang paper (arXiv 2312.07104, 2023) with least-recently-used eviction. Text is illustrative.")
    s.save("anim/prefix-tree.svg")


if __name__ == "__main__":
    before_after(); animation()
