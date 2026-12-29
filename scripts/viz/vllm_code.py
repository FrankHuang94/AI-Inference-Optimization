"""Pictures for the vLLM deep dive that describe the code at v0.36.0. History and community charts are in vllm_history.py."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG

V = "vLLM v0.36.0, commit 770a0d5 (25 December 2026)"


def architecture():
    s = SVG(960, 650, "vLLM processes and components",
            "Clients talk to an API server process that turns text into tokens. An engine core process holds the scheduler and the KV cache manager. "
            "One worker process per GPU holds the model runner, the kernels, the weights and the KV cache. Results flow back the same way.")
    s.heading("Three kinds of process: one talks, one decides, one computes", "What runs when you start one vLLM server on two GPUs")
    s.box(28, 86, 150, 60, "Client", "OpenAI-style request", C.INK, body_size=12)
    s.rect(214, 78, 718, 142, C.PANEL, C.INK2)
    s.text(230, 100, "1  API server process", 15, bold=True); s.text(918, 100, "runs on CPU", 12.5, C.INK2, anchor="end")
    for x, t, b in [(230, "HTTP routes", "chat, completions, Anthropic-style messages"), (404, "Input processor", "chat template, text to tokens"),
                    (578, "AsyncLLM", "tracks requests, streams results"), (752, "Output processor", "tokens to text, stop strings")]:
        s.box(x, 116, 162, 88, t, b, C.INK, body_size=12, fill="#ffffff")
    s.rect(214, 262, 718, 148, C.TINT[C.COMPUTE], C.COMPUTE)
    s.text(230, 285, "2  Engine core process", 15, bold=True); s.text(918, 285, "one per copy of the model", 12.5, C.INK2, anchor="end")
    for x, t, b in [(230, "Busy loop", "take input, run a step, repeat"), (404, "Scheduler", "who gets how many tokens this step"),
                    (578, "KV cache manager", "hands out memory blocks, finds reusable ones"), (752, "Executor", "sends the plan to every worker")]:
        s.box(x, 302, 162, 92, t, b, C.COMPUTE, body_size=12, fill="#ffffff")
    for i in range(2):
        x = 214 + i * 388
        s.rect(x, 452, 330, 142, C.TINT[C.MEMORY], C.MEMORY)
        s.text(x + 16, 475, f"3  Worker process, GPU {i}", 15, bold=True)
        s.box(x + 10, 490, 100, 90, "Model runner", "builds inputs, runs the pass", C.MEMORY, body_size=11.5, fill="#ffffff", size=13)
        s.box(x + 115, 490, 100, 90, "Kernels", "attention and matrix code", C.MEMORY, body_size=11.5, fill="#ffffff", size=13)
        s.box(x + 220, 490, 100, 90, "GPU memory", "weights and KV blocks", C.MEMORY, body_size=11.5, fill="#ffffff", size=13)
    s.line(178, 108, 212, 108, arrow=True); s.line(212, 132, 180, 132, C.GOOD, arrow=True)
    s.line(485, 206, 485, 260, C.NETWORK, 2.2, arrow=True); s.line(833, 260, 833, 206, C.NETWORK, 2.2, arrow=True)
    s.text(496, 245, "ZeroMQ messages: token ids", 12.5, C.INK2); s.text(822, 245, "new tokens", 12.5, C.INK2, anchor="end")
    s.line(390, 396, 390, 450, C.NETWORK, 2.2, arrow=True); s.line(756, 396, 756, 450, C.NETWORK, 2.2, arrow=True)
    s.text(402, 434, "shared memory: this step's plan", 12.5, C.INK2)
    s.line(546, 522, 600, 522, C.NETWORK, 2.2, arrow=True); s.line(600, 540, 546, 540, C.NETWORK, 2.2, arrow=True); s.text(573, 512, "GPU link", 11.5, C.INK2, anchor="middle")
    s.text(28, 180, "Process count", 13, bold=True)
    s.text(28, 199, "1 API server\n+ 1 engine core\n+ 1 worker per GPU\n= 4 for two GPUs", 12.5, C.INK2)
    s.source(f"Source: {V}: docs/design/arch_overview.md, v1/engine/core.py, v1/executor/multiproc_executor.py, v1/worker/gpu/model_runner.py.")
    s.save("svg/vllm-architecture.svg")


# --- toy simulation with the scheduler's real rules -------------------------------------------------------------
BUDGET, BLOCK, POOL = 8, 4, 8


def simulate():
    """The scheduler and block-pool rules of vLLM v0.36.0, on toy sizes.

    Running requests first, then waiting ones, inside one token budget. Blocks are taken from the front of a free queue. When a
    request ends or is evicted, blocks without a fingerprint go to the front of that queue and full, fingerprinted blocks to the
    back, last block of the request first (block_pool.py: get_new_blocks, touch, free_blocks). A fingerprint survives until its
    block is taken again. A lookup always leaves at least one token to compute.
    """
    reqs = {"A": dict(prompt=6, out=6), "B": dict(prompt=10, out=7), "C": dict(prompt=7, out=5)}
    for r in reqs.values():
        r.update(done=0, made=0, blocks=[])
    label = lambda k, i: "opening" if i == 0 and k in "AC" else f"{k}{i}"      # A and C share their first block of text
    waiting, running, frames = ["A", "B"], [], []
    owner, mark, queue = [set() for _ in range(POOL)], [None] * POOL, list(range(POOL))

    def grow(k, n):
        r = reqs[k]
        need = -(-(r["done"] + n) // BLOCK) - len(r["blocks"])
        if need > len(queue):
            return False
        for _ in range(max(need, 0)):
            i = queue.pop(0); mark[i] = None; owner[i].add(k); r["blocks"].append(i)
        r["done"] += n
        for j in range(r["done"] // BLOCK):                 # full blocks get a fingerprint
            mark[r["blocks"][j]] = label(k, j)
        return True

    def free(k):
        front, back = [], []
        for i in reversed(reqs[k]["blocks"]):
            owner[i].discard(k)
            if not owner[i]:
                (back if mark[i] else front).append(i)
        queue[:0] = front; queue.extend(back)
        reqs[k]["blocks"] = []

    for step in range(1, 14):
        if step == 3:
            waiting.append("C")
        left, plan, notes, evicted, i = BUDGET, [], [], False, 0
        while i < len(running) and left:
            k = running[i]; r = reqs[k]
            n = min(r["prompt"] + r["made"] - r["done"], left)
            kind = "prompt" if r["done"] < r["prompt"] else "output"
            while not grow(k, n):
                v = running.pop(); free(v); reqs[v]["done"] = 0; waiting.insert(0, v); evicted = True
                notes.append(f"No free block. {v}, admitted last, gives up its memory and goes back to the queue.")
                if v == k:
                    break
            if k not in running:
                break
            plan.append((k, n, kind)); left -= n; i += 1
        while waiting and left and not evicted:
            k = waiting[0]; r = reqs[k]; total = r["prompt"] + r["made"]
            hits = []
            while (len(hits) + 1) * BLOCK < total and label(k, len(hits)) in mark:
                hits.append(mark.index(label(k, len(hits))))
            for h in hits:
                if h in queue:
                    queue.remove(h)
                owner[h].add(k)
            r["blocks"], r["done"] = list(hits), len(hits) * BLOCK
            n = min(total - r["done"], left)
            if not grow(k, n):
                free(k); r["done"] = 0
                break
            waiting.pop(0); running.append(k); plan.append((k, n, "prompt")); left -= n
            if hits:
                notes.append(f"{k} starts with the same {BLOCK} tokens as A, so it reuses A's block instead of computing it." if not r["made"] else
                             f"{k} returns. {len(hits) * BLOCK} of its {total} tokens are still in memory, so only {n} are computed again.")
        gone = []
        for k, n, kind in plan:
            r = reqs[k]
            if r["done"] == r["prompt"] + r["made"]:
                r["made"] += 1
                if r["made"] == r["out"]:
                    gone.append(k)
        if not notes:
            names = lambda ks: ks[0] if len(ks) == 1 else ", ".join(ks[:-1]) + " and " + ks[-1]
            pr, ou = [p[0] for p in plan if p[2] == "prompt"], [p[0] for p in plan if p[2] == "output"]
            if ou:
                notes.append(f"{names(ou)} {'is' if len(ou) == 1 else 'are'} writing, so {'it gets' if len(ou) == 1 else 'each gets'} one token first.")
            if pr:
                notes.append(f"{names(pr)} fill{'s' if len(pr) == 1 else ''} the rest of the budget with prompt tokens." if ou
                             else f"{names(pr)} fill the budget with prompt tokens. B's prompt is cut into pieces to fit.")
            elif left:
                notes.append(f"{left} token slots stay empty.")
        frames.append(dict(step=step, waiting=list(waiting), plan=plan, pool=[sorted(o) for o in owner], made={k: r["made"] for k, r in reqs.items()}))
        for k in gone:
            running.remove(k); free(k)
            notes.append(f"{k} is finished and frees its memory.")
        frames[-1]["note"] = " ".join(notes)
        if not running and not waiting:
            break
    return frames


def scheduler_animation():
    fr = simulate()
    s = SVG(960, 440, "One request after another moving through the vLLM scheduler",
            "Flip-book of scheduler steps. Each step fills one token budget: running requests first, then waiting prompts. Memory blocks fill, are shared, run out and are freed.")
    s.heading("Every step, the scheduler fills one budget: writers first, then readers", "Toy model with the real rules: 8 tokens per step, 4 per memory block. On an H100 server the defaults are 8,192 and 64.")
    s.text(28, 100, "Waiting", 14, bold=True); s.text(200, 100, "This step's token budget", 14, bold=True); s.text(610, 100, "KV cache blocks on the GPU", 14, bold=True)
    s.legend([(C.COMPUTE, "prompt token"), (C.MEMORY, "output token")], 200, 212)
    s.legend([(C.MEMORY, "in use"), (C.GOOD, "shared")], 610, 268)
    for i in range(BUDGET):
        s.rect(200 + i * 46, 116, 42, 62, C.SURFACE, C.WAIT, 1.2, 6, "4 3")
    for i in range(POOL):
        s.rect(610 + (i % 4) * 80, 116 + (i // 4) * 66, 74, 58, C.SURFACE, C.WAIT, 1.2, 6, "4 3")
    s.text(28, 268, "Tokens written so far", 14, bold=True)

    def draw(i):
        f = fr[i]
        s.rect(830, 22, 102, 30, C.INK, r=15); s.text(881, 42, f"Step {f['step']} of {len(fr)}", 13.5, "#ffffff", True, "middle")
        for j, k in enumerate(f["waiting"]):
            s.rect(28, 116 + j * 42, 108, 34, C.TINT[C.WAIT], C.WAIT, r=6); s.text(82, 138 + j * 42, f"Request {k}", 13.5, anchor="middle")
        if not f["waiting"]:
            s.text(28, 138, "empty", 13.5, C.INK3)
        x = 0
        for k, n, kind in f["plan"]:
            for _ in range(n):
                s.rect(200 + x * 46, 116, 42, 62, C.COMPUTE if kind == "prompt" else C.MEMORY, r=6)
                s.text(221 + x * 46, 153, k, 17, "#ffffff", True, "middle"); x += 1
        for b, own in enumerate(f["pool"]):
            if own:
                xx, yy = 610 + (b % 4) * 80, 116 + (b // 4) * 66
                s.rect(xx, yy, 74, 58, C.GOOD if len(own) > 1 else C.MEMORY, r=6)
                s.text(xx + 37, yy + 35, " + ".join(own), 15, "#ffffff", True, "middle")
        for j, k in enumerate("ABC"):
            y = 292 + j * 26
            s.text(28, y, f"Request {k}", 13, C.INK2)
            for t in range(f["made"][k]):
                s.rect(112 + t * 20, y - 13, 17, 17, C.GOOD, r=4)
        s.rect(28, 366, 904, 40, C.PANEL, r=8); s.text(44, 391, f["note"], 14.5, C.INK, maxw=880)
    s.frames(draw, len(fr), 1.5)
    s.source(f"Source: simulation in scripts/viz/vllm_code.py, following scheduler.py and block_pool.py in {V}.")
    s.save("anim/vllm-scheduler.svg")


def paged_memory():
    s = SVG(960, 400, "Reserved memory compared with paged memory",
            "Before: each request reserves a long strip for its longest possible answer and most of it is empty. After: each request takes small blocks as it grows, recorded in a block table.")
    s.heading("The core idea: hand out memory in small blocks, as an operating system does", "Same GPU memory, 32 blocks. Illustrative request lengths.")
    used = [(5, 12), (3, 12)]
    s.text(28, 96, "Before: reserve the longest possible answer", 14.5, bold=True)
    cell = 26
    for r, (u, tot) in enumerate(used):
        for i in range(tot):
            s.rect(28 + (r * 12 + i) % 16 * cell, 112 + (r * 12 + i) // 16 * cell, cell - 3, cell - 3, C.MEMORY if i < u else C.TINT[C.BAD], "none" if i < u else C.BAD, 1, 4)
            if i < u:
                s.text(28 + (r * 12 + i) % 16 * cell + 11.5, 128 + (r * 12 + i) // 16 * cell, "AB"[r], 12.5, "#ffffff", True, "middle")
    for i in range(24, 32):
        s.rect(28 + i % 16 * cell, 112 + i // 16 * cell, cell - 3, cell - 3, C.SURFACE, C.WAIT, 1, 4, "3 2")
    s.text(28, 188, "Two requests fit. 16 of 24 reserved blocks hold nothing, and a third request needs 12 but only 8 remain.", 13, C.INK2, maxw=420)
    s.text(500, 96, "After: take one block at a time", 14.5, bold=True)
    layout = "ABCADEBFACDBEAFCDBAECF"
    for i in range(32):
        k = layout[i] if i < len(layout) else ""
        s.rect(500 + i % 16 * cell, 112 + i // 16 * cell, cell - 3, cell - 3, C.MEMORY if k else C.SURFACE, "none" if k else C.WAIT, 1, 4, "" if k else "3 2")
        if k:
            s.text(511.5 + i % 16 * cell, 128 + i // 16 * cell, k, 12.5, "#ffffff", True, "middle")
    s.text(500, 188, "Six requests fit. Blocks need not sit side by side, because a table records where each one is.", 13, C.INK2, maxw=420)
    s.text(500, 252, "Block table for request A", 14, bold=True)
    pos = [i for i, k in enumerate(layout) if k == "A"]
    for j, p in enumerate(pos):
        s.rect(500 + j * 82, 264, 76, 46, C.TINT[C.MEMORY], C.MEMORY, r=6)
        s.text(538 + j * 82, 283, f"part {j + 1}", 12, C.INK2, anchor="middle"); s.text(538 + j * 82, 301, f"block {p}", 13, bold=True, anchor="middle")
    s.text(28, 252, "What the paper measured", 14, bold=True)
    s.text(28, 274, "Earlier systems used only 20.4% to 38.2% of KV cache memory for real tokens. Paging wastes at most part of one block per request.", 13, C.INK2, maxw=420)
    s.text(500, 336, "In v0.36.0 a block holds 64 tokens by default. The 2023 paper used 16.", 13, C.INK2)
    s.source(f"Source: Kwon et al., SOSP 2023 (arXiv 2309.06180); default block size from vllm/config/cache.py in {V}.")
    s.save("svg/vllm-paged-memory.svg")


def hash_chain():
    s = SVG(960, 360, "Finding reusable memory by fingerprint",
            "Each full block gets a fingerprint made from its own tokens and the fingerprint of the block before it. A new request with the same opening finds the same fingerprints.")
    s.heading("A chain of fingerprints finds every reusable block", "Each fingerprint covers the block and everything before it, so a match means the whole opening is identical")

    def row(y, name, cells):
        s.text(28, y + 30, name, 14, bold=True)
        for i, (t, h, st) in enumerate(cells):
            x = 170 + i * 196
            c = {"done": C.MEMORY, "hit": C.GOOD, "new": C.COMPUTE}[st]
            s.rect(x, y, 176, 52, C.TINT[c], c, r=8); s.text(x + 88, y + 21, t, 12.5, C.INK, anchor="middle")
            s.text(x + 88, y + 41, h, 12.5, C.INK2, anchor="middle", mono=True)
            if i:
                s.line(x - 19, y + 26, x - 2, y + 26, arrow=True)
    row(88, "Request 1", [("system prompt, part 1", "hash 7f3a", "done"), ("system prompt, part 2", "hash c81e", "done"), ("question 1", "hash 02bd", "done")])
    row(190, "Request 2", [("system prompt, part 1", "hash 7f3a", "hit"), ("system prompt, part 2", "hash c81e", "hit"), ("question 2", "hash e94c", "new")])
    for i in range(2):
        s.line(258 + i * 196, 188, 258 + i * 196, 142, C.GOOD, 2, "5 4", arrow=True)
    s.text(356, 170, "same fingerprint, so reuse", 12.5, C.INK2, anchor="middle")
    s.text(762, 214, "different text:", 13, C.INK2); s.text(762, 232, "compute only this", 13, C.INK2)
    s.legend([(C.MEMORY, "already in memory"), (C.GOOD, "reused"), (C.COMPUTE, "computed now")], 170, 274)
    s.text(28, 308, "Freed blocks keep their fingerprint and wait in a queue. The one unused for longest is overwritten first. Only full blocks are shared by default.", 13, C.INK2, maxw=900)
    s.source(f"Source: {V}: docs/design/prefix_caching.md, v1/core/kv_cache_utils.py and block_pool.py. Fingerprints shown are invented; the real ones are SHA-256.")
    s.save("svg/vllm-hash-chain.svg")


def async_schedule():
    s = SVG(960, 340, "Planning the next step while the GPU runs the current one",
            "Without overlap the GPU waits while the CPU plans. With overlap the CPU plans step N plus 1 during step N and the GPU runs back to back.")
    s.heading("Planning overlaps computing, so the GPU stops waiting for Python", "Simplified. Relative lengths are illustrative.")
    x0, u = 150, 128

    def lane(y, name, items):
        s.text(x0 - 12, y + 21, name, 13, C.INK2, anchor="end")
        for a, b, t, c in items:
            if c == C.WAIT:
                s.rect(x0 + a * u + 1, y, (b - a) * u - 2, 32, C.TINT[C.WAIT], C.WAIT, 1, 5, "4 3"); s.text(x0 + (a + b) / 2 * u, y + 21, t, 12, C.INK2, anchor="middle")
            else:
                s.rect(x0 + a * u + 1, y, (b - a) * u - 2, 32, c, r=5); s.text(x0 + (a + b) / 2 * u, y + 21, t, 12.5, "#ffffff", True, "middle")
    s.text(28, 92, "Before: one after the other", 14.5, bold=True)
    lane(104, "CPU", [(0, .5, "plan 1", C.INK2), (1.5, 2, "plan 2", C.INK2), (3, 3.5, "plan 3", C.INK2), (4.5, 5, "plan 4", C.INK2)])
    lane(140, "GPU", [(.5, 1.5, "run 1", C.COMPUTE), (1.5, 2, "waits", C.WAIT), (2, 3, "run 2", C.COMPUTE), (3, 3.5, "waits", C.WAIT), (3.5, 4.5, "run 3", C.COMPUTE), (4.5, 5, "waits", C.WAIT), (5, 6, "run 4", C.COMPUTE)])
    s.text(28, 210, "Now: two steps in flight", 14.5, bold=True)
    lane(222, "CPU", [(0, .5, "plan 1", C.INK2), (.5, 1, "plan 2", C.INK2), (1.5, 2, "plan 3", C.INK2), (2.5, 3, "plan 4", C.INK2)])
    lane(258, "GPU", [(.5, 1.5, "run 1", C.COMPUTE), (1.5, 2.5, "run 2", C.COMPUTE), (2.5, 3.5, "run 3", C.COMPUTE), (3.5, 4.5, "run 4", C.COMPUTE)])
    s.text(x0 + 4.62 * u, 279, "four steps done earlier", 13, C.INK2)
    s.source(f"Source: {V}: v1/core/sched/async_scheduler.py and step_with_batch_queue in v1/engine/core.py. Default depth is 2.")
    s.save("svg/vllm-async-scheduling.svg")


def runner():
    s = SVG(960, 420, "Inside one worker step",
            "The model runner updates request rows on the GPU, picks a recorded graph, runs layers through interchangeable attention and matrix kernels, then samples and copies tokens out.")
    s.heading("Inside a worker: keep the data on the GPU and record the path once", "One step of the model runner, left to right")
    steps = [("1 Update rows", "each request keeps one fixed row; only changes are sent"), ("2 Build inputs", "small GPU programs gather tokens and positions"),
             ("3 Pick a graph", "a recorded sequence of GPU commands for this batch size"), ("4 Run the layers", "attention, then feed-forward or experts"),
             ("5 Sample", "choose the next token, check drafts"), ("6 Copy out", "in the background, while the next step starts")]
    for i, (t, b) in enumerate(steps):
        c = [C.MEMORY, C.COMPUTE, C.COMPUTE, C.COMPUTE, C.COMPUTE, C.NETWORK][i]
        s.box(28 + i * 153, 84, 138, 112, t, b, c, size=13.5, body_size=12)
        if i:
            s.line(28 + i * 153 - 14, 140, 28 + i * 153 - 1, 140, arrow=True)
    s.path("M556,198 L556,232", C.INK2, 1.5, arrow=True)
    s.rect(28, 234, 904, 142, C.PANEL)
    s.text(44, 258, "Step 4 calls a kernel chosen for the chip and the model", 14.5, bold=True)
    for x, w, t, b in [(44, 280, "Attention kernels", "FlashAttention, FlashInfer, Triton and TRTLLM-GEN; separate ones for latent and sparse attention"),
                       (340, 280, "Matrix and expert kernels", "CUTLASS, TRTLLM-GEN and CuTeDSL, by number format"), (636, 280, "Compiler", "torch.compile fuses small operations; on by default at level O2")]:
        s.box(x, 272, w, 90, t, b, C.COMPUTE, body_size=12.5, fill="#ffffff")
    s.source(f"Source: {V}: docs/design/model_runner_v2.md, docs/design/optimization_levels.md, README.md, v1/attention/backends/registry.py.")
    s.save("svg/vllm-runner.svg")


def machines():
    s = SVG(960, 440, "Four ways to spread vLLM over many GPUs",
            "Tensor parallel splits every layer. Pipeline parallel gives each GPU some layers. Data plus expert parallel copies attention and spreads experts. Disaggregation gives prefill and decode separate instances.")
    s.heading("Four ways to use many GPUs, and when each one fits")
    P = [(28, "Split every layer", "tensor parallel, -tp", "The model does not fit on one GPU, and the GPUs share a fast link."),
         (260, "Split by layers", "pipeline parallel, -pp", "The model spans machines, or the GPU count does not divide evenly."),
         (492, "Copy attention, spread experts", "data and expert parallel, -dp", "Large mixture-of-experts models such as DeepSeek."),
         (724, "Separate reading and writing", "KV connector, --kv-transfer-config", "Long prompts slow down people who are waiting for words.")]
    for i, (x, t, f, w) in enumerate(P):
        s.rect(x, 66, 208, 334, C.PANEL)
        yy = s.text(x + 14, 92, t, 14.5, bold=True, maxw=186)
        s.text(x + 14, max(yy, 130), f, 12, C.INK2, maxw=188)
        top = 178
        if i == 0:
            for g in range(4):
                s.rect(x + 14 + g * 47, top, 42, 120, C.TINT[C.COMPUTE], C.COMPUTE, r=6); s.text(x + 35 + g * 47, top + 18, f"GPU{g}", 11.5, anchor="middle")
                for l in range(4):
                    s.rect(x + 20 + g * 47, top + 28 + l * 22, 30, 15, C.COMPUTE, r=3)
        elif i == 1:
            for g in range(4):
                s.rect(x + 14, top + g * 31, 184, 27, C.TINT[C.COMPUTE], C.COMPUTE, r=6); s.text(x + 24, top + 18 + g * 31, f"GPU{g}: layers {g * 20 + 1} to {g * 20 + 20}", 12)
        elif i == 2:
            for g in range(4):
                s.rect(x + 14 + g * 47, top, 42, 56, C.TINT[C.MEMORY], C.MEMORY, r=6); s.text(x + 35 + g * 47, top + 18, f"GPU{g}", 11.5, anchor="middle"); s.text(x + 35 + g * 47, top + 41, "copy", 12, C.INK2, anchor="middle")
                s.rect(x + 14 + g * 47, top + 64, 42, 56, C.COMPUTE, r=6); s.text(x + 35 + g * 47, top + 88, "experts", 9.5, "#ffffff", True, "middle"); s.text(x + 35 + g * 47, top + 104, f"{g * 64 + 1}+", 11, "#ffffff", True, "middle")
        else:
            s.box(x + 14, top, 184, 44, "Prefill instances", "", C.COMPUTE, size=13); s.box(x + 14, top + 76, 184, 44, "Decode instances", "", C.MEMORY, size=13)
            s.line(x + 106, top + 46, x + 106, top + 74, C.NETWORK, 2.4, arrow=True); s.text(x + 116, top + 65, "KV cache", 12, C.INK2)
        s.text(x + 14, 326, "Fits when", 12.5, bold=True); s.text(x + 14, 345, w, 12.5, C.INK2, maxw=186)
    s.source(f"Source: {V}: docs/serving/parallelism_scaling.md, expert_parallel_deployment.md and docs/features/disagg_prefill.md. Expert and layer counts are examples.")
    s.save("svg/vllm-machines.svg")


if __name__ == "__main__":
    architecture(); scheduler_animation(); paged_memory(); hash_chain(); async_schedule(); runner(); machines()
    if "--trace" in sys.argv:
        for f in simulate():
            print(f)
