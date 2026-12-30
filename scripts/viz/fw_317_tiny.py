"""Pictures for page 3.17, the tiny engine. Data: labs/tiny-engine/results.json, written by labs/tiny-engine/measure.py."""
import json
import re
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "calc"), str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
from svgkit import SVG

LAB = Path(__file__).resolve().parents[2] / "labs" / "tiny-engine"
R = json.loads((LAB / "results.json").read_text())
SRC = "Source: labs/tiny-engine/measure.py, SmolLM2 with 135 million weights, one processor core, December 2026."


def parts():
    code = (LAB / "tiny_engine.py").read_text().split("\n"); marks = [(i, l) for i, l in enumerate(code) if re.match(r"# (\d\. |TEXT IN)", l)] + [(len(code), "")]
    size = {l[2:].split(". ")[-1]: marks[k + 1][0] - i for k, (i, l) in enumerate(marks[:-1])}; tot = len(code) - 1
    s = SVG(960, 366, "The five parts of the tiny engine", "The engine plans each step and uses four parts: the model, the memory, the guessers and the template. Each box names the number of lines and the matching part in vLLM.")
    s.heading(f"Five parts, {tot} lines", "Each part has a counterpart in a real engine. Lines include the comments")
    s.box(28, 150, 250, 118, "THE ENGINE", f"{size['THE ENGINE']} lines. Who runs in this step, and how many tokens each may have", C.INK, size=15, body_size=12.5); s.text(153, 288, "in vLLM: the scheduler", 12.5, C.INK2, anchor="middle")
    for i, (n, b, v, c) in enumerate((("THE MODEL", "layers, attention, scores", "model runner and kernels", C.COMPUTE), ("THE MEMORY", "pages of 16 tokens, names, forgetting", "KV cache manager", C.MEMORY), ("THE GUESSERS", "copy, or ask a small model", "speculative decoding", C.DRAFT), ("THE TEMPLATE", "which tokens fit the form", "structured output", C.INK))):
        y = 82 + i * 62; s.box(410, y, 300, 52, n, f"{size[n]} lines: {b}", c, size=13.5, body_size=12); s.path(f"M280,209 C340,209 350,{y + 26} 406,{y + 26}", C.INK2, 1.8, arrow=True); s.text(726, y + 31, "in vLLM: " + v, 12.5, C.INK2)
    s.source("Source: labs/tiny-engine/tiny_engine.py, December 2026. The rest is start, dictionary and command line."); s.save("svg/tiny-parts.svg")


def notes():
    q = R["remember"]; a, b = q["read everything again"], q["keep notes"]; fig, ax = K.figure(f"With notes, {round(a['tokens_run'] / b['tokens_run'])} times fewer tokens go through the model", "Tokens that went through the model to write 48 tokens, and the time it took", h=3, left=.24, bottom=.17, right=.95, top=.74)
    for i, (n, v, c) in enumerate((("With notes (KV cache)", b, C.GOOD), ("Everything read again", a, C.WAIT))):
        ax.barh(i, v["tokens_run"], color=c, height=.58); ax.text(v["tokens_run"] + 40, i, f"{v['tokens_run']:,} tokens, {v['seconds']:.1f} s", va="center", fontweight="bold")
    ax.set_yticks([0, 1], ["With notes (KV cache)", "Everything read again"]); ax.set_xticks([]); ax.grid(False); ax.set_xlim(0, 3700); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/tiny-notes.svg", SRC, "Work with and without notes", f"{a['tokens_run']} against {b['tokens_run']} tokens")


def seats():
    q = R["batching"]; s = SVG(960, 336, "Four seats under two rules", "Each column is a step, each row a seat. In groups, seats stand empty until the longest answer is done. With refilling, the same work takes fewer steps.")
    s.heading("Refill the seat at once, and the same twelve answers need 41% fewer steps" if round(100 * (1 - q["continuous"]["steps"] / q["group"]["steps"])) == 41 else "Refill the seat at once, and the same answers need fewer steps", "Each column is one step of the engine, each row one of four seats. Gray: empty")
    w = 9.6
    for y, n, k in ((96, "Groups", "group"), (196, "Refilled at once", "continuous")):
        t = q[k]["taken"]; s.text(28, y + 30, n, 14, bold=True); s.text(28, y + 49, f"{len(t)} steps, {q[k]['seconds']:.1f} s", 12.5, C.INK2); s.text(28, y + 67, f"{100 * q[k]['seats_empty']:.0f}% empty", 12.5, C.INK2)
        for i, m in enumerate(t):
            for j in range(4):
                s.rect(172 + i * w, y + 6 + j * 17, w - 1.6, 14, C.GOOD if j < m else C.TINT[C.WAIT], C.WAIT if j >= m else "none", .6, 2)
    s.legend([(C.GOOD, "seat writes or reads"), (C.WAIT, "seat is empty")], 172, 292); s.source(SRC); s.save("svg/tiny-seats.svg")


