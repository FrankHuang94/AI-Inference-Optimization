"""Pictures for story 2.18.8, splitting prefill from decode. Points of the DistServe curves were read from the vector figure 8a of the paper."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
from story_kit import near_misses, steps, two_panels
from timeline import column_timeline

RATE = (.25, .5, 1, 1.5, 2, 2.25, 2.5, 3)
ON_TIME = {"DistServe": (100, 100, 100, 100, 94, 91, 85, 75), "One server, chunked reading": (91, 87, 87, 82, 73, 71, 66, 60)}


def reach(name, goal):
    """Highest request rate at which the curve still meets the goal, by straight lines between points."""
    v = ON_TIME[name]
    for (a, x), (b, y) in zip(list(zip(RATE, v))[::-1][1:], list(zip(RATE, v))[::-1][:-1]):
        if x >= goal > y:
            return a + (b - a) * (x - goal) / (x - y)


def before_after():
    def left(s, x, y):
        s.rect(x, y + 10, 432, 108, C.PANEL, C.INK3, 1.3); s.text(x + 14, y + 32, "one machine", 13, bold=True)
        for i, (w, c, t) in enumerate(((44, C.MEMORY, "write"), (44, C.MEMORY, "write"), (168, C.COMPUTE, "read a long prompt"), (44, C.MEMORY, "write"), (44, C.MEMORY, "write"))):
            u = x + 14 + sum((44, 44, 168, 44, 44)[:i]) + i * 12; s.rect(u, y + 50, w, 44, C.TINT[c], c, 1.3, 5); s.text(u + w / 2, y + 76, t, 12, anchor="middle")
        s.text(x, y + 146, "While it reads one prompt, everyone else's answer stands still.", 12.5, C.INK2)

    def right(s, x, y):
        s.rect(x, y + 10, 170, 108, C.TINT[C.COMPUTE], C.COMPUTE, 1.4); s.text(x + 85, y + 48, "machines that read", 13, bold=True, anchor="middle"); s.text(x + 85, y + 68, "need arithmetic", 12.5, C.INK2, anchor="middle")
        s.rect(x + 262, y + 10, 170, 108, C.TINT[C.MEMORY], C.MEMORY, 1.4); s.text(x + 347, y + 48, "machines that write", 13, bold=True, anchor="middle"); s.text(x + 347, y + 68, "need fast memory", 12.5, C.INK2, anchor="middle")
        s.line(x + 173, y + 64, x + 259, y + 64, C.NETWORK, 2.6, arrow=True); s.text(x + 216, y + 54, "notes", 12.5, C.INK2, anchor="middle"); s.text(x, y + 146, "The notes travel once. Nobody waits for a stranger's prompt.", 12.5, C.INK2)
    two_panels("svg/split-before-after.svg", "Two jobs that need different things get different machines", "Reading a prompt and writing an answer", "Before: one machine reads and writes in turn, so a long prompt stops all answers. After: some machines only read and others only write, and the notes travel between them.",
               ("Before: in turn on one machine", left, "Each job disturbs the other", C.BAD), ("After: apart", right, "Each machine can be chosen for its job", C.GOOD), "Source: schematic, this repo, after Splitwise, November 2023, and DistServe, January 2024.", h=364)


def goals():
    fig, ax = K.figure("7.4 times at a goal of 90%, and 2.1 times at 85%", "Share of requests on time, by load. A chat test with a 13-billion model", h=4.6, left=.09, bottom=.17, right=.95, top=.80)
    for (n, v), c, p in zip(ON_TIME.items(), (C.GOOD, C.WAIT), ((1.62, 101), (.35, 75))):
        ax.plot(RATE, v, "-o", color=c, lw=2.4, ms=6); ax.text(*p, n, fontsize=11, color=C.INK2)
    for g, y in ((90, 90), (85, 85)):
        a, b = reach("One server, chunked reading", g), reach("DistServe", g); ax.plot([a, b], [y, y], color=C.INK, lw=1.4, ls=(0, (4, 3))); ax.text(b + .05, y - .4, f"{g}%: {b:.1f} against {a:.1f}", va="center", fontsize=10.3, fontweight="bold")
    ax.set_xlabel("requests a second for each chip"); ax.set_xlim(0, 3.4); ax.set_ylim(55, 106); ax.set_yticks((60, 70, 80, 90, 100), [f"{t}%" for t in (60, 70, 80, 90, 100)])
    K.save(fig, "charts/split-goals.svg", "Source: DistServe, OSDI 2024, figure 8a, read from the figure, grade C; the goal of 85% is our reading. OPT-13B on A100, limits 0.25 s and 0.1 s.", "Share of requests on time", "; ".join(f"{n}: " + ", ".join(f"{a}% at {r}" for a, r in zip(v, RATE)) for n, v in ON_TIME.items()))


def refused():
    near_misses("svg/split-refused.svg", "The rival was simpler, and it came first", "Why open engines waited", "Table: chunked reading 2023, Splitwise February 2024, vLLM July 2024 and January 2025, DeepSeek March 2025.",
                [("Aug 2023", "Sarathi: cut the prompt into slices", "Answers go on between two slices", "Needs no second machine. In one engine after two months, in vLLM after eight"), ("Feb 2024", "Splitwise authors offer code to vLLM", "A working split", "Never merged. The offer lay open for ten months"), ("July 2024", "vLLM's plan for the year", "Lists the split as an open proposal", "Behind faster kernels and scheduling"), ("March 2025", "DeepSeek shows its service", "Separate groups of machines, with numbers for a full day", "Proof at a scale that nobody could ignore")],
                "Source: code history, project posts and papers, rows b08 and c28 in data/milestones.csv. The last column is our reading.")


def spread():
    P, E, X, M = C.COMPUTE, C.GOOD, C.BAD, C.MONEY
    ids = {r["milestone_id"] for r in K.rows("milestones.csv")}
    it = [("b08-ms-polca23", "A study of electricity", P), ("h-splitwise23", "Splitwise", P), ("h-distserve24", "DistServe", P), ("b08-ms-swpr24", "Code offered to vLLM, never merged", X), ("h-mooncake24", "Kimi runs on it", P), ("c28-ms-vllm-pd24", "vLLM ships its own version", E), ("h-dsinfra25", "DeepSeek shows its numbers", P), ("h-dynamo25", "NVIDIA Dynamo", E), ("b08-ms-spad25", "Design for two kinds of chip", P), ("b08-ms-cpxback26", "Report: NVIDIA's reading chip is back", M)]
    column_timeline("svg/split-timeline.svg", "From a study of electricity to a new kind of chip in three years", "Blue: paper. Green: software. Orange: chips and money. Red: turned down.", "Timeline from August 2023 to August 2026.", [q for q in it if q[0] in ids], "Source: data/milestones.csv: papers, code history and press, 2023 to 2026. The last entry is an analyst's report, grade E.")


def money():
    steps("svg/split-money.svg", "The chip sellers earned, and the inventors did not", "Who gained from two kinds of machine", "Three boxes: NVIDIA, Cerebras, the authors.",
          [("NVIDIA", "agreed to pay $17 billion for Groq's license and people, and sells its chip as the writing half", C.MONEY), ("Cerebras", "sells its chips as the writing half beside other makers' chips", C.MONEY), ("The authors", "no company and no license found; DistServe's first author now signs DeepSeek's papers", C.GOOD)],
          "Source: filings and company posts, 2025 and 2026, in data/deals.csv; author lists on arXiv.", h=236, arrows=False)


if __name__ == "__main__":
    print("goal 90%:", round(reach("DistServe", 90) / reach("One server, chunked reading", 90), 1), "goal 85%:", round(reach("DistServe", 85) / reach("One server, chunked reading", 85), 1))
    before_after(); goals(); refused(); spread(); money()
