"""Pictures for the RadixArk deep dive. Data: milestones, funding; data/calc/maintainers_by_employer.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import company_kit as Q
from story_kit import near_misses
from svgkit import SVG
from timeline import column_timeline

ME = "radixark"
N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def timeline():
    column_timeline("svg/radixark-timeline.svg", "About two years of spare-time work, then a company", "Blue: software. Orange: money. Violet: partner or group. Green: adoption.",
                    "Timeline from October 2023, when the SGLang repository began, to December 2026.",
                    [("b07-ms-repo23", "Ying Sheng makes the first commit of SGLang", N), ("b07-ms-blog24", "SGLang is shown to the public", N), ("f32-ms-nonprofit24", "LMSYS, the group behind it, becomes a charity", X), ("f32-ms-spinout26", "Press: a company of its makers, worth $400M", M),
                     ("fund_radixark_2026-05-05_22", "RadixArk launches: $100M at $400M", M), ("en8-ms-tokenspeed26", "One day later a rival engine appears, TokenSpeed", N), ("en8-ms-sgltpu26", "SGLang on Google's TPU", X), ("en8-ms-scitix26", "The GPU cloud ScitiX names it as a customer", G),
                     ("en8-ms-miles26", "Miles 0.1, open software for training", N), ("b07-ms-consortium26", "Nine companies found the SGLang Consortium", X), ("en8-ms-daisyrose26", "First model of its own, trained on private software", N), ("en8-ms-nemotron26", "Joins NVIDIA's coalition for open models", X)],
                    "Source: data/milestones.csv and data/funding.csv; company and project posts, TechCrunch, 2023 to 2026.")


def doors():
    Q.doors("svg/radixark-doors.svg", "Three offers, and no public price for any of them", "As described on its home page and in its terms, 30 December 2026",
            [("Managed platform", "Serving and training models, on your own chips or on RadixArk's", "Price not published", "A free tier for non-commercial use; no promise on service"), ("Help for owners of chips", "Runs inference for data centers and brings work to idle chips", "Contract", "Price not published"),
             ("Training after release", "Tuning an open model on a customer's tasks", "Contract", "Price not published")],
            "Source: RadixArk home page, terms of 1 May 2026 and post of 18 November 2026.")


def stack():
    Q.stack("svg/radixark-stack.svg", "The serving engine is open. The training software is not", "Only parts that RadixArk has documented", "Users quoted by name: Cognition, Reflection AI, AWS Kiro, Modal",
            [("Private", "own code", C.COMPUTE, [("Training back end", "uses 37% of a chip's peak, by its own count"), ("Sandbox service", "built on an open project")]),
             ("Open source", "anyone can use it", C.INK2, [("SGLang", "belongs to the charity LMSYS"), ("Miles", "training; began as a copy of slime"), ("Guessers, 4-bit models", "37 files on Hugging Face")]),
             ("Rented", "paid to others", C.MONEY, [("DigitalOcean", "AMD MI350X"), ("ScitiX", "NVIDIA B200, H200, H100")])],
            "Source: RadixArk posts, 2026; interview of 5 August 2026; DigitalOcean and ScitiX, 2026.", "Private: training back end and sandbox service. Open source: SGLang, Miles, guessers. Rented: DigitalOcean with AMD chips, ScitiX with NVIDIA chips.")


def opposite():
    near_misses("svg/radixark-opposite.svg", "Two companies, two different answers", "What each keeps private and how each means to earn", "Table comparing Inferact and RadixArk on five questions.",
                [("The free engine", "vLLM; a foundation owns the name", "SGLang; a charity owns it"), ("A private engine?", "Not said: the contract does not tell how the installed engine differs from the free one", "No private copy, says the chief executive"), ("What is private", "Control layer, agents that search for settings", "Software for training"),
                 ("Sells tokens in public", "Yes, since November 2026, with a price list", "No"), ("Seats in the project", "16 of 62; 5 of 11 leads; 3 of the 5 that decide a dispute", "9 of the 18 who drive merges")],
                "Source: Inferact contract and price page, November and December 2026; interview with Ying Sheng, 36Kr, 5 August 2026; lists of maintainers, 30 December 2026.", heads=("", "Inferact", "RadixArk"), cols=(200, 352, 352), last=False, strong=False)


def owner():
    s = SVG(960, 372, "Who owns SGLang", "SGLang belongs to the charity LMSYS, which had an income of 0.9 million dollars in 2025. Its eight officers include both founders of RadixArk, which raised 100 million, very likely a third person from there, and Lianmin Zheng, who works at Meta. Nine companies form a consortium that advises on the roadmap.")
    s.heading("The engine belongs to a charity that took in $0.9 million in 2025", "Who owns SGLang, who decides, and who pays. The numbers at the arrows: officers of the charity")
    s.box(380, 84, 200, 58, "SGLang", "free to use, Apache license", N, size=16)
    s.box(330, 196, 300, 74, "LMSYS, a charity", "owns SGLang; income of 2025: $0.9 million", G, size=15)
    s.line(480, 194, 480, 146, C.INK2, 2, arrow=True); s.text(492, 174, "owns", 12.5, C.INK2)
    s.box(28, 196, 220, 74, "RadixArk", "raised $100 million; 9 of 18 people who drive merges", M, size=15)
    s.line(250, 233, 326, 233, C.INK2, 2, arrow=True); s.text(288, 222, "2 or 3 of 8", 12, C.INK2, anchor="middle")
    s.box(712, 196, 220, 74, "Meta", "employs the co-lead; 4 of 18 who drive merges", C.INK2, size=15)
    s.line(710, 233, 634, 233, C.INK2, 2, arrow=True); s.text(672, 222, "1 of 8", 12, C.INK2, anchor="middle")
    s.box(200, 300, 560, 34, "Consortium of nine companies, RadixArk among them: gives advice", "", X, size=13.5)
    s.source("Source: LMSYS, about page and tax data for 2025 (ProPublica); SGLang's list of maintainers, 30 December 2026; consortium post, 12 November 2026.")
    s.save("svg/radixark-owner.svg")


def seats():
    Q.seats("charts/radixark-seats.svg", "SGLang", "RadixArk", "Half of the 18 people who drive merges work at RadixArk", "People who may accept changes into SGLang and skip the checks (merge oncalls), by employer",
            "Source: SGLang's list of maintainers, 30 December 2026; employers from commit addresses, posts and profiles, data/calc/maintainers_by_employer.csv. Others with write access may merge after the checks; their number is not public.")


def training():
    fig, axs = K.plt.subplots(1, 3, figsize=(9.6, 3.9)); fig.subplots_adjust(top=.66, bottom=.18, left=.05, right=.97, wspace=.3)
    fig.text(.03, 1 - .32 / 3.9, "Where RadixArk hopes to earn: training that wastes less of the chip", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 3.9, "Training of Qwen3.8-27B on 144 H200, open software against its own private one", fontsize=10.5, color=C.INK2, va="center")
    for ax, (t, a, b, f, c) in zip(axs, [("Share of the chip's peak", 16, 37, "{}%", N), ("Tokens a second, whole loop", 8300, 16800, "{:,}", N), ("GPU time, open = 100", 100, round(100 * 8300 / 16800), "{}", M)]):
        ax.bar([0], [a], width=.52, color=C.WAIT); ax.bar([1], [b], width=.52, color=c); ax.set_title(t, loc="left", fontsize=11, fontweight="bold")
        for i, v in enumerate((a, b)):
            ax.text(i, v + max(a, b) * .03, f.format(v), ha="center", fontweight="bold")
        ax.set_xticks([0, 1], ["Open", "Private"]); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.set_ylim(0, max(a, b) * 1.18); ax.set_xlim(-.6, 1.6)
    K.save(fig, "charts/radixark-training.svg", "Source: RadixArk, 18 November 2026, grade D: comparable runs, not identical ones. GPU time is our division of the two token counts.", "Open and private training software", "Share of the chip's peak 16 against 37 percent; tokens a second 8,300 against 16,800; GPU time 100 against 49.")


def advantage():
    Q.advantage("charts/radixark-advantage.svg", ME, "RadixArk", "Strong in the project, with almost nothing yet on the business side")


if __name__ == "__main__":
    timeline(); doors(); stack(); opposite(); owner(); seats(); training(); advantage()
