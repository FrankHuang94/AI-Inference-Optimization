"""Pictures for page 1.4. Seats and utilization come from labs/batching; the real curves from data/curves.csv (InferenceX)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "labs/batching"))
import palette as C
from svgkit import SVG
import chartkit as K
import lab

LEN = [4, 9, 2, 6, 3, 5, 7, 2]                     # answer lengths of requests A to H in the animation


def seats_run(policy, seats=4):
    """Who sits where at every step. Same rules as labs/batching/lab.py, plus the seat number."""
    nxt, run, out = 0, {}, []
    while nxt < len(LEN) or run:
        if policy == "continuous" or not run:
            for q in range(seats):
                if q not in run and nxt < len(LEN):
                    run[q] = [nxt, LEN[nxt]]; nxt += 1
        out.append({q: (r, left > 0) for q, (r, left) in run.items()})
        for v in run.values():
            v[1] = max(0, v[1] - 1)
        if policy == "continuous":
            run = {q: v for q, v in run.items() if v[1]}
        elif all(v[1] == 0 for v in run.values()):
            run = {}
    return out


def animation():
    st, co = seats_run("static"), seats_run("continuous")
    n = lab.simulate("static", 4, LEN, [0.] * 8, 1, 0), lab.simulate("continuous", 4, LEN, [0.] * 8, 1, 0)
    assert (len(st), len(co)) == (n[0]["steps"], n[1]["steps"]), (len(st), len(co), n)
    N = len(st)
    s = SVG(960, 400, "Static against continuous batching with the same eight requests", f"Four seats. Static batching finishes eight answers in {len(st)} steps, continuous batching in {len(co)}, because it refills a seat as soon as an answer ends.")
    s.heading(f"Same chip, same eight answers: {len(st)} steps or {len(co)}", "Four seats. Each column is one step, and each colored cell is one token written.")
    cw = 45
    def draw(i):
        done_s = i >= len(st) - 1; done_c = i >= len(co) - 1
        for y0, name, run, fin in [(96, "Static: wait for the longest answer", st, done_s), (244, "Continuous: refill a free seat at once", co, done_c)]:
            s.text(28, y0, name, 14.5, bold=True)
            for q in range(4):
                s.text(28, y0 + 26 + q * 25, f"seat {q + 1}", 12, C.INK2)
                for t in range(len(st)):
                    x, y = 86 + t * cw, y0 + 12 + q * 25
                    if t <= i and t < len(run) and q in run[t]:
                        r, live = run[t][q]
                        s.rect(x, y, cw - 4, 21, C.MEMORY if live else C.WAIT, r=4); s.text(x + (cw - 4) / 2, y + 15, "ABCDEFGH"[r] if live else "idle", 12, "#ffffff", True, "middle")
                    else:
                        s.rect(x, y, cw - 4, 21, "#ffffff", C.GRID, 1, 4, "3 3")
            if fin:
                s.rect(86 + 16 * cw + 12, y0 + 12, 120, 46, C.TINT[C.GOOD], C.GOOD); s.text(86 + 16 * cw + 72, y0 + 32, "all 8 done", 13, bold=True, anchor="middle"); s.text(86 + 16 * cw + 72, y0 + 49, f"step {len(run)}", 12.5, C.INK2, anchor="middle")
    s.frames(draw, N, .7)
    s.legend([(C.MEMORY, "writing a token"), (C.WAIT, "finished, but the seat is held")], 86, 368)
    s.source("Simulation, December 2026, in scripts/viz/batching.py with the rules of labs/batching/lab.py. Answer lengths 4, 9, 2, 6, 3, 5, 7 and 2 tokens.")
    s.save("anim/batching-seats.svg")


def useful():
    d = lab.main.__globals__["json"].loads((Path(lab.__file__).parent / "results.json").read_text())
    f = d["formula"]; xs = list(range(1, 65))
    fig, ax = K.figure("Under static batching, a bigger batch wastes more of the chip", "Share of seats doing useful work. Answers average 100 tokens and vary at random.", h=4.6, bottom=.19, right=.82)
    ax.plot(xs, [100 * lab.useful_static(100, b) for b in xs], color=C.INK2, ls=(0, (6, 4))); ax.plot([q["batch"] for q in f], [100 * q["simulated"] for q in f], "o", ms=9, color=C.BAD, mec="white", mew=1.5)
    g = d["gain"]; ax.plot([1] + [q["batch"] for q in g], [100] + [100 * q["continuous_useful"] for q in g], color=C.GOOD, marker="o", ms=8, mec="white", mew=1.4)
    ax.text(65.5, 99, "Continuous", va="center", fontsize=11); ax.text(65.5, 21, "Static:\ndots simulated,\nline from formula", va="center", fontsize=10.5)
    for q in f:
        if q["batch"] in (8, 32):
            ax.text(q["batch"] + 1.2, 100 * q["simulated"] + 5, f"{100 * q['simulated']:.0f}%", fontweight="bold")
    ax.set_xlim(0, 65); ax.set_ylim(0, 108); ax.set_yticks(range(0, 101, 25), [f"{v}%" for v in range(0, 101, 25)]); ax.set_xticks([1, 8, 16, 32, 64]); ax.set_xlabel("Requests in the batch")
    K.save(fig, "charts/batching-useful.svg", "Source: labs/batching/lab.py, 6,400 simulated requests, December 2026. The formula is the average length divided by the average of the longest in each batch.",
           "Useful work under static and continuous batching", "Static batching: 66% useful at 2 requests, 36% at 8, 24% at 32 and 21% at 64. Continuous batching stays near 98 to 100%.")


def curve(cid, gpus):
    r = [q for q in K.rows("curves.csv") if q["curve_id"] == cid and float(q["gpus"]) == gpus]
    return sorted(((int(q["concurrency"]), float(q["speed_per_user_tps"]), float(q["total_tps_per_gpu"]), float(q["cost_usd_per_mtok_total"]), float(q["ttft_median_s"])) for q in r))


def tradeoff():
    d = curve("f-cv-m25-h200", 4)
    fig, ax = K.figure(f"{d[-1][2] / d[0][2]:.0f} times the output, at a twelfth of the speed for each user", "Four H200 chips running MiniMax-M2.5. Only the number of requests served at once changes.", h=5.2, bottom=.21, right=.95)
    ax.plot([q[1] for q in d], [q[2] for q in d], color=C.COMPUTE, marker="o", ms=9, mec="white", mew=1.5)
    for n, u, t, *_ in d:
        ax.text(u + 2.5, t + 130, f"{n}" if n > 1 else "1 request", fontsize=10.5, fontweight="bold")
    ax.text(47, 5200, "more requests at once", fontsize=10.5, color=C.INK2); ax.annotate("", xy=(24, 5950), xytext=(46, 5330), arrowprops=dict(arrowstyle="->", color=C.INK3, lw=1.4))
    ax.text(6, 6560, "the cheap end", fontsize=11.5, fontweight="bold", color=C.INK2); ax.text(141, 1000, "the fast end", fontsize=11.5, fontweight="bold", color=C.INK2, ha="right")
    ax.set_xlim(0, 142); ax.set_ylim(0, 6900); ax.set_xlabel("Tokens a second for each user (right is faster service)"); ax.set_ylabel("Tokens a second for each chip"); ax.yaxis.set_major_formatter(lambda v, _: f"{v / 1000:.0f}K" if v else "0")
    K.save(fig, "charts/batching-tradeoff.svg", "Source: InferenceX, 5 June 2026: vLLM 0.22.0, 8-bit, about 8,000 tokens in and 1,000 out, no reuse and no guessing ahead. Tokens a second for each chip, input included. Data in data/curves.csv.",
           "Throughput against speed per user as concurrency rises", "; ".join(f"{n} at once: {u:.0f} tokens per second each, {t:,.0f} per chip" for n, u, t, *_ in d))


def cost():
    fig, ax = K.figure("Fast service costs more on every chip, and newer chips move the whole curve", "US dollars for a million tokens, input included, at each speed for the user", h=5.3, bottom=.22, right=.95)
    out = []
    for cid, g, n, c, ls, mk, at in [("f-cv-m25-h100", 8, "H100", C.INK3, "-", "s", (74, .39)), ("f-cv-m25-h200", 4, "H200", C.INK2, "-", "^", (122, .60)), ("f-cv-m25-b200", 2, "B200", C.MONEY, "-", "o", (103, .12))]:
        d = [q for q in curve(cid, g) if q[4] < 2]
        ax.plot([q[1] for q in d], [q[3] for q in d], color=c, ls=ls, marker=mk, ms=8, mec="white", mew=1.3); ax.text(*at, n, fontsize=12, fontweight="bold")
        out.append(f"{n}: " + ", ".join(f"${q[3]:.2f} at {q[1]:.0f}" for q in d))
    ax.set_xlim(0, 140); ax.set_ylim(0, 1.3); ax.set_yticks([0, .25, .5, .75, 1, 1.25], ["0"] + [f"\\${v:.2f}" for v in (.25, .5, .75, 1, 1.25)]); ax.set_xlabel("Tokens a second for each user")
    K.save(fig, "charts/batching-cost.svg", "Source: InferenceX, 31 May to 5 June 2026, MiniMax-M2.5, vLLM 0.22.0, 8-bit, 8,000 in and 1,000 out. Cost uses the site's estimate of owning a chip for an hour: H100 $1.17, H200 $1.22, B200 $1.73. Points with waits over two seconds are left out.".replace("$", "\\$"),
           "Cost per million tokens against speed per user on three chips", "; ".join(out))


def ladder():
    r = [q for q in K.rows("curves.csv") if q["experiment"].startswith("Anyscale") or q["curve_id"].startswith("f-cv-anyscale")]
    def v(eng, cap):
        z = [float(q["output_tps_per_gpu"] or q["total_tps_per_gpu"]) for q in r if q["engine"].startswith(eng) and q["output_tokens"].endswith(f"cap {cap}") and q["curve_id"].count("latency") == 0]
        assert len(z) == 1, (eng, cap, z); return z[0]
    names = [("HF Pipelines", "Simple static batches"), ("FasterTransformer", "Tuned static batches"), ("Ray", "Continuous batching"), ("vLLM", "Continuous, plus paged cache")]
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.3)); fig.subplots_adjust(top=.7, bottom=.17, left=.26, right=.95, wspace=.14)
    fig.text(.03, 1 - .32 / 4.3, "The famous 23 times needs a weak baseline and very uneven answers", fontsize=14.5, fontweight="bold", va="center")
    fig.text(.03, 1 - .62 / 4.3, "Tokens a second on one A100 chip, OPT 13B, 1,000 requests sent at once", fontsize=10.5, color=C.INK2, va="center")
    out = []
    for ax, cap, t in [(axs[0], 1536, "Uneven answers, up to 1,536 tokens"), (axs[1], 32, "Even answers, at most 32 tokens")]:
        base = v("HF Pipelines", cap); vals = [v(e, cap) for e, _ in names]
        for i, x in enumerate(vals[::-1]):
            ax.barh(i, x, height=.56, color=C.COMPUTE if i < 2 else C.INK3); ax.text(x + max(vals) * .02, i, f"{x:,.0f}  ({x / base:.1f}×)", va="center", fontweight="bold", fontsize=10.5)
        ax.set_title(t, loc="left", fontsize=11, fontweight="bold"); ax.set_xticks([]); ax.grid(False); ax.set_xlim(0, max(vals) * 1.42); ax.set_yticks(range(4), [n for _, n in names[::-1]] if ax is axs[0] else [""] * 4); ax.spines["bottom"].set_visible(False)
        out.append(t + ": " + ", ".join(f"{n} {x:,.0f}" for (_, n), x in zip(names, vals)))
    K.save(fig, "charts/batching-ladder.svg", "Source: Anyscale, 22 June 2023; values read from the tables on the page. Continuous batching here is Ray Serve; vLLM adds paged memory. 512-token prompts.", "Throughput of four batching methods with uneven and even answers", ". ".join(out))


if __name__ == "__main__":
    animation(); useful(); tradeoff(); cost(); ladder()
