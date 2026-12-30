"""Pictures for page 1.1. The two charts come from the roofline model in labs/roofline (Llama 3.1 8B, one H100, 16-bit)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "labs/roofline"))
import palette as C
from svgkit import SVG
import chartkit as K
import lab


def two_jobs():
    s = SVG(960, 400, "Prefill reads all at once; decode writes one token at a time", "Left: six prompt tokens go through the model together in one pass. Right: each new token needs its own pass, and each pass reads all the weights again.")
    s.heading("One pass reads the whole prompt; every new word needs its own pass", "The same model, the same weights, two different jobs")
    s.text(28, 96, "Prefill: read the prompt", 16, bold=True); s.text(496, 96, "Decode: write the answer", 16, bold=True)
    for i, w in enumerate(["Why", "is", "the", "sky", "blue", "?"]):
        s.box(28 + i * 70, 112, 64, 34, w, "", C.INK, size=13, fill=C.PANEL, stroke=C.INK3); s.line(60 + i * 70, 148, 60 + i * 70, 172, C.COMPUTE, 2, arrow=True)
    s.box(28, 176, 414, 62, "One pass of the model", "all six tokens share one read of the weights", C.COMPUTE)
    s.line(235, 240, 235, 262, C.GOOD, 2, arrow=True); s.box(170, 266, 130, 34, "Because", "", C.GOOD, size=13)
    for i, w in enumerate(["sunlight", "scatters", "off", "air"]):
        x = 496 + i * 111
        s.box(x, 176, 100, 62, "Pass", "all weights again", C.MEMORY, size=13, body_size=11.5); s.line(x + 50, 240, x + 50, 262, C.GOOD, 2, arrow=True); s.box(x, 266, 100, 34, w, "", C.GOOD, size=13)
        if i < 3:
            s.path(f"M{x + 102},283 L{x + 106},283 L{x + 106},207 L{x + 110},207", C.INK2, 1.5, arrow=True)
    s.box(28, 318, 414, 44, "Limited by arithmetic", "", C.COMPUTE, size=14, fill="#ffffff"); s.box(496, 318, 433, 44, "Limited by reading memory", "", C.MEMORY, size=14, fill="#ffffff")
    s.source("Schematic. Words stand in for tokens. This repo, December 2026.")
    s.save("svg/pd-two-jobs.svg")


def work_per_byte():
    m, h = lab.LLAMA_8B, lab.H100_FP16
    r = lambda t: t[0] / t[1]
    items = [("Write, 1 user", r(lab.decode_step(m, 1, 1000)), C.MEMORY), ("Write, 32 users together", r(lab.decode_step(m, 32, 1000)), C.MEMORY), ("Write, 128 users together", r(lab.decode_step(m, 128, 1000)), C.MEMORY),
             ("Read a 100-token prompt", r(lab.prefill_step(m, 100)), C.COMPUTE), ("Read a 1,000-token prompt", r(lab.prefill_step(m, 1000)), C.COMPUTE), ("Read a 10,000-token prompt", r(lab.prefill_step(m, 10_000)), C.COMPUTE)]
    bal = h["flops"] / h["bandwidth"]
    fig, ax = K.figure("Reading a prompt does about a thousand times more work with each byte", "Operations for each byte read from memory. Llama 3.1 8B, 16-bit. Each mark is ten times the last.", h=4.6, left=.27, bottom=.2, right=.94)
    for i, (n, v, c) in enumerate(items[::-1]):
        ax.barh(i, v, height=.56, color=c, left=0); ax.text(v * 1.18, i, f"{v:,.0f}", va="center", fontweight="bold")
    ax.axvline(bal, color=C.INK2, lw=1.5, ls=(0, (6, 4))); ax.text(bal * 1.12, 5.62, f"An H100 can do {bal:.0f}", fontsize=10, color=C.INK2, va="center")
    ax.set_xscale("log"); ax.set_xlim(.7, 60000); ax.set_ylim(-.6, 5.95); ax.set_yticks(range(6), [q[0] for q in items[::-1]]); ax.xaxis.set_major_formatter(lambda v, _: f"{v:,.0f}"); ax.grid(axis="y", visible=False); ax.minorticks_off(); ax.set_xlabel("Left of the line, memory is the limit. Right of it, arithmetic is.")
    K.save(fig, "charts/pd-work-per-byte.svg", "Source: this repo's model in labs/roofline/lab.py, December 2026; Llama 3.1 8B configuration file and NVIDIA H100 data sheet. 1,000 tokens of context while writing.",
           "Operations per byte for reading and writing", "; ".join(f"{n}: {v:,.0f}" for n, v, _ in items) + f". The chip's own balance is {bal:.0f}.")


def interference():
    s = SVG(960, 420, "A long prompt can stall everyone who is waiting for words", "Three ways to mix reading and writing on a chip: read the whole prompt first, cut it into chunks, or use a separate machine.")
    s.heading("One long prompt can freeze every other answer; two fixes exist", "Each block is a slice of one chip's time. Relative lengths are illustrative.")
    def row(y, label, note, blocks):
        s.text(28, y + 20, label, 14.5, bold=True); s.text(28, y + 40, note, 12.5, C.INK2, maxw=250)
        x = 300
        for w, k in blocks:
            c = {"w": C.MEMORY, "r": C.COMPUTE, "m": C.COMPUTE}[k]
            s.rect(x, y, w - 3, 40, c, r=4)
            if k == "m":
                s.rect(x, y + 26, w - 3, 14, C.MEMORY, r=4)
            if w >= 90:
                s.text(x + w / 2, y + 25, "reading a long prompt", 12.5, "#ffffff", True, "middle")
            x += w
    row(92, "Read first", "Writers stop until the prompt is done", [(26, "w")] * 5 + [(260, "r")] + [(26, "w")] * 6)
    s.path("M430,150 L430,140 M430,146 L690,146 M690,150 L690,140", C.BAD, 2); s.text(560, 164, "nobody gets a word", 12.5, C.BAD, True, "middle")
    row(196, "Cut into chunks", "A slice of the prompt rides along with each writing step", [(26, "w")] * 5 + [(44, "m")] * 7 + [(26, "w")] * 6)
    s.text(300, 256, "every step is a little slower, but no one freezes", 12.5, C.INK2)
    row(290, "Separate machines", "Card 2.8. Costs a transfer of the cache", [(26, "w")] * 18)
    s.rect(430, 338, 257, 26, C.COMPUTE, r=4); s.text(558, 356, "another machine reads", 12.5, "#ffffff", True, "middle"); s.path("M689,351 L712,351 L712,334", C.NETWORK, 2, arrow=True); s.text(722, 356, "cache is sent over", 12.5, C.INK2)
    s.legend([(C.MEMORY, "writing one token for each user"), (C.COMPUTE, "reading a prompt")], 300, 392)
    s.source("Schematic. Chunking: Agrawal et al., Sarathi (arXiv 2308.16369, 2023). Splitting: Patel et al., Splitwise (arXiv 2311.18677, 2023).")
    s.save("svg/pd-interference.svg")


def time_share():
    """Rates measured by InferenceX on one idle server (4 x H200, MiniMax-M2.5, FP8). Two prompt lengths give a fixed start and a cost for each further token."""
    q8, q1 = ([q for q in K.rows("curves.csv") if q["curve_id"] == c and q["concurrency"] == "1"][0] for c in ("f-cv-m25-h200", "f-cv-m25-h200-short"))
    dec = 1 / float(q8["speed_per_user_tps"]); t8, t1 = float(q8["ttft_median_s"]), float(q1["ttft_median_s"])
    pre = (t8 - t1) / (.9 * (8192 - 1024)); start = t1 - .9 * 1024 * pre      # requests draw 80% to 100% of the nominal length
    w = {q["workload_id"]: float(q["value"]) for q in K.rows("workloads.csv") if q["value"].replace(".", "").isdigit()}
    def find(wl, metric, val):
        assert any(q["workload"] == wl and q["metric"] == metric and float(q["value"] or 0) == val for q in K.rows("workloads.csv")), (wl, metric, val); return val
    items = [("Chat (Azure, 2023)", find("chat", "input_tokens", 1020), find("chat", "output_tokens", 129)), ("Reasoning (Alibaba)", find("reasoning", "input_tokens", 3680), find("reasoning", "output_tokens", 1666)),
             ("Long document (Alibaba)", find("long_document", "input_tokens", 5712), find("long_document", "output_tokens", 522)), ("Code completion (Azure, 2023)", find("code_completion_2023", "input_tokens", 1500), find("code_completion_2023", "output_tokens", 13)),
             ("Coding agent, text in the cache", find("coding_agent", "new_input_tokens", 875), find("coding_agent", "output_tokens", 214)), ("Coding agent, nothing cached", 119000 + 875, 214)]
    fig, ax = K.figure("Writing takes most of the time, except for tiny answers and huge new prompts", "Share of model time for one request on an idle server. A model built from measured speeds.", h=4.9, left=.3, bottom=.17, right=.96, top=.78)
    out = []
    for i, (n, a, b) in enumerate(items[::-1]):
        r, d = start + a * pre, b * dec; s = 100 * r / (r + d)
        ax.barh(i, s, height=.58, color=C.COMPUTE); ax.barh(i, 100 - s, left=s, height=.58, color=C.MEMORY)
        ax.text(max(s, 0) + 1.2 if s < 30 else s / 2, i, f"{s:.0f}% reading" if s >= 1 else "under 1% reading", va="center", ha="left" if s < 30 else "center", color="white", fontweight="bold", fontsize=10.5); out.append(f"{n}: {s:.0f}% reading")
    ax.set_yticks(range(len(items)), [f"{n}\n{a:,.0f} in, {b:,.0f} out" for n, a, b in items[::-1]], fontsize=10); ax.set_xlim(0, 100); ax.set_xticks([0, 25, 50, 75, 100], ["0", "25%", "50%", "75%", "100%"]); ax.grid(axis="y", visible=False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.COMPUTE, "Reading the prompt"), (C.MEMORY, "Writing the answer"))], loc="upper left", bbox_to_anchor=(.02, .85), ncols=2, fontsize=10)
    K.save(fig, "charts/pd-time-share.svg", "Source: typical (median) lengths from data/workloads.csv; speeds from InferenceX, 5 June 2026 (MiniMax-M2.5, four H200 chips, vLLM 0.22.0): a start of 0.08 seconds, 19 millionths for each prompt token, 7.6 thousandths for each output token. Reading is assumed to grow in a straight line.",
           "Share of time spent reading and writing by workload", "; ".join(out[::-1]))


def ablation():
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 3.9)); fig.subplots_adjust(top=.68, bottom=.2, left=.23, right=.96, wspace=.14)
    fig.text(.03, 1 - .32 / 3.9, "Chunking cut the worst stalls to a fifth, at the price of a later first word", fontsize=14.5, fontweight="bold", va="center")
    fig.text(.03, 1 - .62 / 3.9, "Yi 34B on two A100 chips, research version of Sarathi-Serve, seconds", fontsize=10.5, color=C.INK2, va="center")
    rows = ["Mix reading and writing,\nno chunks", "Chunks only", "Both"]
    for ax, t, v, c in [(axs[0], "Slowest 1% of gaps between words", [K.bench(f"sar-abl-{i}") for i in (1, 2, 3)], C.WAIT), (axs[1], "Typical wait for the first word", [.53, 1.04, .76], C.COMPUTE)]:
        for i, x in enumerate(v[::-1]):
            ax.barh(i, x, height=.52, color=c); ax.text(x + max(v) * .02, i, f"{x:.2f}", va="center", fontweight="bold")
        ax.set_title(t, loc="left", fontsize=11, fontweight="bold"); ax.set_xticks([]); ax.grid(False); ax.set_xlim(0, max(v) * 1.18); ax.set_yticks(range(3), rows[::-1] if ax is axs[0] else [""] * 3); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/pd-chunking.svg", "Source: Agrawal et al., Sarathi-Serve (arXiv 2403.02310, 2024), table 4: chat prompts, 128 requests, 1,024-token budget.", "Effect of chunked prefill on stalls and on the first word",
           "Slowest gaps: 0.68 seconds without chunks, 0.17 with chunks only, 0.14 with both. Typical first word: 0.53, 1.04 and 0.76 seconds.")


if __name__ == "__main__":
    two_jobs(); work_per_byte(); interference(); time_share(); ablation()
