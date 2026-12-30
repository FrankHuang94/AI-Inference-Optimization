"""Pictures for technique card 2.8. Data: curves.csv, benchmarks.csv, milestones.csv; model from labs/prefill-decode-split/lab.py."""
import importlib.util
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K

_s = importlib.util.spec_from_file_location("lab", K.ROOT / "labs/prefill-decode-split/lab.py")
lab = importlib.util.module_from_spec(_s); _s.loader.exec_module(lab)


def before_after():
    s = SVG(960, 376, "One machine for both jobs, or one group for each job",
            "Before: every machine reads prompts and writes answers, and the two jobs interrupt each other. After: one group reads prompts, sends the notes over the network, and another group writes the answers.")
    s.heading("Give each half of the job its own machines", "Reading is limited by arithmetic, writing by memory")
    s.text(28, 96, "Before: every machine does both", 14.5, bold=True)
    for i in range(3):
        s.rect(28 + i * 140, 112, 126, 78, C.PANEL, C.INK3); s.rect(38 + i * 140, 122, 106, 26, C.COMPUTE, r=4); s.text(91 + i * 140, 140, "read", 13, "#ffffff", True, "middle"); s.rect(38 + i * 140, 154, 106, 26, C.MEMORY, r=4); s.text(91 + i * 140, 172, "write", 13, "#ffffff", True, "middle")
    s.text(470, 136, "One user's long prompt stops everyone else's words.", 13.5, C.INK2, maxw=440); s.text(470, 160, "All chips, settings and batch sizes are a compromise.", 13.5, C.INK2, maxw=440)
    s.text(28, 232, "After: readers, a link, and writers", 14.5, bold=True)
    for i in range(2):
        s.rect(28 + i * 140, 248, 126, 60, C.COMPUTE, r=8); s.text(91 + i * 140, 283, "read", 14, "#ffffff", True, "middle")
    s.line(300, 278, 462, 278, C.NETWORK, 3, arrow=True); s.text(380, 266, "notes", 13, C.INK, True, "middle"); s.text(380, 298, "over the network", 12, C.INK2, anchor="middle")
    s.rect(470, 248, 126, 60, C.MEMORY, r=8); s.text(533, 283, "write", 14, "#ffffff", True, "middle")
    s.text(620, 268, "Words come at a steady pace.", 13.5, C.INK2, maxw=310); s.text(620, 292, "The two groups must be sized to match, and the notes must travel.", 13.5, C.INK2, maxw=312)
    s.source("Source: schematic after Splitwise (arXiv 2311.18677, 2023) and DistServe (arXiv 2401.09670, 2024).")
    s.save("svg/pd-before-after.svg")


def animation():
    n = 16
    mixed = ["w"] * 5 + ["r"] * 4 + ["w"] * 7                 # the long prompt arrives at step 5 and takes four steps to read
    chunk = ["w"] * 5 + ["h"] * 8 + ["w"] * 3                 # cut into pieces: every step carries some reading and runs slower
    s = SVG(960, 452, "A long prompt arrives while two users are being served",
            "Three ways to handle a long prompt that arrives at step five. If it is read in one go, the two users wait four steps. If it is cut into chunks, they keep getting words but at half speed for eight steps. With separate machines they are not disturbed.")
    s.heading("A long prompt arrives. What happens to users who are already reading?", "Each box is a word for the two waiting users. The arrival is marked. Illustrative.")
    x0, w = 206, 45.4
    lanes = [("Read in one go", "same machine", 86), ("Read in chunks", "same machine", 186), ("Split", "two machines", 286)]

    def draw(i):
        for name, sub, y in lanes:
            s.text(28, y + 22, name, 14.5, bold=True); s.text(28, y + 41, sub, 12, C.INK2)
        for j in range(min(i + 1, n)):
            x = x0 + j * w
            m = mixed[j]
            s.rect(x, 86, w - 4, 52, C.COMPUTE if m == "r" else C.MEMORY, r=4); s.text(x + w / 2 - 2, 117, "stop" if m == "r" else "word", 12, "#ffffff", True, "middle")
            if chunk[j] == "h":
                s.rect(x, 186, w - 4, 26, C.COMPUTE, r=4); s.rect(x, 214, w - 4, 24, C.MEMORY, r=4)
                if (j - 5) % 2:
                    s.text(x + w / 2 - 2, 230, "word", 12, "#ffffff", True, "middle")
            else:
                s.rect(x, 186, w - 4, 52, C.MEMORY, r=4); s.text(x + w / 2 - 2, 217, "word", 12, "#ffffff", True, "middle")
            s.rect(x, 314, w - 4, 26, C.MEMORY, r=4); s.text(x + w / 2 - 2, 331, "word", 12, "#ffffff", True, "middle")
            if 5 <= j < 9:
                s.rect(x, 284, w - 4, 26, C.COMPUTE, r=4)
            if j == 9:
                s.rect(x, 284, w - 4, 26, C.NETWORK, r=4); s.text(x + w / 2 - 2, 301, "send", 12, "#ffffff", True, "middle")
            if j >= 10:
                s.rect(x, 284, w - 4, 26, C.PANEL, C.GRID, 1, 4)
        if i >= 5:
            s.path(f"M{x0 + 5 * w - 2},78 L{x0 + 5 * w - 2},348", C.INK, 1.4, "4 3")
        a, b, c = (sum(1 for j in range(min(i + 1, n)) if mixed[j] == "w"), sum(1 if chunk[j] == "w" else .5 for j in range(min(i + 1, n))), min(i + 1, n))
        s.rect(28, 366, 904, 34, C.PANEL); s.text(42, 388, f"Words so far for each waiting user:  one go {a}   ·   chunks {int(b)}   ·   split {c}", 14, bold=True)
        s.legend([(C.COMPUTE, "reading the long prompt"), (C.MEMORY, "writing"), (C.NETWORK, "moving notes")], 28, 422)
    s.frames(draw, n + 2, .75)
    s.source("Source: schematic after Sarathi (arXiv 2308.16369) and DistServe (arXiv 2401.09670). Split uses twice the machines here, so compare smoothness, not output.")
    s.save("anim/prefill-interference.svg")


if __name__ == "__main__":
    before_after(); animation()
