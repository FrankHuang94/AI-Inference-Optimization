"""Pictures for case 2.19.10, one open model at many sellers. Numbers come from data/seller_quality.csv and scripts/calc/same_model.py."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "calc"), str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import card_charts as CC
import same_model as M
from story_kit import steps
from svgkit import SVG

EP = "Source: Epoch AI's raw logs, December 2025, grade B; counted by this repo in data/seller_quality.csv."


def layers():
    s = SVG(960, 356, "What sits between the same weights and the answer", "Six layers: number format, template, settings, limits, reader of tool calls, and the engine with its batch. Beside each, a real case in which that layer changed the result.")
    s.heading("The file is the same. Six other things are not", "What a seller adds between a model's weights and your answer, with a case for each")
    it = [("Number format", "Released in 8 bits, served in 4", "Five of six 4-bit sellers of GLM-5.3 matched the reference", C.GOOD), ("Template", "Turns a chat into the form the model expects", "Two sellers looked like 4-bit copies. It was an old template", C.BAD), ("Settings", "How much to think, how freely to choose", "Azure ignored the effort setting: 80% instead of 93%", C.BAD),
          ("Limits", "Longest answer, longest wait", "321 of 323 missing answers stopped at exactly 8,000 tokens", C.BAD), ("Reader of tool calls", "Turns text into a call to a program", "Kimi K2: 72% valid at some sellers, 100% at others", C.BAD), ("Engine and batch", "Other users share the step", "The same question 1,000 times: 80 different answers", C.DRAFT)]
    for i, (a, b, c, k) in enumerate(it):
        x, y = 28 + (i % 3) * 306, 84 + (i // 3) * 122
        s.rect(x, y, 292, 110, C.PANEL, C.GRID, 1.4); s.text(x + 14, y + 24, a, 14, bold=True); s.text(x + 14, y + 43, b, 12, C.INK2, maxw=268); s.line(x + 14, y + 56, x + 278, y + 56, C.GRID, 1.2)
        s.rect(x + 14, y + 68, 5, 32, k, r=2); s.text(x + 28, y + 80, c, 12.5, maxw=252)
    s.source("Source: Artificial Analysis (November 2026), DiFR (November 2025), Epoch AI (December 2025), Moonshot (November 2025), Thinking Machines (September 2025).")
    s.save("svg/seller-layers.svg")


def spread():
    r = sorted(M.group("gpt-oss-120b medium"), key=lambda q: float(q["score"])); v = [float(q["score"]) for q in r]; m = sum(v) / len(v); e = 1.96 * .99
    fig, ax = K.figure("Eighteen endpoints, and no difference that this test can see", "gpt-oss-120b at medium effort: percent right on 198 hard science questions, each asked four times", h=6.2, left=.24, bottom=.1, right=.96, top=.84)
    ax.axvspan(m - e, m + e, color=C.TINT[C.WAIT]); ax.axvline(m, color=C.INK2, lw=1.2, ls=(0, (5, 4)))
    for i, x in enumerate(v):
        ax.scatter(x, i, s=80, color=C.COMPUTE, zorder=3)
    ax.set_yticks(range(len(r)), [q["seller"] + (", own service" if q["route"] == "own service" else "") for q in r], fontsize=9.5); ax.set_xlim(65, 75); ax.set_xticks((66, 68, 70, 72, 74), [f"{t}%" for t in (66, 68, 70, 72, 74)]); ax.set_ylim(-.7, 17.7); ax.grid(axis="y", visible=False)
    ax.text(m + e + .15, .2, "gray band: where chance\nalone would put 95 of\n100 equal sellers", fontsize=10, color=C.INK2)
    K.save(fig, "charts/seller-spread.svg", EP, "Scores of 18 sellers", f"from {v[0]} to {v[-1]} percent, standard deviation 0.94 points; chance alone gives 0.99")


def missing():
    r = sorted(M.group("GLM-4.6"), key=lambda q: -float(q["score"])); fig, ax = K.figure("With a model that thinks for long, the missing answers decide", "GLM-4.6 at 15 endpoints, percent of 792 answers", h=6.0, left=.27, bottom=.07, right=.96, top=.82)
    for i, q in enumerate(r[::-1]):
        a, m = float(q["score"]), float(q["missing_pct"]); ax.barh(i, a, height=.62, color=C.GOOD); ax.barh(i, 100 - a - m, left=a, height=.62, color=C.TINT[C.BAD]); ax.barh(i, m, left=100 - m, height=.62, color=C.WAIT)
        ax.text(1.5 if a > 12 else a + 1.5, i, f"{a:.0f}", va="center", color="white" if a > 12 else C.INK, fontweight="bold", fontsize=10)
        if m >= 6:
            ax.text(100 - m / 2, i, f"{m:.0f}", va="center", ha="center", fontweight="bold", fontsize=10)
    lab = [q["seller"] + (", own service" if q["route"] == "own service" else "") + (f", {q['declared_format']}" if q["declared_format"] != "not stated" else "") for q in r[::-1]]
    ax.set_yticks(range(len(r)), lab, fontsize=9.5); ax.set_xticks([]); ax.grid(False); ax.set_xlim(0, 100); ax.spines["bottom"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.GOOD, "right"), (C.TINT[C.BAD], "wrong"), (C.WAIT, "missing: refused, empty or cut off"))], loc="upper left", bbox_to_anchor=(.02, .888), ncols=3, fontsize=10)
    K.save(fig, "charts/seller-missing.svg", EP + " The format is what the seller declares.", "Right, wrong and missing answers for each endpoint", "; ".join(f"{q['seller']}: {q['score']}% right, {q['missing_pct']}% missing" for q in r))


def causes():
    assert sum(v for _, v in M.CAUSES) == int(CC.bench("e10-bm-aa-count-dec")["throughput"].split()[0])
    CC.hbars("charts/seller-causes.svg", "When a seller falls behind, it is rarely the number format", "First cause named for the 24 of 151 endpoints that scored below the reference", [(a, v, C.BAD if v > 2 else C.WAIT) for a, v in M.CAUSES] + [("Number format", 0, C.WAIT)], "Source: notes on Artificial Analysis's pages, 30 December 2026, grade B; sorted by this repo. An outside tester cannot see the format directly.", left=.36)


def need():
    it = [(f"{n} point{'s' if n > 1 else ''}", M.same_questions(n / 100)) for n in (1, 2, 5)]
    CC.hbars("charts/seller-need.svg", "A small loss needs a very large test", "Answers needed from each seller to notice a loss of this size. Both get the same questions", [(a, v, C.COMPUTE) for a, v in it], "Source: scripts/calc/same_model.py, December 2026. 95% confidence, 80% power. Noise measured in Epoch AI's logs: one model disagrees with itself on 15% of questions.", fmt="{:,.0f}", left=.14, h=2.9)


def recipe():
    steps("svg/seller-recipe.svg", "A fair test of a seller, in five steps", "Cheap checks first. Most faults in this case would have shown in step 1",
          "Five steps: settings, reference, same questions, four numbers, repeat.",
          [("1. Settings", "Low and high effort must differ. Find where a long answer stops. Send 20 tool calls", C.COMPUTE), ("2. Reference", "The maker's own service, or a server set up by the maker's recipe, on the same day", C.COMPUTE), ("3. Same questions", "500 answers show a loss of 5 points, 3,000 one of 2", C.COMPUTE), ("4. Four numbers", "Refused, cut off, words written, right", C.COMPUTE), ("5. Repeat", "50 to 80 questions a day. Alarm after several bad days", C.GOOD)],
          "Source: this repo's summary of methods by Epoch AI, Artificial Analysis, Moonshot, MarginLab and LiveNerf, 2025 and 2026.", h=286)


if __name__ == "__main__":
    layers(); spread(); missing(); causes(); need(); recipe()
