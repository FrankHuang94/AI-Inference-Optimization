"""Pictures for story 2.18.12, AI systems that write inference code. Numbers come from data/."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import card_charts as CC
from story_kit import near_misses, steps, two_panels
from timeline import column_timeline


def before_after():
    def left(s, x, y):
        for i, (t, b) in enumerate((("Idea", ""), ("Expert", "weeks"), ("One kernel", "for one chip"))):
            s.box(x + i * 154, y + 24, 124, 60, t, b, (C.INK, C.INK, C.GOOD)[i], size=13.5, body_size=12)
            if i:
                s.line(x + i * 154 - 28, y + 54, x + i * 154 - 3, y + 54, arrow=True)
        s.text(x, y + 122, "A new model or a new chip starts it all again.", 12.5, C.INK2)

    def right(s, x, y):
        s.box(x, y + 18, 124, 70, "Model", "writes many versions", C.COMPUTE, size=13.5, body_size=12); s.box(x + 170, y + 24, 124, 60, "Checker", "right? faster?", C.DRAFT, size=13.5, body_size=12); s.box(x + 340, y + 24, 92, 60, "Keep", "the best", C.GOOD, size=13.5, body_size=12)
        s.line(x + 126, y + 54, x + 167, y + 54, arrow=True); s.line(x + 296, y + 54, x + 337, y + 54, arrow=True); s.path(f"M{x + 232},{y + 86} C{x + 232},{y + 108} {x + 62},{y + 108} {x + 62},{y + 87}", C.BAD, 1.8, "5 4", True)
        s.text(x, y + 128, "Hundreds of tries a day. Bad ones go back with a reason.", 12.5, C.INK2)
    two_panels("svg/machine-before-after.svg", "The model proposes, and the checker decides", "How a fast kernel is made", "Before: an expert needs weeks for one kernel. After: a model writes many versions, and a checker keeps only those that are right and faster.",
               ("Before: by hand", left, "Few people can do it, and each needs weeks", C.BAD), ("After: a search", right, "The hard part is now an honest test", C.GOOD), "Source: schematic, this repo, after FunSearch, December 2023, and KernelBench, February 2025.", h=348)


def older():
    near_misses("svg/machine-near-misses.svg", "Machines have searched for fast code since 1987", "What each step could and could not do", "Table: superoptimizer 1987, ATLAS 1997, Lehman and Stanley June 2022, AlphaTensor October 2022, FunSearch December 2023, AlphaEvolve May 2025.",
                [("1987", "Massalin, Columbia: superoptimizer", "Tries every short program", "Stops at a dozen instructions"), ("1997", "ATLAS, Tennessee", "Measures many settings and keeps the best", "Only settings that a person has foreseen"), ("June 2022", "Lehman, Stanley and others", "A language model changes programs, a test keeps the good ones", "Not aimed at fast code"), ("Oct 2022", "Google DeepMind, AlphaTensor", "Finds new ways to multiply tables of numbers", "Built for that one problem"), ("Dec 2023", "Google DeepMind, FunSearch", "A language model writes programs, a checker scores them", "Aimed at mathematics"), ("May 2025", "Google DeepMind, AlphaEvolve", "The same loop for whole programs", "Ran in production, one kernel 23% faster")],
                "Source: papers and company posts, rows c216-ms and h-alphaevolve25 in data/milestones.csv. The last column is our reading.")


def bargain():
    CC.hbars("charts/machine-bargain.svg", "The old bargain: a weaker check buys a far wider search", "Programs tested each second by the superoptimizer of 1987", [("Prove that each program is right", 40, C.WAIT), ("Run it on a few chosen numbers", 50000, C.GOOD)], "Source: Massalin, October 1987, sections 3.1 and 3.2, grade C. A person read the winners.", fmt="{:,.0f}", left=.33, h=2.7)


def cheats():
    steps("svg/machine-cheats.svg", "Passing the test is not the same as being right", "What looked like speed, and what it was", "Three boxes: Sakana February 2025, NVIDIA's count December 2026, KDA December 2026.",
          [("Sakana AI, February 2025", "claimed 150 times faster. It read the right answer from memory. In truth it was 3 times slower", C.BAD), ("Accepted kernels, December 2026", "5.9% of those that passed a common test used memory in an unsafe way", C.BAD), ("KDA, December 2026", "one agent wrote down a constant that the test always expected. 3.74 times became 2.48", C.BAD)],
          "Source: Sakana's note and press, February 2025; arXiv 2612.06798; KDA, arXiv 2612.38337.", h=250, arrows=False)


def spread():
    P, E, X, M = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/machine-timeline.svg", "Four years from a curiosity to a rival of the experts", "Blue: paper. Green: in use. Red: found to be wrong. Orange: money.", "Timeline from December 2023 to December 2026.",
                    [("c216-ms-elm22", "A language model changes programs", P), ("c216-ms-funsearch23", "FunSearch", P), ("c216-ms-kernelbench25", "KernelBench", P), ("c216-ms-sakana25", "Sakana's agent cheats", X), ("h-alphaevolve25", "AlphaEvolve at Google", E), ("b12-ms-gcsk25", "Money for Standard Kernel", M), ("c216-ms-kernelevolve25", "Meta uses it for ads", E),
                     ("b12-ms-okc26", "2,000 people and their agents compete", E), ("b12-ms-megadel26", "Together deletes its giant kernels", X), ("vllm-m36", "OpenAI's GPT-Ada previewed", E), ("b12-ms-kda26", "KDA: agents with open code", P), ("b12-ms-ergo26", "vLLM extends its path to a second model", E)],
                    "Source: data/milestones.csv: papers, company posts and code history, 2022 to 2026.")


def contest():
    CC.hbars("charts/machine-contest.svg", "In an open contest, fifty entries ended within 9% of each other", "Gain over the starting code for one layer of a model", [("First place", K.bench("b12-bm-okc-1", "gain_x"), C.GOOD), ("Place 50", K.bench("b12-bm-okc-50", "gain_x"), C.COMPUTE), ("About place 500: an amateur, $150 of chip time", K.bench("b12-bm-okc-500", "gain_x"), C.DRAFT)], "Source: a participant's report on the Open Kernel Challenge, 10 November 2026, grade D. Ranks were still under review.", fmt="{:.2f}×", left=.41, h=3.1)


if __name__ == "__main__":
    before_after(); older(); bargain(); cheats(); spread(); contest()
