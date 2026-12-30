"""Pictures for deep dive 3.7, llama.cpp and the local stack. Data: milestones, benchmarks, data/calc/llamacpp_*.csv. Code read at v1.2.0."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import card_charts as CC
from engine_kit import Stage, bands, borrowed, calc
from svgkit import SVG
from timeline import column_timeline

V = "llama.cpp v1.2.0, commit 7b923e6 (16 December 2026)"


def timeline():
    P, G, X, M = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/local-timeline.svg", "From an evening's hack to the engine inside most local tools", "Blue: code. Green: adoption. Red: removed or reversed. Orange: companies.", "Timeline of llama.cpp and Ollama from March 2023 to December 2026.",
                    [("h-llamacpp23", "llama.cpp appears, for a MacBook", P), ("h-ollama23", "Ollama wraps it in one command", G), ("f37-ms-03", "GGUF: one file with everything inside", P), ("f37-ms-04", "One cache for several users", P), ("f37-ms-05", "One scheduler for all chips", P), ("f37-ms-06", "Rewrite drops picture input, for 14 months", X),
                     ("f37-ms-07", "Ollama announces an engine of its own", X), ("f37-ms-08", "Four seats and a shared cache by default", P), ("f37-ms-10", "ggml.ai becomes part of Hugging Face", M), ("f37-ms-12", "Ollama deletes its engine and returns", G), ("f37-ms-13", "No more private security reports", X), ("f37-ms-14", "Ollama has raised $88 million", M),
                     ("f37-ms-15", "First version number; 1.0 in November", P), ("f37-ms-16", "Full memory no longer stops everybody (nightly)", P)],
                    "Source: data/milestones.csv: git history, tags and company posts, 2023 to 2026.")


def family():
    borrowed("svg/local-family.svg", "Its own library underneath, and a crowd of tools on top", "Left: what came in. Right: who builds on it, by their own documentation", "Ideas and code that flowed into llama.cpp and tools built on it.",
             [("Speech program whisper.cpp", "same author, September 2022: 4-bit blocks"), ("Mapping a file into memory", "operating systems; added March 2023"), ("Guessing ahead", "EAGLE-3, DFlash and others, from papers"), ("Fast processor kernels", "llamafile (Mozilla) and Arm")],
             "llama.cpp", "the work goes to where the weights are",
             [("Ollama", "runs its server for GGUF files"), ("LM Studio, Jan, KoboldCpp", "desktop programs"), ("Docker, Red Hat, Mozilla", "Model Runner, RamaLama, llamafile"), ("Hugging Face endpoints", "for any GGUF model"), ("GGUF, the file format", "read by vLLM, MLX and others")],
             f"Source: {V}: README, docs/speculative.md, ggml/src/ggml-cpu; READMEs and documentation of the tools named, December 2026.")


def architecture():
    G = C.COMPUTE
    bands("svg/local-architecture.svg", "One program, no Python, and a plug for every chip", "What runs when one llama.cpp server starts", "Bands from top to bottom: web threads, one engine thread, the library with its list of calculations, and the back ends for each chip.",
          [("Web threads", "one for each request", C.INK, [("HTTP and chat page", "OpenAI and Anthropic request formats"), ("Template", "stored in the model file"), ("Text to tokens", "and the grammar for tool calls"), ("Queue", "hands the request over")], "tokens", "words"),
           ("Engine thread", "a single one, for all users", G, [("Slots", "seats for running requests, four by default"), ("Batch", "writers first, then prompts, up to 2,048 tokens"), ("Prompt shelf", "old chats in ordinary memory, up to 8 GB"), ("Choosing words", "on the processor")], "this step's tokens", "scores"),
           ("ggml", "the calculation library", C.MEMORY, [("List of calculations", "built from the model file, reused if its shape is the same"), ("Cache cells", "one for each token, in any order"), ("Splitter", "cuts the list and gives each piece to a chip")], "pieces of the list", "results"),
           ("Back ends", "19, chosen at the start", C.NETWORK, [("NVIDIA, AMD", "CUDA, HIP"), ("Apple", "Metal"), ("Intel", "SYCL, OpenVINO"), ("Any graphics chip", "Vulkan"), ("Phones", "OpenCL, Hexagon"), ("Processor", "catches everything else")])],
          f"Source: {V}: tools/server/README-dev.md, server-context.cpp, ggml/src/ggml-backend.cpp.", left=158)


def split():
    s = SVG(960, 432, "Work runs where its weights are", "Forty layers of a model. The first 28 lie on the graphics chip, the rest in ordinary memory. When one word is written, the last layers run on the processor. When a long prompt is read, the graphics chip borrows those weights and does all the work.")
    s.heading("Each calculation runs where its weights are, except when a lot is to be read", "A model that is too large for the graphics chip: 40 layers, of which 28 fit")
    for y, head, n, note, slow in ((92, "Writing: one token at a time", 28, "The last 12 layers run on the processor. Moving their weights for one token would take longer.", True), (238, "Reading: 32 tokens or more at a time", 40, "The graphics chip fetches the 12 missing layers for a moment. With so many tokens the trip pays.", False)):
        s.text(28, y, head, 14.5, bold=True)
        for i in range(40):
            gpu = i < n; c = C.COMPUTE if gpu else C.WAIT
            s.rect(28 + i * 22.6, y + 14, 19, 44, c if i < 28 else C.TINT[c], c, 1.3, 4, "" if i < 28 or slow else "4 3")
        s.text(28, y + 78, "weights on the graphics chip", 12.5, C.INK2); s.text(28 + 28 * 22.6, y + 78, "weights in ordinary memory", 12.5, C.INK2)
        s.text(28, y + 104, note, 13, C.INK, maxw=904)
    s.legend([(C.COMPUTE, "computed by the graphics chip"), (C.WAIT, "computed by the processor")], 28, 372)
    s.source(f"Source: {V}: ggml-backend.cpp lines 1427 to 1448, ggml-cuda.cu lines 215 to 217. The number of layers is an example.")
    s.save("svg/local-split.svg")


def gguf():
    s = SVG(960, 416, "A GGUF file cut open, and one block of weights", "From left to right: four letters, settings, a table of contents, and the weights. Below, one block of 32 weights with one shared scale, 18 bytes.")
    s.heading("One file holds the model, its dictionary and its instructions", "The order inside a GGUF file, and one of its smallest pieces")
    x = 28
    for w, h, b, c in ((92, "GGUF", "four letters and a version", C.INK), (250, "Settings by name", "family, sizes, dictionary, chat template, number format", C.NETWORK), (190, "Table of contents", "name, shape, format and place of each table", C.NETWORK), (354, "Weights", "the bulk of the file, in blocks, ready to be mapped into memory", C.MEMORY)):
        s.box(x, 82, w, 92, h, b, c, size=13.5, body_size=12); x += w + 6
    s.path("M700,176 L700,206 L200,206 L200,226", C.INK2, 1.5, "5 4", True); s.text(28, 250, "One block: 32 weights in 18 bytes", 14.5, bold=True)
    s.rect(28, 264, 92, 46, C.MONEY, r=6); s.text(74, 284, "scale", 13, C.INK, True, "middle"); s.text(74, 301, "2 bytes", 12, C.INK, anchor="middle")
    for i in range(32):
        s.rect(128 + i * 25.1, 264, 22, 46, C.TINT[C.MEMORY], C.MEMORY, 1.2, 4); s.text(139 + i * 25.1, 292, str((i * 7 + 3) % 16 - 8), 12, anchor="middle")
    s.text(128, 330, "32 whole numbers from −8 to 7, half a byte each", 12.5, C.INK2)
    s.text(28, 356, "Real weight = whole number × scale. That is 4.5 bits for each weight, not 16. Seven billion weights shrink from 14 GB to 3.9 GB.", 13, maxw=904)
    s.source(f"Source: {V}: ggml/include/gguf.h, ggml/src/ggml-common.h lines 197 to 201 (format Q4_0). The numbers in the block are invented.")
    s.save("svg/local-gguf.svg")


CELLS, BATCH = 32, 8


def simulate():
    """The rules of llama-server v1.2.0 on toy sizes: slots, the shelf in ordinary memory, writers first, and what happens when memory is full."""
    come = {1: [("A", 12, 4, None)], 2: [("B", 6, 3, None)], 7: [("C", 8, 2, None)], 9: [("A2", 4, 3, "A")], 10: [("D", 12, 9, None)]}
    slots = [dict(name="", tok=0, todo=0, out=0, state="empty", last=0) for _ in range(3)]; shelf, frames = [], []
    for t in range(1, 12):
        note = []
        for name, todo, out, prev in come.get(t, []):
            free = [s for s in slots if s["state"] in ("empty", "idle")]; s = next((q for q in free if not q["tok"]), min(free, key=lambda q: q["last"]))
            back = next((q for q in shelf if q[0] == prev), None)
            if back:
                shelf.remove(back); note.append(f"A returns. Its {back[1]} old tokens come back from the shelf, so only {todo} are read.")
            s.update(name=name, tok=back[1] if back else 0, todo=todo, out=out, state="reading")
            for o in slots:                                                # a new request empties all idle slots
                if o is not s and o["state"] == "idle" and o["tok"]:
                    shelf.append((o["name"], o["tok"])); o.update(tok=0, state="empty")
                    note.append(f"{o['name']} is idle, so its notes move to the shelf.")
        plan = [(s, 1) for s in slots if s["state"] == "writing"]; left = BATCH - len(plan)
        for s in slots:
            if s["state"] == "reading" and left > 0:
                n = min(left, s["todo"]); plan.append((s, n)); left -= n
        full = sum(s["tok"] for s in slots) + sum(n for _, n in plan) > CELLS
        if full:
            room = CELLS - sum(s["tok"] for s in slots)                    # the server tries smaller and smaller batches, so the last cells are still filled
            for s, n in plan:
                k = min(n, room); s["tok"] += k; room -= k
            note = ["The last free cells are filled, and nobody is idle. In v1.2.0 both running requests fail. A later build pauses D."]
        else:
            for s, n in plan:
                s["tok"] += n; s["last"] = t
                if s["state"] == "reading":
                    s["todo"] -= n; s["state"] = "reading" if s["todo"] else "writing"
                else:
                    s["out"] -= 1; s["state"] = "writing" if s["out"] else "idle"
        if not note:
            w = [s["name"] for s, _ in plan if s["state"] in ("writing", "idle") and _ == 1]; r = [s["name"] for s, n in plan if n > 1]
            note.append((" and ".join(w) + (" write one token each." if len(w) > 1 else " writes one token.") if w else "") + (" " if w and r else "") + (" and ".join(r) + (" read." if len(r) > 1 else " reads its prompt.") if r else ""))
        frames.append((t, [dict(s) for s in slots], list(shelf), " ".join(note).strip(), full))
    return frames


def slots():
    col = {"A": C.COMPUTE, "A2": C.COMPUTE, "B": C.MEMORY, "C": C.NETWORK, "D": C.GOOD}; fr = []
    for t, s, shelf, note, full in simulate():
        cells = [(q["name"][0], C.BAD if full else col[q["name"]]) for q in s for _ in range(q["tok"])]
        rows = [(f"{q['name'][0]}: {q['state']}", C.BAD if full and q["tok"] else col[q["name"]] if q["state"] in ("reading", "writing") else C.WAIT) if q["name"] and q["state"] != "empty" else None for q in s]
        fr.append(({"cells": cells, "slots": rows, "shelf": [(f"{n[0]}: {k} tokens", col[n]) for n, k in shelf]}, note))
    Stage("anim/local-slots.svg", "Three seats, a shelf, and a hard stop when memory is full", "Toy sizes with the server's real rules: 32 cells, 3 slots, 8 tokens in a step. The defaults are 4 slots and 2,048 tokens", "Flip-book of eleven steps in the llama.cpp server.",
          {"slots": ("Slots", 28, 104, 1, 3, 150, 34), "cells": ("Memory of the chip: one cell for each token", 230, 104, 16, 2, 26, 46), "shelf": ("Ordinary memory", 780, 104, 1, 3, 152, 34)}, fr,
          f"Source: simulation in scripts/viz/fw_37_local.py after server-context.cpp and server-slot-sched.cpp in {V}.", 330, secs=2.4)


def backends():
    r = calc("llamacpp_backends.csv"); top = [(q["backend"], int(q["lines"]) / 1000, C.COMPUTE if "Qualcomm" in q["backend"] else C.INK2) for q in r]
    CC.hbars("charts/local-backends.svg", "Phones cost more code than data center chips", "Thousand lines of code for each family of chips, comments and blank lines included", sorted(top, key=lambda q: -q[1]), f"Source: count in {V}, December 2026; data/calc/llamacpp_backends.csv. Eight smaller back ends are left out. More lines do not mean more speed.", fmt="{:.0f}", left=.30)


def users():
    P = [("RTX 4090, 24 GB", 1), ("L40S, 48 GB", 3), ("RTX 5090, 32 GB", 5)]; fig, ax = K.figure("Close for one user, and far behind for 32 when there is room", "Output of llama.cpp divided by vLLM's on the same card. One is a tie", h=4.0, left=.05, bottom=.15, right=.97, top=.73); say = []
    for i, (n, k) in enumerate(P):
        for d, j, c in ((-.19, k, C.WAIT), (.19, k + 1, C.COMPUTE)):
            v = K.bench(f"f37-bm-{j:02d}", "gain_x"); ax.bar(i + d, v, width=.34, color=c); ax.text(i + d, v - .1, f"{v:.2f}×", ha="center", fontweight="bold", color=C.INK if c == C.WAIT else "white"); say.append(f"{n}, {'one user' if d < 0 else '32 users'}: {v:.2f}")
    ax.axhline(1, color=C.INK2, lw=1.4, ls=(0, (5, 4))); ax.set_xticks(range(3), [q[0] for q in P]); ax.set_ylim(0, 1.2); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.WAIT, "one user"), (C.COMPUTE, "32 users at once"))], loc="upper left", bbox_to_anchor=(.02, .825), ncols=2, fontsize=10)
    K.save(fig, "charts/local-users.svg", "Source: ComputingForGeeks, October 2026, grade B: Qwen3.8 27B in 4 bits, 474 tokens in, 256 out, llama.cpp 0.6.0 and vLLM 0.31.0. On the 24 GB card vLLM ran short of memory.", "llama.cpp against vLLM", "; ".join(say))


def cliff():
    import re
    b = CC.bench("f37-bm-10"); mac = float(re.search(r"MLX 4-bit: ([\d.]+)", b["notes"])[1]); part = float(re.search(r"processor: ([\d.]+) tokens", b["baseline"])[1])
    CC.hbars("charts/local-cliff.svg", "Falling off the memory cliff", "Tokens a second for one user. A model of 70 billion weights", [("RTX 5090, 3 bits: fits on the card", float(b["throughput"]), C.GOOD), ("Apple M3 Ultra, 4 bits: shared memory", mac, C.COMPUTE), ("RTX 5090, 4 bits: a quarter on the processor", part, C.BAD)],
             "Source: Silicon Showdown, May 2026, table 5, grade C; row f37-bm-10 in data/benchmarks.csv. llama.cpp on the RTX 5090, Apple's MLX on the M3 Ultra. Prompts of about 500 tokens, 256 written.", fmt="{:g}", left=.4)


def founder():
    Y = [(q["year"], int(q["founder_share_pct"])) for q in calc("llamacpp_years.csv")]; fig, ax = K.figure("Less and less a one-person project", "Share of all commits written by the founder, Georgi Gerganov", h=3.4, left=.05, bottom=.14, right=.97, top=.78)
    for i, (y, v) in enumerate(Y):
        ax.bar(i, v, width=.5, color=C.INK2); ax.text(i, v + .7, f"{v}%", ha="center", fontweight="bold")
    ax.set_xticks(range(4), [q[0] for q in Y]); ax.set_ylim(0, 31); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/local-founder.svg", "Source: git history to 29 December 2026: 1,743, 2,654, 3,191 and 6,195 commits a year.", "The founder's share of commits", "; ".join(f"{y}: {v}%" for y, v in Y))


if __name__ == "__main__":
    timeline(); family(); architecture(); split(); gguf(); slots(); backends(); users(); cliff(); founder()
