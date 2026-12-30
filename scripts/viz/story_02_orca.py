"""Pictures for story 2.18.2, continuous batching. Numbers come from data/benchmarks.csv; curves of the paper were read from its figure."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import card_charts as CC
from story_kit import near_misses, steps, two_panels
from timeline import column_timeline


def before_after():
    N = {"A": 3, "B": 10, "C": 5, "D": 4, "E": 6}

    def grid(s, x, y, rows, wait):
        for i, row in enumerate(rows):
            yy = y + 6 + i * 44; s.text(x, yy + 22, f"seat {i + 1}", 12.5, C.INK2); u = x + 52
            for n, w, c in row:
                s.rect(u, yy, w * 34 - 3, 34, C.TINT[c] if c != C.WAIT else "#f0f0f0", c, 1.3, 5)
                s.text(u + (w * 34 - 3) / 2, yy + 22, n, 12.5, C.INK if c != C.WAIT else C.INK3, c != C.WAIT, "middle"); u += w * 34
        s.text(x, y + 158, wait, 12.5, C.INK2)
    G, W = C.GOOD, C.WAIT
    two_panels("svg/orca-before-after.svg", "Ask again after every word, not after every group", "Three seats in one machine. Each letter is a request; its width is the length of its answer", "Before: requests A, B and C start together, and D and E wait until B, the longest, is done. After: D takes A's seat at once and E takes C's.",
               ("Before: the group ends together", lambda s, x, y: grid(s, x, y, [[("A", N["A"], G), ("empty", 7, W)], [("B", N["B"], G)], [("C", N["C"], G), ("empty", 5, W)]], "D and E stand in line until B has finished."), "12 of 30 places stay empty", C.BAD),
               ("After: a new choice at every step", lambda s, x, y: grid(s, x, y, [[("A", N["A"], G), ("D", N["D"], G), ("", 3, W)], [("B", N["B"], G)], [("C", N["C"], G), ("E", 5, G)]], "D sits down when A leaves. E sits down when C leaves."), "3 of 30 places are empty, and nobody waits for B", C.GOOD), "Source: schematic, this repo, after Orca, July 2022.", h=372)


def misses():
    near_misses("svg/orca-near-misses.svg", "It had been done, for a kind of model that was dying", "Who let requests join a running group, and when", "Table: TensorFlow Serving and Triton, BatchMaker 2018, Orca July 2022, Hugging Face October 2022.",
                [("2016 on", "Google, NVIDIA: model servers", "Collect requests into a group and hand it over", "The engine gives nothing back until the whole group is done"), ("April 2018", "BatchMaker, Tsinghua and New York", "A new request joins the running group", "Built for recurrent networks, ten months after the Transformer paper"), ("July 2022", "Orca, Seoul National University and FriendliAI", "A new choice at every step, for Transformers", "Shares all of the step but attention, where requests differ")],
                "Source: papers; data/milestones.csv. The last column is our reading of Orca, section 7.")


def steps_inside():
    v = (.18, .52, 3.04, 4.91, 6.77); n = ("Old system,\nbest setting", "Orca, no\ngroups", "Groups\nof 8", "Groups\nof 16", "Groups\nof 32")
    fig, ax = K.figure("What is inside the famous 36.9 times", "Requests a second at the same delay for each word. Model of 175 billion weights on 16 chips", h=4.3, left=.05, bottom=.19, right=.97, top=.80)
    for i, x in enumerate(v):
        ax.bar(i, x, width=.6, color=C.WAIT if i == 0 else C.COMPUTE); ax.text(i, x + .14, f"{x:.1f}" if x > 1 else f"{x:.2f}", ha="center", fontweight="bold")
    ax.text(.5, 1.5, "2.9 times: both servers\nbusy, faster engine", ha="center", fontsize=10.3, color=C.INK2); ax.text(2.2, 6.1, "13 times: more requests\nshare each step", ha="center", fontsize=10.3, color=C.INK2)
    ax.set_xticks(range(5), n); ax.set_ylim(0, 7.8); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/orca-steps.svg", "Source: Orca, OSDI 2022, figure 10b, read from the figure, grade C; row b02-bm-orca-steps. The old system did best with one request at a time.", "Requests a second", "; ".join(f"{a.replace(chr(10), ' ')}: {b}" for a, b in zip(n, v)))


def sizes():
    it = [("341 billion weights, 32 chips", K.bench("b02-bm-orca-341b", "gain_x"), C.COMPUTE), ("175 billion, 16 chips: the famous one", 36.9, C.COMPUTE), ("101 billion, 8 chips", K.bench("b02-bm-orca-101b", "gain_x"), C.COMPUTE), ("175 billion, every answer the same length", K.bench("b02-bm-orca-even32", "gain_x"), C.COMPUTE), ("Another team's copy that knows each length", 8.3, C.GOOD), ("Its copy with room for the longest answer", 2.2, C.GOOD)]
    CC.hbars("charts/orca-sizes.svg", "From 42 times down to 2, by model, by load and by tester", "Gain in requests a second over NVIDIA's FasterTransformer", it, "Source: Orca, July 2022, figures 10 and 11; PagedAttention paper, September 2023, figure 12 (green, middle of six tests). All grade C.", fmt="{:.3g}×", left=.41)


def spread():
    P, E, X, M = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    column_timeline("svg/orca-timeline.svg", "Open engines had it before most people knew its name", "Blue: paper. Green: software. Orange: money. Red: legal dispute.", "Timeline of continuous batching from 2018 to 2025.",
                    [("h-batchmaker18", "BatchMaker", P), ("b02-ms-patent21", "FriendliAI files its patent", M), ("h-orca22", "Orca", P), ("h-tgi22", "Hugging Face does it in open code", E), ("b02-ms-name23", "The name \"continuous batching\"", E), ("vllm-m05", "vLLM", E),
                     ("b02-ms-anyscale23", "\"23x throughput\" goes round", E), ("b02-ms-ipr24", "Hugging Face attacks the patent", X), ("b02-ms-settle25", "The parties settle in secret", X)],
                    "Source: data/milestones.csv: papers, tagged code, court and patent records, 2018 to 2025.")


def money():
    steps("svg/orca-money.svg", "The inventors raised a tenth of what the open engines did", "Money raised by companies built on the method", "Three boxes: FriendliAI about 26 million dollars, RadixArk 100 million, Inferact 150 million.",
          [("FriendliAI", "the inventors: about $26 million since 2021", C.MONEY), ("RadixArk", "SGLang: $100 million, May 2026", C.MONEY), ("Inferact", "vLLM: $150 million, January 2026", C.MONEY)], "Source: company statements and press, 2021 to 2026, in data/funding.csv.", h=210, arrows=False)


if __name__ == "__main__":
    before_after(); misses(); steps_inside(); sizes(); spread(); money()
