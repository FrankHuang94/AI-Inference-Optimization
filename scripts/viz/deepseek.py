"""Pictures for the DeepSeek inference-system case study. Numbers come from scripts/calc/deepseek_day.py and data/benchmarks.csv."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).parent), str(Path(__file__).parents[1] / "calc")]
import palette as C
from svgkit import SVG
import chartkit as K
import deepseek_day as D

d = D.run()
SRC = "Source: DeepSeek, open-infra-index, Day 6 (1 March 2025)"


def architecture():
    s = SVG(960, 560, "DeepSeek inference system, February 2025",
            "Requests pass through a prefill load balancer to groups of 4 machines that read the prompt, then through a decode load balancer "
            "to groups of 18 machines that write the answer. Both share a disk-based cache of earlier prompts.")
    s.heading("One group of machines reads, a larger group writes, and a disk remembers",
              "DeepSeek-V3/R1 online service, 27 to 28 February 2025. Average machine counts are this repo's calculation.")
    s.box(28, 88, 150, 64, "API server", "web, app and API", C.INK)
    s.box(28, 222, 150, 74, "Prefill balancer", "evens out prompt tokens per GPU", C.INK, body_size=12)
    s.box(478, 222, 150, 74, "Decode balancer", "evens out cache use per GPU", C.INK, body_size=12)
    s.line(103, 152, 103, 220, arrow=True)
    for i in (2, 1, 0):
        s.rect(214 + i * 7, 176 - i * 7, 226, 178, C.TINT[C.COMPUTE], C.COMPUTE)
    s.text(327, 200, "Prefill unit", 16, bold=True, anchor="middle")
    s.text(327, 221, "4 machines, 32 GPUs", 13, C.INK2, anchor="middle")
    for r in range(4):
        for c in range(8):
            s.rect(238 + c * 22.5, 236 + r * 16, 19, 12, C.COMPUTE, r=2)
    s.text(327, 322, "each GPU holds 9 routed experts", 12.5, C.INK2, anchor="middle")
    s.text(327, 340, "and 1 shared expert, per layer", 12.5, C.INK2, anchor="middle")
    for i in (2, 1, 0):
        s.rect(664 + i * 7, 122 - i * 7, 254, 286, C.TINT[C.MEMORY], C.MEMORY)
    s.text(791, 147, "Decode unit", 16, bold=True, anchor="middle")
    s.text(791, 168, "18 machines, 144 GPUs", 13, C.INK2, anchor="middle")
    for r in range(18):
        for c in range(8):
            s.rect(702 + c * 22.5, 181 + r * 10, 19, 7, C.MEMORY, r=2)
    s.text(791, 380, "each GPU holds 2 routed experts", 12.5, C.INK2, anchor="middle")
    s.text(791, 397, "and 1 shared expert, per layer", 12.5, C.INK2, anchor="middle")
    s.line(178, 259, 212, 259, arrow=True)
    s.line(454, 259, 476, 259, C.NETWORK, 2.2, arrow=True)
    s.line(628, 259, 662, 259, C.NETWORK, 2.2, arrow=True)
    s.path("M791,106 L791,96 L182,96", C.GOOD, 2, arrow=True)
    s.text(480, 90, "answer, word by word", 12.5, C.INK2, anchor="middle")
    s.text(327, 377, f"about {d['prefill_nodes']:.0f} machines on average", 13, bold=True, anchor="middle")
    s.text(664, 431, f"about {d['decode_nodes']:.0f} machines on average", 13, bold=True)
    s.rect(28, 452, 890, 66, C.TINT[C.NETWORK], C.NETWORK, dash="6 4")
    s.text(473, 480, "Disk cache of earlier prompts (key-value cache)", 15, bold=True, anchor="middle")
    s.text(473, 501, "342 billion of 608 billion input tokens were read from here instead of being computed again", 13, C.INK2, anchor="middle")
    s.line(300, 450, 300, 388, C.NETWORK, 2.2, arrow=True)
    s.line(354, 388, 354, 450, C.NETWORK, 2.2, arrow=True)
    s.line(880, 412, 880, 450, C.NETWORK, 2.2, arrow=True)
    s.source(SRC + "; redrawn. Averages: scripts/calc/deepseek_day.py.")
    s.save("svg/deepseek-architecture.svg")


def overlap():
    s = SVG(960, 350, "Hiding network time behind computation",
            "Top: one batch alternates compute and network, leaving the chip idle. Bottom: two half batches take turns, so one computes while the other communicates.")
    s.heading("Two half-batches take turns, so the chip works while the network talks",
              "Simplified. DeepSeek splits decode into five stages because its real stages have unequal lengths.")
    x0, u = 150, 74

    def lane(y, label, seq, start=0):
        s.text(x0 - 12, y + 21, label, 13, C.INK2, anchor="end")
        x = x0 + start * u
        for kind, n in seq:
            col = {"c": C.COMPUTE, "n": C.NETWORK, "w": C.WAIT}[kind]
            if kind == "w":
                s.rect(x + 1, y, n * u - 2, 32, C.TINT[C.WAIT], C.WAIT, 1, 5, "4 3")
            else:
                s.rect(x + 1, y, n * u - 2, 32, col, r=5)
            t = {"c": "compute", "n": "network", "w": "idle"}[kind]
            s.text(x + n * u / 2, y + 21, t, 12.5, C.INK2 if kind == "w" else "#ffffff", anchor="middle", bold=kind != "w")
            x += n * u
    s.text(28, 92, "One batch", 14.5, bold=True)
    lane(104, "network", [("n", 1)], 1); lane(104, "", [("n", 1)], 3); lane(104, "", [("n", 1)], 5); lane(104, "", [("n", 1)], 7)
    lane(140, "chip", [("c", 1), ("w", 1)] * 4)
    s.text(28, 208, "Two half-batches, A and B", 14.5, bold=True)
    for i in range(8):
        lab = "AB"[i % 2]
        x = x0 + i * u
        s.rect(x + 1, 256, u - 2, 32, C.COMPUTE, r=5); s.text(x + u / 2, 277, f"compute {lab}", 12, "#ffffff", True, "middle")
        if i < 7:
            s.rect(x + u + 1, 220, u - 2, 32, C.NETWORK, r=5); s.text(x + 1.5 * u, 241, f"send {lab}", 12, "#ffffff", True, "middle")
    s.text(x0 - 12, 241, "network", 13, C.INK2, anchor="end"); s.text(x0 - 12, 277, "chip", 13, C.INK2, anchor="end")
    s.text(778, 160, "chip idle half the time", 13, C.INK2); s.text(778, 277, "chip stays busy", 13, C.INK2)
    s.source(SRC + ". Independent measurement of the same idea: LMSYS (May 2025) found 27% to 35% more throughput in prefill tests.")
    s.save("svg/deepseek-overlap.svg")


def memory():
    exp_layer = 3 * D.H * D.MOE_FF / 1e9 * (D.LAYERS - D.DENSE)
    other = d["weights_gb_per_decode_gpu"]["attention"] + d["weights_gb_per_decode_gpu"]["other"]
    setups = [("16 GPUs\n(2 machines)", 19), ("32 GPUs\n(prefill unit)", 10), ("144 GPUs\n(decode unit)", 3)]
    fig, ax = K.figure("Spreading experts thinly frees memory for requests",
                       "Memory per 80 GB H800 GPU, by how many GPUs share one set of experts. Calculated from published model dimensions.", h=4.6, left=.15, bottom=.2, right=.97)
    for i, (n, e) in enumerate(setups[::-1]):
        a = e * exp_layer
        rest = 80 - a - other
        for x, w, c, t in [(0, a, C.INK2, f"experts {a:.0f}"), (a, other, C.INK3, f"other {other:.0f}"), (a + other, rest, C.MEMORY, f"left for requests {rest:.0f}" if rest > 20 else f"left {rest:.0f}")]:
            ax.barh(i, w - .35, left=x, height=.46, color=c)
            if w > 11:
                ax.text(x + w / 2, i, t, ha="center", va="center", color="white", fontsize=10.5, fontweight="bold")
            else:
                ax.text(x + .2, i + .33, t, ha="left", va="center", color=C.INK2, fontsize=10)
    ax.set_yticks(range(3), [q[0] for q in setups[::-1]]); ax.grid(axis="y", visible=False); ax.set_xlim(0, 80); ax.set_xlabel("GB per GPU"); ax.set_ylim(-.5, 2.6)
    K.save(fig, "charts/deepseek-memory.svg", "Source: this repo's calculation from DeepSeek-V3 config.json and the Day 6 post. One byte per weight. All three cases include DeepSeek's 32 spare expert copies per layer.",
           "GPU memory left for requests at three sharing widths",
           "Experts take 49 GB per GPU when 16 GPUs share them, 26 GB at 32 GPUs and 8 GB at 144 GPUs, leaving 17, 40 and 58 GB for requests.")


def tokens_money():
    p = d["revenue_parts"]
    tok = [D.HIT / 1e9, (D.IN - D.HIT) / 1e9, D.OUT / 1e9]
    usd = [p["hit"] / 1e3, p["miss"] / 1e3, p["out"] / 1e3]
    fig, ax = K.figure("Cached tokens were 44% of the traffic and 9% of the theoretical revenue",
                       "Share of one day's tokens (776 billion) and of revenue at DeepSeek-R1 list prices ($562,100)", h=4.0, left=.17, bottom=.17, top=.76)
    for y, vals, unit in [(1, tok, "{:.0f}B"), (0, usd, "${:.0f}k")]:
        x, tot = 0, sum(vals)
        for v, c in zip(vals, [C.NETWORK, C.COMPUTE, C.MEMORY]):
            w = v / tot * 100
            ax.barh(y, w - .3, left=x, height=.5, color=c)
            ax.text(x + w / 2, y, f"{w:.0f}%\n{unit.format(v)}", ha="center", va="center", color="white", fontsize=10.5, fontweight="bold")
            x += w
    ax.set_yticks([1, 0], ["Tokens", "Theoretical\nrevenue"]); ax.set_xlim(0, 100); ax.set_xticks([]); ax.grid(False); ax.spines[:].set_visible(False)
    for x, t, c in [(0, "Input read from cache", C.NETWORK), (32, "Input computed", C.COMPUTE), (57, "Output written", C.MEMORY)]:
        ax.scatter([x + 1], [1.52], s=70, marker="s", color=c, clip_on=False); ax.text(x + 3, 1.52, t, va="center", fontsize=10.5, color=C.INK2)
    ax.set_ylim(-.35, 1.6)
    K.save(fig, "charts/deepseek-tokens-money.svg", SRC + "; prices from DeepSeek's R1 launch note (20 January 2025). Shares: scripts/calc/deepseek_day.py.",
           "Token share and theoretical revenue share by token type", "Cache hits are 44 percent of tokens and 9 percent of revenue; computed input 34 and 26 percent; output 22 and 65 percent.")


def nodes():
    fig, ax = K.figure("At night DeepSeek handed three quarters of the machines back to research",
                       "Eight-GPU H800 machines serving V3 and R1, Beijing time, 27 to 28 February 2025", h=4.4, bottom=.18)
    xs, ys = [], []
    for i, (t, n) in enumerate(D.STEPS[:-1]):
        xs += [t, D.STEPS[i + 1][0]]; ys += [n, n]
    ax.fill_between(xs, ys, color=C.COMPUTE, alpha=.1, lw=0); ax.plot(xs, ys, color=C.COMPUTE)
    ax.axhline(d["chart_average_nodes"], color=C.INK2, lw=1.5, ls=(0, (6, 4)))
    ax.text(12.3, 206, "average 226.75, the count behind the $87,072 cost", fontsize=10.5, color=C.INK2)
    ax.text(18, 288, "peak 278", fontsize=11, fontweight="bold", ha="center"); ax.text(29, 44, "low about 68", fontsize=11, fontweight="bold", ha="center")
    ax.set_xlim(12, 36); ax.set_ylim(0, 320); ax.set_xticks(range(12, 37, 4), ["12:00", "16:00", "20:00", "00:00", "04:00", "08:00", "12:00"]); ax.set_ylabel("machines")
    K.save(fig, "charts/deepseek-nodes.svg", SRC + ". Steps read by eye from DeepSeek's chart; their time-weighted average is 226.75, matching the published figure.",
           "Machines in use through the day", "Machines hold at 278 from noon to midnight, step down to about 68 between 3:30 and 6:30, and return to 278 by 8:30.")


def reconcile():
    fig, ax = K.figure("The published speeds, tokens and machine count fit together",
                       "Average machines: tokens divided by stated speed, against the stated count", h=3.4, left=.26, bottom=.24, top=.73, right=.9)
    ax.barh(1, d["prefill_nodes"] - .6, height=.5, color=C.COMPUTE); ax.barh(1, d["decode_nodes"], left=d["prefill_nodes"], height=.5, color=C.MEMORY)
    ax.text(d["prefill_nodes"] / 2, 1, f"prefill {d['prefill_nodes']:.1f}", color="white", ha="center", va="center", fontweight="bold")
    ax.text(d["prefill_nodes"] + d["decode_nodes"] / 2, 1, f"decode {d['decode_nodes']:.1f}", color="white", ha="center", va="center", fontweight="bold")
    ax.barh(0, D.AVG_NODES, height=.5, color=C.INK2)
    ax.text(d["implied_nodes"] + 3, 1, f"{d['implied_nodes']:.1f}", va="center", fontweight="bold"); ax.text(D.AVG_NODES + 3, 0, "226.75", va="center", fontweight="bold")
    ax.set_yticks([1, 0], ["Tokens ÷ stated speed\nper machine", "Stated average\nmachine count"]); ax.grid(axis="y", visible=False); ax.set_xlim(0, 250); ax.set_ylim(-.45, 1.45)
    K.save(fig, "charts/deepseek-reconcile.svg", SRC + ". Calculation: scripts/calc/deepseek_day.py.", "Consistency check on the average machine count",
           "Dividing daily tokens by stated speed gives 95.5 prefill plus 131.4 decode machines, 226.9 in total, against a stated average of 226.75.")


def margin():
    import numpy as np
    g = np.linspace(.5, 14, 100)
    fig, ax = K.figure("The famous margin depends on two assumptions: GPU rent and who pays",
                       "Gross margin on GPU rent alone, if every token of the day had been billed", h=4.8, bottom=.21, right=.8)
    for rev, lab, ls in [(d["revenue_r1"], "all at R1 prices", "-"), (d["revenue_v3"], "all at V3 prices", (0, (5, 2)))]:
        y = 100 * (1 - d["gpu_hours"] * g / rev)
        ax.plot(g, y, color=C.MONEY, ls=ls); ax.text(*((14.2, y[-1]) if ls == "-" else (8.7, -27)), lab, va="center", fontsize=10.5, color=C.INK)
        be = rev / d["gpu_hours"]; ax.plot([be], [0], "s", ms=6, color=C.INK, zorder=4); ax.text(be + .15, 5, f"\\${be:.2f}", fontsize=10.5, fontweight="bold")
        v = 100 * (1 - d["gpu_hours"] * 2 / rev)
        ax.plot([2], [v], "o", ms=8, color=C.MONEY, mec="white", mew=1.6, clip_on=False); ax.text(2.12, v + 4, f"{v:.0f}%", fontweight="bold")
    ax.axhline(0, color=C.INK2, lw=1); ax.axvline(2, color=C.INK2, lw=1.5, ls=(0, (6, 4)), ymax=.93); ax.text(2.15, -27, "DeepSeek's $2 assumption", fontsize=10, color=C.INK2)
    ax.set_xlim(.5, 14); ax.set_xticks(range(2, 15, 2), [f"\\${v}" for v in range(2, 15, 2)]); ax.set_ylim(-32, 104); ax.set_yticks(range(-20, 101, 20), [f"{v}%" for v in range(-20, 101, 20)]); ax.set_xlabel("Cost of one H800 for one hour (US dollars)")
    K.save(fig, "charts/deepseek-margin.svg", SRC + " and price notes of 26 December 2024 and 20 January 2025. This is a model, not DeepSeek's accounts.",
           "Margin against GPU cost at two price lists", "At 2 dollars per GPU hour margin is 85 percent at R1 prices and 69 percent at V3 prices. It falls to zero at 12.91 and 6.44 dollars.")


def replication():
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.6)); fig.subplots_adjust(top=.72, bottom=.17, left=.2, right=.95, wspace=.75)
    fig.text(.03, 1 - .32 / 4.6, "Outsiders came close with open-source code and half the decode machines", fontsize=14.5, fontweight="bold", va="center")
    fig.text(.03, 1 - .62 / 4.6, "Tokens per second for one eight-GPU machine. Settings differ, so compare the general level only.", fontsize=10.5, color=C.INK2, va="center")
    data = {"Prefill, uncached input": (C.COMPUTE, [("DeepSeek live average", 32206), ("DeepSeek lab profile", 62713), ("SGLang, 4K prompts", 50302)]),
            "Decode, output": (C.MEMORY, [("DeepSeek live average", 14800), ("DeepSeek lab profile", 18598), ("SGLang, 4K, imitated\nmulti-token prediction", 17373)])}
    for ax, (t, (c, rows)) in zip(axs, data.items()):
        for i, (n, v) in enumerate(rows[::-1]):
            ax.barh(i, v, height=.5, color=c); ax.text(v * 1.02, i, f"{v:,}", va="center", fontweight="bold", fontsize=10.5)
        ax.set_yticks(range(3), [q[0] for q in rows[::-1]], fontsize=10); ax.set_title(t, loc="left", fontsize=11.5, fontweight="bold"); ax.grid(axis="y", visible=False)
        ax.set_xlim(0, max(v for _, v in rows) * 1.25); ax.xaxis.set_major_formatter(lambda v, _: f"{v / 1000:.0f}K" if v else "0"); ax.xaxis.set_major_locator(K.matplotlib.ticker.MaxNLocator(3))
    K.save(fig, "charts/deepseek-replication.svg", "Source: LMSYS Org, 5 May 2025: 12 machines with 8 H100 each, DeepSeek-V3, SGLang; it takes the live and profile figures from DeepSeek.",
           "SGLang replication against DeepSeek's live and lab figures", "Prefill: live 32,206, lab 62,713, SGLang 50,302. Decode: live 14,800, lab 18,598, SGLang with imitated multi-token prediction 17,373.")


if __name__ == "__main__":
    import matplotlib.ticker  # noqa: F401
    architecture(); overlap(); memory(); tokens_money(); nodes(); reconcile(); margin(); replication()
