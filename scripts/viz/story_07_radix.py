"""Pictures for story 2.18.7, RadixAttention and the price of a cached token. Numbers come from data/."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import card_charts as CC
from story_kit import near_misses, steps, two_panels
from timeline import column_timeline
from svgkit import SVG


def before_after():
    def left(s, x, y):
        for i, n in enumerate(("question 1", "question 2", "question 3")):
            yy = y + 8 + i * 46; s.rect(x, yy, 300, 36, C.TINT[C.COMPUTE], C.COMPUTE, 1.3, 5); s.text(x + 150, yy + 23, "same instructions", 12.5, anchor="middle"); s.rect(x + 306, yy, 126, 36, C.PANEL, C.INK3, 1.2, 5); s.text(x + 369, yy + 23, n, 12.5, anchor="middle")
        s.text(x, y + 160, "The notes are thrown away after each answer.", 12.5, C.INK2)

    def right(s, x, y):
        s.rect(x, y + 54, 210, 36, C.TINT[C.MEMORY], C.MEMORY, 1.6, 5); s.text(x + 105, y + 77, "same instructions", 12.5, bold=True, anchor="middle")
        for i, n in enumerate(("question 1", "question 2", "question 3")):
            yy = y + 8 + i * 46; s.rect(x + 290, yy, 142, 36, C.PANEL, C.INK3, 1.2, 5); s.text(x + 361, yy + 23, n, 12.5, anchor="middle"); s.line(x + 212, y + 72, x + 287, yy + 18, C.MEMORY, 1.8, arrow=True)
        s.text(x, y + 160, "The notes stay in a tree until the room is needed.", 12.5, C.INK2)
    two_panels("svg/radix-before-after.svg", "Do not throw the notes away. Someone will ask the same thing again", "Three requests that start with the same instructions", "Before: the shared instructions are read three times. After: they are read once, kept in a tree, and three questions branch off.",
               ("Before: every request starts from zero", left, "Read three times, paid three times", C.BAD), ("After: a tree of notes", right, "Read once, found by itself", C.GOOD), "Source: schematic, this repo, after SGLang, December 2023.", h=372)


def misses():
    near_misses("svg/radix-near-misses.svg", "Five systems in seven months, and the last found every match by itself", "Reuse of notes between requests, before and with SGLang", "Table: llama.cpp June 2023, vLLM September 2023, Prompt Cache November 2023, Pensieve December 2023, SGLang December 2023.",
                [("June 2023", "llama.cpp", "Skips the part that equals the last prompt", "One user at a time"), ("Sept 2023", "PagedAttention paper", "Shares an opening that the operator declares", "Drops the notes between turns of a chat, to save room"), ("Nov 2023", "Prompt Cache, Yale", "Reuses marked pieces anywhere in a prompt", "The caller marks them, and answers can change"), ("9 Dec 2023", "Pensieve, New York", "Keeps a conversation in chip and ordinary memory", "One conversation at a time"), ("12 Dec 2023", "SGLang, Stanford and Berkeley", "A tree of everything read so far", "Finds the match by itself and drops the oldest when room is short")],
                "Source: first versions and code history, rows c23-ms in data/milestones.csv. The last column is our reading.")


def result():
    fig, ax = K.figure("\"Up to 6.4 times\" is the good end of eleven tests", "Gain in throughput over vLLM, on a scale that multiplies", h=3.0, left=.05, bottom=.3, right=.96, top=.68)
    ax.set_xscale("log"); ax.plot([1.01, 30], [0, 0], color=C.TINT[C.COMPUTE], lw=14, solid_capstyle="butt")
    for v, n, up, c in ((1.01, "1.01\nlong answers", 1, C.BAD), (2.8, "2.8\nthe middle", 1, C.GOOD), (6.4, "6.4\nthe headline", 1, C.COMPUTE), (30, "30\none outlier", 1, C.WAIT)):
        ax.scatter([v], [0], s=170, color=c, zorder=3, edgecolors="white", linewidths=1.5); ax.text(v, .35, n, ha="center" if 1.1 < v < 20 else "left" if v < 2 else "right", va="bottom", fontweight="bold" if v == 2.8 else "normal", fontsize=11)
    ax.set_xlim(.95, 33); ax.set_ylim(-.6, 1.6); ax.set_xticks((1, 2, 5, 10, 20), ("1×", "2×", "5×", "10×", "20×")); ax.minorticks_off(); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/radix-result.svg", "Source: SGLang paper, version of June 2024, read from the figure, grade C: against vLLM 0.2.5. Not all of the gain is reuse.", "Gains on eleven tasks", "lowest 1.01, middle 2.8, headline 6.4, one outlier at 30")


def prices():
    P = [("Google, May", 1.75 / 3.5), ("Moonshot, July", None), ("DeepSeek, August", .014 / .14), ("Anthropic, August", .3 / 3), ("OpenAI, October", 1.25 / 2.5)]; q = {r["price_id"]: r for r in K.rows("prices.csv")}
    assert abs(float(q["b07-pr-google24"]["cached_input_usd_per_mtok"]) / float(q["b07-pr-google24"]["input_usd_per_mtok"]) - .5) < 1e-9
    fig, ax = K.figure("Five sellers in twenty weeks, with five different ideas of a price", "Price of a token that was seen before, as a share of the normal price. Launch prices of 2024", h=3.9, left=.17, bottom=.12, right=.96, top=.80); say = []
    note = ("plus rent for storage by the hour; the caller sets it up", "sold by time and by call, no share", "automatic, no fee for storage", "writing costs 1.25 times; the caller marks the text", "automatic, no fee")
    for i, ((n, v), t) in enumerate(list(zip(P, note))[::-1]):
        if v:
            ax.barh(i, 100 * v, height=.52, color=C.MONEY)
        ax.text((100 * v if v else 0) + 1.2, i, (f"{100 * v:.0f}%   " if v else "") + t, va="center", fontsize=10.3); say.append(f"{n}: {100 * v:.0f}% {t}" if v else f"{n}: {t}")
    ax.set_yticks(range(5), [p[0] for p in P[::-1]]); ax.set_xlim(0, 135); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/radix-prices.svg", "Source: price notes of the five sellers, 2024, in data/prices.csv. Google's as announced in May, from a developer's same-day post, grade E.", "Launch prices for cached input", "; ".join(say[::-1]))


def spread():
    P, E, M = C.COMPUTE, C.GOOD, C.MONEY
    column_timeline("svg/radix-timeline.svg", "The engines and the price lists moved side by side", "Blue: paper. Green: engine. Orange: price or company.", "Timeline from December 2023 to November 2026.",
                    [("h-radixattention23", "Paper", P), ("b07-ms-blog24", "SGLang in public", E), ("vllm-m09", "vLLM, as an option", E), ("h-gcache24", "Google names a price", M), ("h-dscache24", "DeepSeek: automatic", M), ("h-ancache24", "Anthropic", M),
                     ("h-oacache24", "OpenAI", M), ("b07-ms-gimplicit25", "Google: automatic", M), ("b07-ms-groq25", "Groq", M), ("b07-ms-fireworks25", "Fireworks", M), ("h-radixark26", "RadixArk raises $100 million", M), ("b07-ms-consortium26", "SGLang gets a consortium", E)],
                    "Source: data/milestones.csv: papers, tagged code and price pages, 2023 to 2026.")


if __name__ == "__main__":
    before_after(); misses(); result(); prices(); spread()