def pages():
    q = R["pages"]; a, b = q["one stretch each"], q["pages"]; fig, ax = K.figure(f"Pages let {b['most_at_once']} requests in where generous stretches allow {a['most_at_once']}", "Requests with a seat, step by step. Memory for 512 tokens, twelve questions", h=3.9, left=.07, bottom=.2, right=.96, top=.79)
    for v, c, n in ((a, C.WAIT, "one stretch each"), (b, C.GOOD, "pages")):
        ax.step(range(len(v["seats"]) + 1), [*v["seats"], 0], where="post", color=c, lw=2.6); i = len(v["seats"]); ax.text(i - .5, 1.6 if n == "pages" else 3.5, f"{n}: {i} steps, {v['seconds']:.1f} s", fontweight="bold", ha="right" if n != "pages" else "left", color=C.INK) if n != "pages" else ax.text(8, b["most_at_once"] + .35, f"{n}: {i} steps, {v['seconds']:.1f} s", fontweight="bold")
    ax.set_ylim(0, 10); ax.set_xlim(0, len(a["seats"]) + 2); ax.set_xlabel("Step"); ax.set_yticks([0, 3, 6, 9])
    K.save(fig, "charts/tiny-pages.svg", SRC + " Stretches keep room for 96 tokens of answer; the longest answer has 36.", "Requests at once with stretches and pages", f"stretches: at most {a['most_at_once']} at once, {a['steps']} steps; pages: {b['most_at_once']}, {b['steps']} steps, {b['evicted']} sent away and brought back")


def budget():
    q = R["chunks"]; r = R["reuse"]; fig, ax = K.figure("The smaller the pieces, the shorter the pause for everyone else", f"A prompt of {q['64']['prompt']} tokens arrives while somebody else is writing. Seconds", h=3.9, left=.07, bottom=.2, right=.96, top=.74)
    for i, b in enumerate(("2048", "256", "64")):
        for d, k, c in ((-.2, "seconds_longest_pause", C.BAD), (.2, "seconds_first_word_of_the_long_one", C.COMPUTE)):
            v = q[b][k]; ax.bar(i + d, v, width=.36, color=c); ax.text(i + d, v + .04, f"{v:.2f}", ha="center", fontweight="bold")
    ax.set_xticks(range(3), ["whole prompt in one step", "at most 256 tokens a step", "at most 64 tokens a step"]); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.set_ylim(0, max(q[b][k] for b in q for k in q[b] if k.startswith("seconds")) * 1.18)
    ax.legend([__import__("matplotlib.patches", fromlist=["P"]).Patch(color=c) for c in (C.BAD, C.COMPUTE)], ["longest pause of the writer", "wait of the newcomer for the first word"], loc="upper center", bbox_to_anchor=(.42, 1.16), ncols=2, frameon=False, fontsize=10)
    K.save(fig, "charts/tiny-budget.svg", SRC, "Pause and first word by step size", "; ".join(f"{b}: pause {q[b]['seconds_longest_pause']:.2f} s, first word {q[b]['seconds_first_word_of_the_long_one']:.2f} s" for b in q))


def guessing():
    g, h = R["guess"], R["helper"]; rows = [("Copying from a text", g["copy a text"]["plain"], g["copy a text"]["guess"]), ("Copying, but the answer is new", g["free answer"]["plain"], g["free answer"]["guess"]), ("A small model helps a larger", h["plain"], h["guess"])]
    fig, ax = K.figure("Fewer steps are not always less time", "Left: steps. Right: seconds. Gray: plain writing. Green: better with guessing. Red: worse", h=3.8, left=.3, bottom=.15, right=.95, top=.76); ax.set_xticks([]); ax.set_yticks([]); ax.axis("off")
    for x, k, unit in ((.3, "steps", ""), (.65, "seconds", " s")):
        a = fig.add_axes((x, .15, .3, .6)); m = max(max(p[k], q[k]) for _, p, q in rows)
        for i, (n, p, q) in enumerate(rows[::-1]):
            a.barh(i + .19, p[k], height=.34, color=C.WAIT); a.barh(i - .19, q[k], height=.34, color=C.GOOD if q[k] < p[k] * .97 else C.BAD if q[k] > p[k] * 1.03 else C.INK3)
            for d, v in ((.19, p[k]), (-.19, q[k])):
                a.text(v + m * .03, i + d, f"{v:.1f}{unit}" if unit else str(v), va="center", fontsize=10, fontweight="bold")
        a.set_xlim(0, m * 1.25); a.set_xticks([]); a.grid(False); a.spines["bottom"].set_visible(False); a.set_yticks(range(3), [r[0] for r in rows[::-1]] if unit == "" else [""] * 3)
    K.save(fig, "charts/tiny-guessing.svg", SRC + " Last row: the 135M model guesses for the 360M model.", "Steps and seconds with guessing", "; ".join(f"{n}: {p['steps']} to {q['steps']} steps, {p['seconds']:.1f} to {q['seconds']:.1f} s" for n, p, q in rows))


if __name__ == "__main__":
    parts(); notes(); seats(); pages(); budget(); guessing()
