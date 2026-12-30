"""Pictures for deep dive 3.6, the cache layer. Data: milestones, benchmarks, data/calc/cache_backends.csv. Code read at LMCache 0.6.0 and Mooncake v0.3.14."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "calc"), str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import lmcache_store as sim
from engine_kit import Stage, borrowed, calc, panels
from svgkit import SVG
from timeline import column_timeline

L, M = "LMCache 0.6.0, commit c6a810d", "Mooncake v0.3.14, commit e1ea5d3"


def timeline():
    P, G, X, O = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/layer-timeline.svg", "Two projects, and each has already rebuilt its core", "Blue: code. Green: adoption. Red: security. Orange: companies.", "Timeline of LMCache and Mooncake Store from May 2024 to December 2026.",
                    [("c25-ms-lmcache24", "LMCache begins at the University of Chicago", P), ("c28-ms-mooncake-te24", "Mooncake opens its engine for moving notes", P), ("b09-ms-store25", "Mooncake Store follows", P), ("f36-ms-mc-ha25", "Mooncake: a standby for the master", P), ("f36-ms-tm-stealth25", "Tensormesh, the company behind LMCache", O),
                     ("f36-ms-lm-mp26", "LMCache as a server of its own", P), ("b09-ms-vllmstore26", "vLLM ships a plug for Mooncake's store", G), ("f36-ms-kvcr26", "NVIDIA opens a third design, KVCR", P), ("f36-ms-lm-cve26", "LMCache: one message could run code", X), ("f36-ms-mc-rs26", "Mooncake: a second store without a master", P),
                     ("f36-ms-lm-inproc26", "LMCache deletes its first design", P), ("f36-ms-lm-lora26", "LMCache: variants could read each other's notes", X), ("f36-ms-lm-rust26", "LMCache begins its move to Rust", P), ("f36-ms-lm-060", "LMCache 0.6.0, the version read here", P)], "Source: data/milestones.csv: git history, package index, security databases and project posts, 2024 to 2026.")


def family():
    borrowed("svg/layer-family.svg", "Research ideas went in, and engines and clouds plug in on the other side", "Left: what the two projects are built on. Right: who uses or ships them", "Ideas flowing into the cache layer and projects that use it.",
             [("CacheGen and CacheBlend", "papers, University of Chicago"), ("Mooncake paper", "Moonshot AI and Tsinghua, 2024"), ("vLLM's fingerprints", "names for blocks of notes"), ("LRU and ARC", "old rules for what to delete"), ("Facebook's CacheLib", "handing out memory")],
             "Cache layer", "a name that anyone can compute from the text",
             [("vLLM and SGLang", "a plug for each of the two"), ("NVIDIA Dynamo", "ships LMCache with vLLM"), ("llm-d", "offers both as options"), ("Amazon SageMaker", "LMCache in HyperPod"), ("TensorRT-LLM, LMDeploy", "a plug for Mooncake")],
             f"Source: READMEs and source code of {L}, and {M}; documentation of the users, December 2026.")


def architecture():
    s = SVG(960, 486, "Two designs for a shared store of notes", "Left: LMCache runs one server on each machine, which copies notes from the chips and may ask other servers. Right: Mooncake lends memory from all machines to one pool, and one master keeps the directory without touching the data.")
    s.heading("LMCache is a keeper for each machine. Mooncake is one shelf for all", "Purple: messages. Green: the notes themselves")
    for x, head, sub in ((28, "LMCache", "one server for each machine"), (494, "Mooncake Store", "one pool, one directory")):
        s.rect(x, 78, 438, 352, C.PANEL); s.text(x + 14, 102, head, 15, bold=True); s.text(x + 14, 120, sub, 12.5, C.INK2)
    N, G = C.NETWORK, C.MEMORY
    for i, x in enumerate((44, 262)):
        s.rect(x, 136, 188, 206, C.SURFACE, C.WAIT, r=8); s.text(x + 10, 154, f"machine {i + 1}", 12, C.INK2)
        s.box(x + 12, 162, 164, 45, "vLLM or SGLang", "with a small plug", C.COMPUTE, size=12.5, body_size=11); s.box(x + 12, 240, 164, 44, "LMCache server", "names, copies, cleans", C.INK, size=12.5, body_size=11)
        s.box(x + 12, 296, 164, 36, "ordinary memory", "", G, size=12.5); s.line(x + 60, 208, x + 60, 238, N, 2, arrow=True); s.line(x + 128, 238, x + 128, 208, G, 3, arrow=True)
    s.line(222, 262, 272, 262, G, 2.4, "5 4", arrow=True); s.box(56, 364, 382, 48, "Drives or cloud storage", "a copy of every piece; nobody deletes it by default", C.INK, size=13, body_size=12)
    s.line(138, 334, 138, 362, G, 2.4, arrow=True); s.line(356, 334, 356, 362, G, 2.4, arrow=True)
    s.box(610, 136, 206, 50, "Master", "knows where each name lies", N, size=13.5, body_size=11.5)
    for i, x in enumerate((510, 648, 786)):
        s.rect(x, 226, 130, 116, C.SURFACE, C.WAIT, r=8); s.box(x + 10, 238, 110, 38, "engine", "", C.COMPUTE, size=12.5); s.box(x + 10, 292, 110, 38, "lent memory", "", G, size=12.5); s.line(x + 65, 224, 713 + (i - 1) * 60, 189, N, 1.8, arrow=True)
    s.path("M850,332 C850,376 575,376 575,335", G, 3, arrow=True); s.text(713, 392, "read directly from the lender's memory", 12.5, C.INK2, anchor="middle"); s.text(713, 414, "The master never sees the notes.", 12.5, bold=True, anchor="middle")
    s.source(f"Source: {L}: docs/source/mp; {M}: docs/source/design. LMCache can also sit on top of Mooncake."); s.save("svg/layer-architecture.svg")


def name():
    s = SVG(960, 432, "Anatomy of a name", "The name of one piece of notes in LMCache: model, share of the chip, layer group, fingerprint of this piece and all text before it, customer, and number format.")
    s.heading("Whoever knows the text can compute the name", "One piece of 256 tokens, as LMCache 0.6.0 names it. Real output of its code, invented text")
    parts = [("Qwen/Qwen3-8B", "Model", "another folder, another name", 150, C.INK), ("01000100", "Share", "of which chip, out of how many", 100, C.INK), ("0", "Group", "kind of layer", 76, C.INK), ("3c858293…8dbe6e", "Fingerprint", "of this piece and of all text before it", 190, C.MEMORY), ("tenant-a", "Customer", "keeps customers apart", 124, C.INK), ("x1-eyJr…MTYifQ", "Number format", "here 16 bits; new in 0.6.0", 160, C.INK)]; x = 28
    for i, (t, h, b, w, c) in enumerate(parts):
        s.rect(x, 86, w, 44, C.TINT[c], c, r=6); s.text(x + w / 2, 113, t, 13, bold=True, anchor="middle"); s.text(x + 2, 152, h, 13, bold=True); s.text(x + 2, 169, b, 12, C.INK2, maxw=w - 4); x += w + 20.8
        if i < 5:
            s.text(x - 10.4, 113, "@", 13, C.INK2, True, "middle")
    s.text(28, 246, "What happens to the names of a prompt with four pieces?", 14.5, bold=True)
    for k, (t, keep) in enumerate((("the same text again", 4), ("one word changed in the third piece", 2), ("the first word changed", 0), ("pieces of 128 instead of 256 tokens", 0), ("16-bit notes against 8-bit notes", 0))):
        y = 262 + k * 28; s.text(28, y + 16, t, 13)
        for j in range(4):
            s.rect(300 + j * 74, y, 68, 22, C.GOOD if j < keep else C.TINT[C.BAD], None if j < keep else C.BAD, r=4)
        s.text(612, y + 16, f"{keep} of 4 found" if keep else "nothing found, and no error", 13, C.INK2, keep == 0)
    s.source(f"Source: {L}: lmcache/v1/distributed/key_codec.py and token_hasher.py, run by us in December 2026."); s.save("svg/layer-name.svg")


def store():
    col = {"memory": C.MEMORY, "disk": C.INK, "new": C.COMPUTE, "": C.WAIT}; fr = []
    for f in sim.simulate():
        fr.append(({"who": [("asks: " + f["who"], C.INK)] if f["who"] else [("cleaner", C.BAD)], "mem": [(n, col[f["come"].get(n, "")]) for n in f["memory"]], "drop": [(n, C.BAD) for n in f["dropped"]], "disk": [(str(f["disk"]), C.INK)]}, sim.line(f)))
    Stage("anim/layer-store.svg", "The end of a prompt goes first, and the disk only grows", "One LMCache server. Letters are prompts, numbers their pieces of 256 tokens. Memory holds ten", "Flip-book of ten steps of an LMCache server.",
          {"who": ("Now", 28, 104, 1, 1, 130, 44), "disk": ("Pieces on disk", 28, 186, 1, 1, 130, 44), "mem": ("Ordinary memory", 236, 104, 10, 1, 60, 54), "drop": ("Dropped from memory", 236, 196, 3, 1, 60, 44)}, fr,
          f"Source: simulation in scripts/calc/lmcache_store.py; order of deletion and lookup after the code of {L}.", 372, secs=2.8, legend=[(C.MEMORY, "found in memory"), (C.INK, "fetched from disk"), (C.COMPUTE, "computed now"), (C.WAIT, "kept, not used")])


def finding():
    def node(s, x, y, w, t, c):
        s.box(x, y, w, 32, t, "", c, size=12)

    def ask(s, x, y, w):
        node(s, x + w / 2 - 40, y, 80, "server A", C.COMPUTE)
        for k in range(3):
            node(s, x + k * w / 3, y + 78, w / 3 - 5, "BCD"[k], C.MEMORY); s.line(x + w / 2, y + 34, x + k * w / 3 + w / 6 - 2, y + 75, C.NETWORK, 1.8, arrow=True)

    def master(s, x, y, w):
        node(s, x, y, 78, "server A", C.COMPUTE); node(s, x + w - 72, y, 72, "master", C.NETWORK); node(s, x + w / 2 - 40, y + 78, 80, "server C", C.MEMORY)
        s.line(x + 78, y + 16, x + w - 75, y + 16, C.NETWORK, 1.8, arrow=True); s.line(x + w / 2 - 16, y + 76, x + 40, y + 35, C.MEMORY, 2.6, arrow=True)

    def router(s, x, y, w):
        node(s, x + w / 2 - 40, y, 80, "router", C.NETWORK); node(s, x, y + 78, 80, "server A", C.COMPUTE); node(s, x + w - 80, y + 78, 80, "server C", C.MEMORY)
        s.line(x + w / 2 - 14, y + 34, x + 40, y + 75, C.NETWORK, 1.8, arrow=True); s.line(x + w - 82, y + 94, x + 83, y + 94, C.MEMORY, 2.6, arrow=True)

    def shelf(s, x, y, w):
        node(s, x, y, 80, "server A", C.COMPUTE); node(s, x + w - 80, y, 80, "server C", C.COMPUTE); node(s, x + 14, y + 78, w - 28, "shared files", C.INK)
        s.line(x + 60, y + 75, x + 40, y + 35, C.MEMORY, 2.6, arrow=True); s.line(x + w - 40, y + 34, x + w - 60, y + 75, C.MEMORY, 2.6, arrow=True)
    panels("svg/layer-finding.svg", "Four ways to find out who has the notes", "Purple: the question. Green: the notes", "Panels: ask all neighbors; ask one directory; the router tells; one shared shelf.",
           [("Ask every neighbor", "LMCache between machines", ask, "Simple, and no center can fail. More neighbors mean more questions."), ("Ask the directory", "Mooncake, Alibaba's Tair", master, "One question. If the directory stops, the whole pool pauses."), ("The router tells you", "NVIDIA's KVCR", router, "No question at all. It works only with a router that keeps a list."), ("Go to the shared shelf", "DeepSeek with its file system", shelf, "The name is the path. It needs fast storage and somebody who cleans up.")],
           f"Source: code and documentation of {L}, {M}, KVCR 0.2.1 and DeepSeek's DeepInfer, December 2026.", draw_h=116)


def value():
    fig, ax = K.figure("When notes come back, the gain is large. When little repeats, LMCache is slower", "Time to the first word. Left: long documents asked twice, against reading them again. Right: everyday chats", h=4.4, left=.05, bottom=.225, right=.97, top=.78)
    q = {x["benchmark_id"]: x for x in K.rows("benchmarks.csv")}; a = q["f36-bm-vu-hit"]; lo, hi = (float(v) for v in a["gain_x"].split("-"))
    for x, v, t in ((0, lo, f"{lo:g}× sooner"), (1, hi, f"{hi:g}× sooner")):
        ax.bar(x, v, width=.55, color=C.GOOD); ax.text(x, v + 1, t, ha="center", fontweight="bold")
    ax.set_ylim(0, 41); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.set_xticks([0, 1], ["1,000 tokens\nfound again", "80,000 tokens\nfound again"]); ax.set_xlim(-.5, 4.2)
    ax2 = fig.add_axes((.62, .225, .35, .555)); ax2.grid(False)
    for x, v, t, c in ((0, 128, "128 ms", C.WAIT), (1, 206, "206 ms", C.BAD)):
        ax2.bar(x, v, width=.55, color=c); ax2.text(x, v + 6, t, ha="center", fontweight="bold")
    ax2.set_xticks([0, 1], ["vLLM's own\noffloading", "LMCache"]); ax2.set_yticks([]); ax2.set_ylim(0, 260); ax2.spines["left"].set_visible(False)
    K.save(fig, "charts/layer-value.svg", "Source: Amsterdam and IBM Research study, September 2026 (grade B): Llama 3.2 3B on an RTX 4000 Ada, vLLM 0.16, LMCache 0.4.7, the older design inside the engine. Left: the chip's own cache is switched off, so it is a ceiling.", "When a cache layer pays", f"Hit: {a['gain_x']} times sooner; little reuse: 206 against 128 ms.")


def chosen():
    r = {q["store"]: int(q["results"]) for q in calc("cache_backends.csv")}; tot = sum(v for k, v in r.items() if k != "none")
    g = [("Built into SGLang (HiCache)", r["hicache"], C.COMPUTE), ("Built into vLLM", r["vllm-simple"] + r["vllm-native"], C.COMPUTE), ("Mooncake", r["mooncake"], C.MEMORY), ("Built into TensorRT-LLM and others", r["native"], C.COMPUTE), ("Others (Google, AMD, TokenSpeed)", r["raiden"] + r["kvstore"] + r["umbp"] + r["umbp-linker"], C.WAIT), ("LMCache", r["lmcache"], C.MEMORY)]
    assert sum(v for _, v, _ in g) == tot
    fig, ax = K.figure("Tests that keep notes outside the chip mostly use the engine's own store", f"{tot} InferenceX results for coding agents that keep notes outside the chip, by store", h=3.9, left=.32, bottom=.13, right=.94, top=.8)
    for i, (n, v, c) in enumerate(sorted(g, key=lambda q: q[1])):
        ax.barh(i, v, color=c, height=.6); ax.text(v + 4, i, f"{v}  ({100 * v / tot:.0f}%)", va="center", fontweight="bold")
    ax.set_yticks(range(len(g)), [n for n, _, _ in sorted(g, key=lambda q: q[1])]); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False); ax.set_xlim(0, 285)
    K.save(fig, "charts/layer-chosen.svg", "Source: InferenceX, 7 models, read 30 December 2026; data/calc/cache_backends.csv. Submitters declare the store. Many are chip makers, so a result is not a customer.", "Stores used in public tests", "; ".join(f"{n}: {v}" for n, v, _ in g))


if __name__ == "__main__":
    timeline(); family(); architecture(); name(); store(); finding(); value(); chosen()
