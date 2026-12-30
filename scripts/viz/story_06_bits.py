"""Pictures for story 2.18.6, low-precision inference. Numbers come from data/."""
import sys
from collections import Counter
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import card_charts as CC
from story_kit import near_misses, steps, two_panels
from timeline import column_timeline
from svgkit import SVG


def before_after():
    def scale(s, x, y, vals, big, notes, ok):
        s.line(x, y + 92, x + 432, y + 92, C.GRID, 1.5); m = max(vals + ([big] if big else []))
        for i, v in enumerate(vals + ([big] if big else [])):
            c = C.BAD if big and i == len(vals) else C.COMPUTE; h = v / m * 78; s.rect(x + 14 + i * 40, y + 92 - h, 26, h, c, r=2)
        for i, t in enumerate(notes):
            s.text(x, y + 116 + i * 17, t, 12.5, C.INK2)
    v = [3, 5, 2, 4, 6, 3, 5, 4, 2]
    two_panels("svg/bits-before-after.svg", "A few giant values ruined the scale for all the others", "Eight bits give 256 steps. The largest value decides how far apart the steps are", "Before: one giant value stretches the scale, so the ordinary values fall on two or three steps. After: the giants are kept apart in 16 bits, and the rest use the full scale.",
               ("Before: one scale for all", lambda s, x, y: scale(s, x, y, v, 60, ["The ordinary values share two or three steps.", "Tests fell from 72% right to 32%."], False), "Quality collapses", C.BAD), ("August 2022: set the giants apart", lambda s, x, y: scale(s, x, y, [q for q in v], None, ["The giants stay in 16 bits. The rest use all 256 steps.", "No loss on the tests of the paper."], True), "175 billion weights on 3 chips, not 8", C.GOOD),
               "Source: LLM.int8(), arXiv 2208.07339, August 2022, simplified; test scores from SmoothQuant, November 2022, OPT-175B.", h=346)


def groups():
    near_misses("svg/bits-groups.svg", "Three groups, three motives, one result", "Who made small numbers work between 2022 and 2025", "Table of three groups: academics, hobbyists, chip makers.",
                [("2022, 2023", "Academics: Seattle, Vienna, Zurich, the Boston area", "Large models for people without a large machine", "LLM.int8(), GPTQ, SmoothQuant, AWQ, QLoRA"), ("2023", "Hobbyists: llama.cpp and its users", "A chat model on their own laptop", "Blocks of 32 values with one scale; thousands of converted files"), ("2022 to 2025", "Chip makers: NVIDIA, Arm, Intel, AMD, Microsoft", "More speed from the same silicon", "FP8 on H100, then 4-bit blocks: MXFP4 and NVFP4")],
                "Source: papers, code history and interviews listed on the page. Grouping by this repo.", heads=("When", "Who", "What they wanted", "What they gave"), cols=(100, 260, 262, 282), last=False)


def spread():
    P, E = C.COMPUTE, C.GOOD
    column_timeline("svg/bits-timeline.svg", "From a workaround to the way models are shipped", "Blue: paper. Green: software, chip or model.", "Timeline of low-precision inference from 2021 to December 2026.",
                    [("c26-bertbusters21", "Giant values found in a language model", P), ("h-h100fp8-22", "H100: 8-bit floating point", E), ("h-llmint8-22", "LLM.int8()", P), ("h-gptq22", "GPTQ: 3 and 4 bits", P), ("h-llamacpp23", "llama.cpp: a laptop is enough", E), ("h-awq23", "AWQ", P),
                     ("c26-mxspec23", "Seven companies agree on blocks", E), ("c26-nvfp4engines25", "NVFP4 in two engines", E), ("h-gptoss25", "OpenAI ships a 4-bit model", E), ("h-k2think25", "Kimi trains for 4 bits", E), ("c26-dsv4fp4", "DeepSeek V4: 4-bit experts", E), ("b06-ms-native26", "Half of the top 20 ship in 4 bits", E)],
                    "Source: data/milestones.csv: papers, chips, tagged code and model files, 2021 to 2026.")


def thousand():
    it = [("Simpler numbers", 16, C.GOOD), ("Special instructions", 12.5, C.COMPUTE), ("Smaller transistors", 2.5, C.WAIT), ("Skipping zeros", 2, C.WAIT)]
    CC.hbars("charts/bits-thousand.svg", "The chip maker's own account: numbers beat transistors", "Factors in a thousandfold gain in ten years, for one chip", it, "Source: Bill Dally, NVIDIA, Hot Chips 2023, grade D: peak speed, the maker's claim. 16 × 12.5 × 2.5 × 2 = 1,000.", fmt="{:g}×", left=.25, h=3.4)


def native():
    n = Counter(r["native_format"] for r in K.rows("native_formats.csv")); s = SVG(960, 268, "Formats of the 20 most used open models", f"{n['4-bit']} ship with 4-bit experts, {n['8-bit']} in 8 bits and {n['16-bit']} in 16 bits.")
    s.heading("Half of the most used open models now ship in 4 bits", "One square for each of the 20 most used open models, December 2026, by the format in which the maker ships its experts or main weights")
    x = 28
    for f, c, t in (("4-bit", C.GOOD, "4 bits"), ("8-bit", C.COMPUTE, "8 bits"), ("16-bit", C.WAIT, "16 bits, each with an official smaller version")):
        a = x
        for _ in range(n[f]):
            s.rect(x, 96, 38, 66, c, r=5); x += 44
        s.text(a, 186, f"{n[f]}", 20, bold=True); s.text(a, 206, t, 12.5, C.INK2, maxw=300); x += 14
    s.source("Source: data/native_formats.csv, our reading of the model files on 30 December 2026. A host may compute in another format.")
    s.save("svg/bits-native.svg")


def money():
    steps("svg/bits-money.svg", "The papers were free. Their authors' companies were bought", "Who gained from smaller numbers", "Five boxes: NVIDIA, Neural Magic, MIT lab companies, ggml.ai, free contributors.",
          [("NVIDIA", "each halving of bits doubled the printed speed of a chip", C.MONEY), ("Neural Magic", "home of a GPTQ author; bought by Red Hat in January 2025, price not told", C.MONEY), ("Eigen AI", "co-founded by an AWQ author; Nebius announced $643 million, its accounts show $331 million", C.MONEY), ("ggml.ai", "joined Hugging Face in February 2026", C.MONEY), ("Free tools", "bitsandbytes: 4 million downloads a month, no revenue", C.GOOD)],
          "Source: company statements and filings, 2024 to 2026, in data/deals.csv.", h=268, arrows=False)


if __name__ == "__main__":
    before_after(); groups(); spread(); thousand(); native(); money()
