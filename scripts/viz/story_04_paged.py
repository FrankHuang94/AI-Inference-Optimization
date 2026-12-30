"""Pictures for story 2.18.4, PagedAttention and the birth of vLLM. Numbers come from data/."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import card_charts as CC
from story_kit import steps, two_panels
from timeline import column_timeline


def before_after():
    def left(s, x, y):
        for i, (n, u) in enumerate((("A", 3), ("B", 6))):
            yy = y + 8 + i * 58; s.rect(x, yy, 432, 46, "#f0f0f0", C.INK3, 1.2, 5, "5 4")
            for k in range(u):
                s.rect(x + 6 + k * 42, yy + 7, 36, 32, C.TINT[C.MEMORY], C.MEMORY, 1.3, 4); s.text(x + 24 + k * 42, yy + 28, n, 12.5, bold=True, anchor="middle")
            s.text(x + 424, yy + 28, f"reserved for {n}", 12, C.INK3, anchor="end")
        s.text(x, y + 142, "Room for the longest possible answer, in one piece.", 12.5, C.INK2)

    def right(s, x, y):
        q = list("ABACBDBACDBCDBABCD")
        for k, n in enumerate(q):
            a, b = x + (k % 9) * 48, y + 8 + (k // 9) * 58; s.rect(a, b, 42, 46, C.TINT[C.MEMORY], C.MEMORY, 1.3, 4); s.text(a + 21, b + 29, n, 13, bold=True, anchor="middle")
        s.text(x, y + 142, "Small blocks, handed out as answers grow. A table finds them.", 12.5, C.INK2)
    two_panels("svg/paged-before-after.svg", "Hand out memory in small pages, as an operating system does", "The memory for notes in one chip. Each letter is one request", "Before: two requests each reserve a long unbroken stretch, most of it empty. After: small blocks of four requests lie mixed, and a table finds them.",
               ("Before: one long stretch each", left, "20% to 38% of the room held real notes", C.BAD), ("After: pages", right, "Over 96% in use, so more requests fit", C.GOOD), "Source: schematic; shares from the PagedAttention paper, September 2023, figure 2.", h=358)


def numbers():
    it = [("Hugging Face's basic code, June 2023: \"24×\"", 24, C.DRAFT), ("TGI, the best open server that day", 2.5, C.COMPUTE), ("The paper, best of six tests, rebuilt Orca", 2.33, C.COMPUTE), ("The paper, middle of six tests", 1.6, C.COMPUTE), ("The paper, weakest of six tests", 1.05, C.COMPUTE)]
    CC.hbars("charts/paged-numbers.svg", "24 times, against code that was not built for serving", "Gain in requests served, by the rival", it, "Source: vLLM launch post, 20 June 2023, grade D; PagedAttention paper, 12 September 2023, grade C, against its best rebuilt version of Orca.", fmt="{:.3g}×", left=.42)


def people():
    steps("svg/paged-people.svg", "Two authors of one Seoul paper stood behind two breakthroughs", "How the pieces came to Berkeley", "Four boxes: Seoul 2020, Nimble; Seoul 2022, Orca; Berkeley 2022, Alpa demo; Berkeley 2023, vLLM.",
          [("Seoul, 2020", "Woosuk Kwon and Gyeong-In Yu lead a paper on chip scheduling together", C.COMPUTE), ("Seoul, July 2022", "Yu and colleagues publish Orca", C.COMPUTE), ("Berkeley, August 2022", "a public demo of a giant model proves far too slow", C.BAD), ("Berkeley, June 2023", "Kwon, Zhuohan Li and others launch vLLM", C.GOOD)],
          "Source: papers and slides; Sequoia, November 2024.", h=236)


def spread():
    P, E, X, M = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/paged-timeline.svg", "Copied in eleven days. Its own kernel deleted after three years", "Blue: paper. Green: software or service. Orange: money. Red: removed.", "Timeline of PagedAttention and vLLM from August 2022 to November 2026.",
                    [("b04-ms-alpademo22", "A slow demo at Berkeley", X), ("vllm-m01", "First code, named CacheFlow", E), ("vllm-m02", "Serves Chatbot Arena", E), ("vllm-m05", "vLLM in public", E), ("b04-ms-tgi-paged23", "Hugging Face ships it", E), ("vllm-m06", "Grant from a16z", M),
                     ("vllm-m07", "Paper", P), ("b04-ms-vattention24", "A rival: let the chip do the paging", P), ("b04-ms-hybrid25", "Several page sizes in one engine", E), ("b04-ms-delete26", "The PagedAttention kernel is deleted", X), ("b04-ms-vmm26", "Memory pool grows by the chip's own paging", E)],
                    "Source: data/milestones.csv: tagged code, papers and posts, 2022 to 2026.")


def survive():
    steps("svg/paged-survive.svg", "The kernel is gone. The idea runs under every other kernel", "What became of the parts of the 2023 paper", "Five boxes: block table and allocator alive; own attention kernel deleted July 2026; copying to ordinary memory removed; shared branches moved out of the core; reserving for the longest answer gone everywhere.",
          [("Table of blocks", "alive: every kernel in vLLM uses it", C.GOOD), ("Own kernel", "deleted in July 2026; other kernels learned to read blocks", C.BAD), ("Swapping notes to ordinary memory", "removed; reading again is simpler", C.BAD), ("Sharing notes between branches", "moved out of the core; prefix caching took over", C.WAIT)],
          "Source: vLLM code and documentation at v0.24.0, v0.25.0 and v0.36.0.", h=250, arrows=False)


if __name__ == "__main__":
    before_after(); numbers(); people(); spread(); survive()
