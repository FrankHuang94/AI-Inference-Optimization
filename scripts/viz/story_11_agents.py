"""Pictures for story 2.18.11, reasoning models and agents. Numbers come from data/."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
from story_kit import near_misses, steps, two_panels
from timeline import column_timeline


def before_after():
    def left(s, x, y):
        s.box(x, y + 26, 120, 56, "Question", "", C.INK, size=13.5); s.box(x + 160, y + 26, 112, 56, "Model", "", C.COMPUTE, size=13.5); s.box(x + 312, y + 26, 120, 56, "Answer", "129 tokens", C.GOOD, size=13.5, body_size=12); s.line(x + 122, y + 54, x + 157, y + 54, arrow=True); s.line(x + 274, y + 54, x + 309, y + 54, arrow=True)
        s.text(x, y + 124, "Quality was fixed on the day the model was trained.", 12.5, C.INK2)

    def right(s, x, y):
        s.box(x, y + 26, 92, 56, "Task", "", C.INK, size=13.5); s.box(x + 126, y + 4, 120, 44, "Think", "", C.DRAFT, size=13.5); s.box(x + 126, y + 62, 120, 44, "Use a tool", "", C.NETWORK, size=13.5); s.box(x + 330, y + 26, 102, 56, "Answer", "", C.GOOD, size=13.5)
        s.line(x + 94, y + 54, x + 123, y + 54, arrow=True); s.path(f"M{x + 248},{y + 26} C{x + 292},{y + 26} {x + 292},{y + 84} {x + 250},{y + 84}", C.INK2, 1.8, arrow=True); s.line(x + 160, y + 61, x + 160, y + 50, C.INK2, 1.8, arrow=True); s.line(x + 290, y + 54, x + 327, y + 54, arrow=True)
        s.text(x, y + 124, "Hidden thoughts, many calls, and the history sent each time.", 12.5, C.INK2)
    two_panels("svg/think-before-after.svg", "From one reply to a loop", "What happens between a question and its answer", "Before: a question goes to the model once and a short answer returns. After: the model thinks, uses a tool, thinks again, many times, and then answers.",
               ("2023: ask once", left, "More quality needed a bigger model", C.BAD), ("2025: think, act, look, repeat", right, "More quality can be bought for each question", C.GOOD), "Source: schematic, this repo; 129 tokens is the middle reply in Microsoft's chat traffic of 2023.", h=344)


def tries():
    P = [("GPT-4o,\none try", 12, C.WAIT), ("o1,\none try", 74, C.COMPUTE), ("o1,\n64 tries", 83, C.COMPUTE), ("o1,\n1,000 tries", 93, C.DRAFT)]; fig, ax = K.figure("A great leap, and then a thousand times the work for the rest", "Share of problems solved in a school mathematics contest, AIME 2024", h=4.0, left=.05, bottom=.19, right=.97, top=.80)
    for i, (n, v, c) in enumerate(P):
        ax.bar(i, v, width=.58, color=c); ax.text(i, v + 2, f"{v}%", ha="center", fontweight="bold")
    ax.set_xticks(range(4), [q[0] for q in P]); ax.set_ylim(0, 108); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/think-tries.svg", "Source: OpenAI, 12 September 2024, grade D: the number of hidden tokens, the time and the cost are not stated.", "Problems solved", "; ".join(f"{n.replace(chr(10), ' ')}: {v}%" for n, v, _ in P))


def lengths():
    W = {r["workload_id"]: float(r["value"]) for r in K.rows("workloads.csv") if r["workload_id"] in ("wl-001", "wl-002", "wl-077", "wl-076", "wl-036", "wl-037")}; G = (("Chat, 2023", "wl-001", "wl-002"), ("Reasoning, 2025", "wl-077", "wl-076"), ("Agents, 2026", "wl-036", "wl-037"))
    fig, ax = K.plt.subplots(1, 2, figsize=(9.6, 3.9)); fig.subplots_adjust(left=.05, right=.97, top=.70, bottom=.15, wspace=.16)
    fig.text(.03, .955, "Reasoning made answers long. Agents made prompts long", fontsize=14.5, fontweight="bold", va="top"); fig.text(.03, .885, "Tokens for each call of the model, in three traffic studies", fontsize=10.5, color=C.INK2, va="top")
    for x, k, t, c in ((ax[0], 1, "Read for each call", C.COMPUTE), (ax[1], 2, "Written for each call", C.MEMORY)):
        v = [W[g[k]] for g in G]; x.set_title(t, loc="left", fontsize=11, fontweight="bold")
        for i, q in enumerate(v):
            x.bar(i, q, width=.56, color=c); x.text(i, q + max(v) * .03, f"{q:,.0f}", ha="center", fontweight="bold")
        x.set_xticks(range(3), [g[0] for g in G], fontsize=9.6); x.set_ylim(0, max(v) * 1.2); x.set_yticks([]); x.grid(False); x.spines["left"].set_visible(False)
    K.save(fig, "charts/think-lengths.svg", "Source: Microsoft Azure, November 2023; Alibaba Cloud, one reasoning cluster, 2025; AgentX, 393 Claude Code sessions, 2026. Middle values. Rows wl-001, 002, 036, 037, 076, 077 in data/workloads.csv.", "Tokens read and written for each call", "; ".join(f"{g[0]}: {W[g[1]]:,.0f} read, {W[g[2]]:,.0f} written" for g in G))


def spread():
    P, E, M, X = C.COMPUTE, C.GOOD, C.MONEY, C.BAD
    column_timeline("svg/think-timeline.svg", "Four years from a prompt trick to most of the tokens on one marketplace", "Blue: paper. Green: product or open model. Orange: money.", "Timeline from November 2021 to February 2026.",
                    [("b11-ms-scratchpad21", "Scratchpads", P), ("b11-ms-cot22", "Chain of thought", P), ("b11-ms-react22", "ReAct: think and act in turn", P), ("b11-ms-sweagent24", "SWE-agent repairs software", P), ("b11-ms-snell24", "When thinking beats size", P), ("h-o1-24", "OpenAI o1", E),
                     ("b11-ms-qwq24", "Alibaba QwQ, open weights", E), ("h-r1-25", "DeepSeek R1, open weights", E), ("b11-ms-crash25", "NVIDIA loses 17% in a day", M), ("h-claudecode25", "Claude Code", E), ("b11-ms-codexcli25", "OpenAI Codex CLI", E), ("h-agentcross26", "Agents pass people on OpenRouter", E)],
                    "Source: data/milestones.csv: papers, launches and market data, 2021 to 2026.")


def winners():
    near_misses("svg/think-winners.svg", "Some techniques became vital, and some lost their point", "What long thoughts and loops changed for the software that serves models", "Table: prefix caching gained most; speculation gained with long answers; routing by cache gained for agents and not for long answers; switching models in a session lost; fetching files in advance lost; tests with random text lost.",
                [("Gained most", "Prefix caching", "Each call repeats the whole history", "Agents' share from the cache: 55% to 91% in 2026"), ("Gained", "Guessing ahead", "Long answers are slow to write", "Built into DeepSeek V3 and most models since"), ("Depends", "Routing by cache", "Helps loops, not long answers", "In the middle 1.33 times for loops, 1.04 for long answers"), ("Lost", "Switching models in a session", "The new model has no notes", "8% found after a switch, against 55%"), ("Lost", "Fetching files in advance", "An agent looks for itself", "1.3% against 12.5% of real bugs solved, same model"), ("Lost", "Tests with random text", "They hide reuse", "InferenceX added recorded sessions in 2026")],
                "Source: cards 2.3, 2.7, 2.11 and 2.12; SWE-agent, May 2024; data/workloads.csv.", heads=("Verdict", "Technique", "Why", "One number"), cols=(108, 210, 262, 324), last=False)


def money():
    steps("svg/think-money.svg", "Thinking is sold by the token, and hidden thoughts are on the bill", "Who gained from reasoning and agents", "Four boxes: OpenAI, NVIDIA, Anthropic, Cursor.",
          [("OpenAI", "o1 at $60 for a million written tokens, hidden steps included", C.MONEY), ("NVIDIA", "sold the extra computing; \"easily 100 times more\", said its chief", C.MONEY), ("Anthropic", "Claude Code above $2.5 billion a year in run rate, February 2026", C.MONEY), ("Cursor", "above $1 billion a year in run rate, November 2025", C.MONEY)],
          "Source: price page and company statements, September 2024 to February 2026, grades C and D. A run rate is one month times twelve, not a year's revenue.", h=250, arrows=False)


if __name__ == "__main__":
    before_after(); tries(); lengths(); spread(); winners(); money()
