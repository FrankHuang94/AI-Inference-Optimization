"""Pictures for story 2.18.9, the cache as the center of the system. Dates come from data/milestones.csv, sizes from data/models.csv."""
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
        for i, n in enumerate(("A B", "C", "D E")):
            yy = y + i * 58; s.rect(x, yy, 432, 48, C.PANEL, C.INK3, 1.2); s.text(x + 12, yy + 29, f"server {i + 1}", 13, bold=True); s.text(x + 112, yy + 29, "own notes:", 12.5, C.INK2)
            for k, q in enumerate(n.split()):
                s.rect(x + 190 + k * 54, yy + 11, 46, 26, C.TINT[C.MEMORY], C.MEMORY, 1.3, 5); s.text(x + 213 + k * 54, yy + 29, q, 13, bold=True, anchor="middle")
        s.text(x, y + 196, "User A comes back. Server 1 is busy, so server 3 reads it all again.", 12.5, C.INK2)

    def right(s, x, y):
        for i in range(3):
            s.rect(x + i * 148, y, 136, 48, C.PANEL, C.INK3, 1.2); s.text(x + 68 + i * 148, y + 29, f"server {i + 1}", 13, bold=True, anchor="middle"); s.line(x + 68 + i * 148, y + 82, x + 68 + i * 148, y + 51, C.NETWORK, 2, arrow=True)
        s.rect(x, y + 84, 432, 84, C.TINT[C.NETWORK], C.NETWORK, 1.7); s.text(x + 216, y + 107, "one store for all", 13.5, bold=True, anchor="middle")
        for k, q in enumerate("ABCDE"):
            s.rect(x + 66 + k * 62, y + 120, 52, 32, C.SURFACE, C.MEMORY, 1.3, 5); s.text(x + 92 + k * 62, y + 141, q, 13, bold=True, anchor="middle")
        s.text(x, y + 196, "User A comes back. Any free server fetches the notes of A.", 12.5, C.INK2)
    two_panels("svg/center-before-after.svg", "Ask where the notes are, not which chip is free", "Three servers, five users. A letter is one user's notes", "Before: each server keeps its own notes, so a returning user must hit the same server or be read again. After: all servers share one store of notes, and any free server can fetch them.",
               ("Before: the chip in the center", left, "The memory of the other servers is out of reach", C.BAD), ("After: the notes in the center", right, "A chip is a place where notes are used, not where they live", C.GOOD), "Source: schematic, this repo, after Mooncake, June 2024.", h=404)


def misses():
    near_misses("svg/center-near-misses.svg", "Everyone had a piece of it", "Dates of first versions. All five teams stored notes outside the chip", "Table of near misses: CacheGen, Pensieve, AttentionStore, MemServe, and Mooncake.",
                [("Oct 2023", "CacheGen, Chicago", "Sends squeezed notes over a network", "Nobody decides where a request should go"), ("Dec 2023", "Pensieve", "Keeps chats in chip and ordinary memory", "One server"), ("March 2024", "AttentionStore, Singapore and Huawei Cloud", "Memory and drives, loaded layer by layer", "Tested on one machine with four chips"),
                 ("25 June 2024", "MemServe, Huawei Cloud", "Shared store and split serving, one day after Mooncake", "All tests on one server; no live service shown"), ("24 June 2024", "Mooncake, Moonshot and Tsinghua", "One store across servers, tied to the choice of server", "Ran in a large live service")],
                "Source: first versions on arXiv; data/milestones.csv. The table is our reading.")


def spread():
    P, E, M, X = C.COMPUTE, C.GOOD, C.MONEY, C.BAD
    column_timeline("svg/center-timeline.svg", "Two years from a crowded chat service to a standard part", "Blue: paper. Green: open code or adoption. Orange: money. Red: overload.", "Timeline of the shared cache from March 2024 to December 2026.",
                    [("b09-ms-overload24", "Kimi is overloaded", X), ("h-mooncake24", "Paper", P), ("b09-ms-trace24", "Traffic trace published", E), ("h-dscache24", "DeepSeek: cache on disk, 90% off", M), ("c28-ms-mooncake-te24", "Transfer engine opened", E), ("b09-ms-fast25", "Best paper at a storage conference", P),
                     ("b09-ms-store25", "The store itself opened", E), ("h-dynamo25", "NVIDIA Dynamo", E), ("b09-ms-sglstore25", "SGLang can share a store", E), ("b09-ms-pytorch26", "On PyTorch's list of projects", E), ("b09-ms-vllmstore26", "vLLM can share a store", E), ("b09-ms-pause26", "Kimi takes no new subscribers", X)],
                    "Source: data/milestones.csv: papers, tagged code, project and press reports, 2024 to 2026.")


def money():
    steps("svg/center-money.svg", "The idea earned money through a company that two of its authors helped to start", "Who gained from a shared store of notes", "Four boxes: Moonshot served more requests; Approaching.AI raised over 1 billion yuan; Tensormesh raised 28.5 million dollars; buyers got cached text at up to 98% off.",
          [("Moonshot", "served more users on the same chips, and sold cached text", C.GOOD), ("Approaching.AI", "started with the help of two authors; over 1 billion yuan raised by July 2026", C.MONEY), ("Tensormesh", "the parallel line from Chicago; $28.5 million raised", C.MONEY), ("Buyers", "cached text now costs a small part of new text", C.GOOD)],
          "Source: company statements, 2025 and 2026, grade D, in data/funding.csv; card 2.3 for prices.", h=236, arrows=False)


def smaller():
    m = {r["model_id"]: r for r in K.rows("models.csv")}
    CC.hbars("charts/center-smaller.svg", "Smaller notes make the great store less urgent", "Bytes of notes for each token", [("Test model of 2024, 70 billion weights", 327680, C.WAIT), ("Kimi K3.1 Pro, December 2026", float(m["kimi-k3.1-pro"]["kv_bytes_per_token"]), C.MEMORY), ("DeepSeek V4.1 Flash, September 2026", 890, C.MEMORY)], "Source: Mooncake paper; data/models.csv; DeepSeek paper of September 2026. Kimi's model also keeps a fixed state that costs more.", fmt="{:,.0f}", left=.38, h=3.1)


if __name__ == "__main__":
    before_after(); misses(); spread(); money(); smaller()
