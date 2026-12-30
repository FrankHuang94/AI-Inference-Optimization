"""Pictures for story 2.18.3, FlashAttention. Numbers come from data/."""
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
        s.box(x, y + 6, 130, 62, "The chip", "computes", C.COMPUTE, size=13.5, body_size=12); s.box(x + 262, y + 6, 170, 62, "Large memory", "1.5 TB a second", C.MEMORY, size=13.5, body_size=12)
        for i, t in enumerate(("write the whole table", "read it back, write again", "read it back once more")):
            s.line(x + 134, y + 20 + i * 18, x + 258, y + 20 + i * 18, C.BAD, 2, arrow=True)
        s.text(x, y + 98, "1,024 words make a table of a million scores for each", 12.5, C.INK2); s.text(x, y + 115, "head. It goes out to the large memory and back.", 12.5, C.INK2)

    def right(s, x, y):
        s.box(x, y + 6, 130, 62, "The chip", "computes", C.COMPUTE, size=13.5, body_size=12); s.box(x + 148, y + 6, 126, 62, "Tiny memory", "19 TB a second", C.GOOD, size=13.5, body_size=12); s.box(x + 306, y + 6, 126, 62, "Large memory", "", C.MEMORY, size=13.5, body_size=12)
        s.line(x + 276, y + 37, x + 303, y + 37, C.INK2, 1.4, "4 3")
        s.text(x, y + 98, "The table is worked off in small tiles. Each tile fits into", 12.5, C.INK2); s.text(x, y + 115, "the tiny memory. The full table is never written down.", 12.5, C.INK2)
    two_panels("svg/flash-before-after.svg", "The same answer, with far less carrying", "One attention step on an NVIDIA A100", "Before: the chip writes a full table of scores to its large memory and reads it back several times. After: it works tile by tile in a tiny, fast memory and never writes the table.",
               ("Before: write down every step", left, "The chip waits for its memory", C.BAD), ("After: tile by tile", right, "The same answer with less traffic", C.GOOD), "Source: Dao and others, arXiv 2205.14135, May 2022, simplified. More arithmetic is done in total, not less.", h=330)


def misses():
    near_misses("svg/flash-near-misses.svg", "Two camps, each with half of the answer", "What people tried before May 2022", "Table: a trick by two NVIDIA engineers of May 2018, approximations from 2019, NVIDIA's joined kernel of 2021, Google's low-memory form, and FlashAttention.",
                [("May 2018", "NVIDIA, two engineers", "A row of scores worked through piece by piece", "Not used for attention in tiles"), ("2019 to 2022", "Dozens of papers on shortcuts", "Fewer calculations, by skipping pairs of words", "Many ran no faster, and answers changed"), ("April 2021", "NVIDIA, joined kernel", "All of attention in one program for the chip", "Stopped at 512 tokens; kept the table for training"), ("Oct 2021", "Scatterbrain, Stanford", "Three of the later authors mix two shortcuts", "Still an approximation"),
                 ("Dec 2021", "Google, low-memory attention", "No full table is needed", "Not written for the chip's tiny memory"), ("May 2022", "FlashAttention, Stanford and Buffalo", "Joined kernel plus tiles, exact, for long texts and training", "Code on the first day")],
                "Source: papers and code history in data/milestones.csv; the paper's own list of earlier work. The last column is our reading.")


def numbers():
    CC.hbars("charts/flash-numbers.svg", "One paper, one method, and gains from 1.15 to 7.6 times", "How many times faster, by what is compared", [("One attention step, against plain PyTorch", 7.6, C.COMPUTE), ("Training GPT-2, against Hugging Face code", 3.5, C.COMPUTE), ("Training GPT-2, against NVIDIA's Megatron", K.bench("b03-bm-gpt2-megatron", "gain_x"), C.COMPUTE), ("PyTorch team, small GPT, a year later", K.bench("b03-bm-nanogpt", "gain_x"), C.GOOD), ("Training BERT, against NVIDIA's record", K.bench("b03-bm-bert", "gain_x"), C.COMPUTE)],
             "Source: FlashAttention paper, May 2022, grade C; PyTorch blog, April 2023, grade D (green). All are training on NVIDIA A100.", fmt="{:.2f}×", left=.42)


def spread():
    P, E, X, M = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/flash-timeline.svg", "In PyTorch after ten months. In vLLM, out, and in again", "Blue: paper. Green: adopted. Red: dropped. Orange: money.", "Timeline of FlashAttention from 2021 to December 2026.",
                    [("b03-ms-scatterbrain21", "Authors try an approximation", P), ("h-flashattention22", "FlashAttention", P), ("b03-ms-nvidia-mlperf22", "NVIDIA uses the idea in a record run", E), ("b03-ms-vllm-in", "vLLM adopts it", E), ("h-torchcompile23", "PyTorch 2.0 includes it", E), ("b03-ms-vllm-out", "vLLM drops it", X),
                     ("h-flashattention2-23", "Version 2; Dao joins Together AI", M), ("b03-ms-vllm-back", "vLLM takes it back", E), ("h-flashattention3-24", "Version 3, for H100", P), ("c21-ms-fa4-26", "Version 4, for B200", P), ("c21-ms-tlx26", "Meta's compiler draws level", P), ("b03-ms-fa4-pkg", "45th test version of number 4", E)],
                    "Source: data/milestones.csv: papers, tagged code, package index and company posts, 2021 to 2026.")


def writing():
    b = [("Llama 3 8B, 16 texts", "llama16"), ("Llama 3 8B, 32 texts", "llama32"), ("Yi 34B, 12 texts", "yi34b12"), ("Yi 34B, 16 texts", "yi34b16"), ("Yi 6B, 32 texts", "yi6b32"), ("Yi 6B, 16 texts", "yi6b16")]
    CC.hbars("charts/flash-writing.svg", "What it cost vLLM to do without it", "Time of vLLM's own kernel for writing, against FlashAttention-2", [(n, K.bench("b03-bm-vatt-" + i, "gain_x"), C.BAD) for n, i in b], "Source: Microsoft Research India, arXiv 2405.04437, version of January 2025, table 7, grade C: NVIDIA A100. Middle of the six: 2.4 times.", fmt="{:.1f}× as long", left=.27)


def money():
    steps("svg/flash-money.svg", "Free code, and still a company at its side", "Who gained from FlashAttention", "Three boxes: Together AI, NVIDIA, everyone who trains.",
          [("Everyone who trains", "free under an open license; in PyTorch since March 2023", C.GOOD), ("Together AI", "co-founded by the senior author, joined by the first author in July 2023; valued at $8.3 billion in July 2026", C.MONEY), ("NVIDIA", "each version made its chips faster; built into its own libraries", C.MONEY)], "Source: company posts and data/funding.csv, 2023 to 2026. No source ties a revenue figure to the method.", h=236, arrows=False)


if __name__ == "__main__":
    before_after(); misses(); numbers(); spread(); writing(); money()
