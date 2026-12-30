"""Pictures for story 2.18.5, speculative decoding. Numbers come from data/."""
import sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import palette as C
import chartkit as K
import card_charts as CC
from story_kit import near_misses, steps, two_panels
from timeline import column_timeline


def before_after():
    W = ("The", "cat", "sat", "on", "the", "mat")

    def left(s, x, y):
        for i, w in enumerate(W):
            s.rect(x + i * 72, y + 14, 64, 40, C.TINT[C.COMPUTE], C.COMPUTE, 1.3, 5); s.text(x + 32 + i * 72, y + 39, w, 13, bold=True, anchor="middle"); s.text(x + 32 + i * 72, y + 72, f"run {i + 1}", 12, C.INK2, anchor="middle")
        s.text(x, y + 104, "Each word needs a full run of the large model.", 12.5, C.INK2)

    def right(s, x, y):
        for i, w in enumerate(W):
            ok = i != 4; c = C.DRAFT if ok else C.BAD; s.rect(x + i * 72, y + 14, 64, 40, C.TINT[C.GOOD if ok else C.BAD] if i < 5 else C.PANEL, C.GOOD if ok and i < 5 else C.BAD if i == 4 else C.INK3, 1.3, 5, "" if i < 4 else "4 3"); s.text(x + 32 + i * 72, y + 39, w if i != 4 else "his", 13, bold=True, anchor="middle")
        s.text(x + 144, y + 74, "four guesses kept in one run", 12, C.INK2, anchor="middle"); s.text(x + 320, y + 74, "wrong", 12, C.INK2, anchor="middle"); s.text(x, y + 104, "A small model guesses ahead. The large one checks all at once.", 12.5, C.INK2)
    two_panels("svg/guess-before-after.svg", "Checking several words costs about as much as writing one", "Writing six words with a large model", "Before: six words need six runs. After: a small model guesses, and the large model checks all guesses in one run, keeps four and corrects the fifth.",
               ("Before: one word for each run", left, "Six runs for six words", C.BAD), ("After: guess, then check", right, "Two or three runs, and the same text", C.GOOD), "Source: schematic, this repo, after Leviathan and others, November 2022.", h=320)


def citations():
    r = K.rows("citations.csv"); x = [int(q["year"]) for q in r]; a = [int(q["semantic_scholar"]) for q in r]; b = [int(q["openalex"]) for q in r]
    fig, ax = K.figure("Five years early: how often the paper of 2018 was cited", "Citations in each year, in two databases", h=4.3, left=.07, bottom=.14, right=.96, top=.80)
    for i, (y, u, v) in enumerate(zip(x, a, b)):
        ax.bar(i - .19, u, width=.35, color=C.COMPUTE); ax.bar(i + .19, v, width=.35, color=C.WAIT); ax.text(i, max(u, v) + 5, f"{u} / {v}", ha="center", fontsize=10, fontweight="bold")
    ax.annotate("Google and DeepMind\npublish the exact rule", (3.4, 30), (2.0, 120), arrowprops=dict(arrowstyle="->", color=C.INK2), fontsize=10.3, color=C.INK2)
    ax.set_xticks(range(len(x)), x); ax.set_ylim(0, 290); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.COMPUTE, "Semantic Scholar"), (C.WAIT, "OpenAlex"))], loc="upper left", bbox_to_anchor=(.02, .85), ncols=2, fontsize=10)
    K.save(fig, "charts/guess-citations.svg", "Source: data/citations.csv, read on 30 December 2026: Stern, Shazeer and Uszkoreit, arXiv 1811.03115.", "Citations by year", "; ".join(f"{y}: {u} and {v}" for y, u, v in zip(x, a, b)))


def ideas():
    near_misses("svg/guess-three.svg", "One idea, found in three pieces by three groups", "Who added what", "Table: 2018 Google Brain; 2021 and 2022 Peking University and Microsoft; November 2022 Google; February 2023 DeepMind; 2024 Meta and DeepSeek.",
                [("Nov 2018", "Google Brain and Berkeley", "Several words can be checked in one run", "Needed a retrained model, and lost some quality"), ("2021, 2022", "Peking University and Microsoft", "The guess may come from anywhere: the input, or another model", "Exact only when the model always takes its top word"), ("Nov 2022", "Google Research", "A rule with odds keeps the output unchanged, for any guesser", "No training, no change of the answer"), ],
                "Source: arXiv first versions, 2018 to 2022; rows ms-sd in data/milestones.csv. DeepMind published the same rule in February 2023.")


def spread():
    P, E, M, X = C.COMPUTE, C.GOOD, C.MONEY, C.BAD
    column_timeline("svg/guess-timeline.svg", "Four quiet years, then most engines within about two years", "Blue: paper. Green: software or product. Orange: money.", "Timeline from November 2018 to December 2026.",
                    [("ms-sd-stern18", "Check several words at once", P), ("ms-sd-sad21", "Copy the input as the guess", P), ("ms-sd-gad22", "A separate small guesser", P), ("ms-sd-lev22", "Google: the exact rule", P), ("ms-sd-chen23", "DeepMind: the same rule", P), ("ms-sd-hf23", "Hugging Face", E),
                     ("b05-ms-together23", "Together AI sells it", M), ("ms-sd-vllm24", "vLLM", E), ("ms-sd-google24", "Google: in AI Overviews", E), ("ms-sd-dsv3-24", "DeepSeek V3 ships with a guesser", E), ("b05-ms-inco26", "Inco AI raises $45 million", M)],
                    "Source: data/milestones.csv: papers, tagged code and company posts, 2018 to 2026.")


def money():
    steps("svg/guess-money.svg", "The authors of the idea are not the ones who earned from it", "Who gained from guessing ahead", "Four boxes: Google saved machines; Together AI cut its price; Inco AI raised 45 million dollars; sellers charge more for fast tiers.",
          [("Google", "saves machines in Search; the amount is not public", C.GOOD), ("Together AI", "co-authors of Medusa; cut large models to $0.90 in November 2023", C.MONEY), ("Inco AI", "founded by the DFlash team; $45 million seed in December 2026", C.MONEY), ("Fast tiers", "Xiaomi asks ten times its normal price, others two to four", C.MONEY)],
          "Source: company posts, 2023 to 2026, grade D; card 2.7 for the price of fast tiers.", h=236, arrows=False)


if __name__ == "__main__":
    before_after(); citations(); ideas(); spread(); money()
