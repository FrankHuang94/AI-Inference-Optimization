"""Pictures for the Inferact deep dive. Data: milestones; data/calc/maintainers_by_employer.csv, inferact_openrouter_daily.csv, inferact_pipeline.csv, vllm_agent_weeks.csv."""
import datetime as D
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import company_kit as Q
from timeline import column_timeline

ME = "inferact"
N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD
day = D.date.fromisoformat


def timeline():
    column_timeline("svg/inferact-timeline.svg", "From a university project to a seller of tokens in three years", "Blue: product or software. Orange: money. Violet: partner. Green: adoption.",
                    "Timeline from June 2023, when vLLM was published, to December 2026.",
                    [("vllm-m04", "First package of vLLM, from Berkeley", N), ("vllm-m10", "The university gives it to the Linux Foundation", G), ("vllm-m19", "PyTorch Foundation takes vLLM as a hosted project", G), ("en8-ms-skylsvp25", "Lightspeed gives the Berkeley lab $500,000", M),
                     ("fund_inferact_2026-01-22_21", "Inferact starts: $150M at $800M", M), ("en8-ms-kvv26", "Its platform passes Moonshot's test for Kimi K3", G), ("en8-ms-googletpu26", "One plan with Google for vLLM on TPU", X), ("en8-ms-amdinf26", "Work with AMD", X),
                     ("en8-ms-minimax26", "Runs part of MiniMax's production", G), ("en8-ms-moonshot26", "Prepares Kimi models with Moonshot", X), ("en8-ms-hy4inf26", "Runs Tencent's Hy4", G), ("en8-ms-orinf26", "Starts to sell tokens on a marketplace", N), ("en8-ms-orpeak26", "2.8 trillion tokens there in one day", G)],
                    "Source: data/milestones.csv and data/funding.csv; company and foundation posts, 2023 to 2026.")


def doors():
    Q.doors("svg/inferact-doors.svg", "Four ways to pay the makers of a free engine", "Prices only where they are public, 30 December 2026",
            [("Model APIs", "Eleven open models by the token", "Pay per million tokens", "GLM-5.4: $1.40 in, $4.40 out"), ("Reserved capacity", "A fixed number of tokens a minute, or servers of your own", "Contract", "Price not published; unused tokens expire"),
             ("In your own cloud", "The platform on your machines, with a control layer", "Contract", "Price not published"), ("Engineers", "Maintainers of vLLM who work inside your team", "Contract", "Price not published")],
            "Source: Inferact price page and documentation, opened 30 December 2026.")


def stack():
    Q.stack("svg/inferact-stack.svg", "The engine is free. What surrounds it is sold", "Only parts that Inferact has documented", "Customers and users: MiniMax, Tencent, Prime Intellect and others",
            [("Private", "own code", C.COMPUTE, [("Control layer", "runs and watches the servers"), ("Engine components", "installed at customers; how they differ from vLLM is not said"), ("Agent V", "AI agents that search for better settings")]),
             ("Open source", "anyone can use it", C.INK2, [("vLLM", "owned by a foundation; five of eleven leads work here"), ("TPU and AMD kernels", "opened by Inferact in 2026"), ("Guessers, 4-bit models", "37 files on Hugging Face")]),
             ("Rented", "paid to others", C.MONEY, [("GPUs by NVIDIA", "suppliers not named; AMD chips at customers"), ("Google TPUs", "through a partnership")])],
            "Source: Inferact contract of 3 November 2026, documentation and posts; Hugging Face and GitHub, December 2026.",
            "Private: control layer, engine components installed at customers, Agent V. Open source: vLLM, TPU and AMD kernels, guessers. Rented: NVIDIA and AMD GPUs, Google TPUs.")


def seats():
    Q.seats("charts/inferact-seats.svg", "vLLM", "Inferact", "A quarter of the seats, and three of the five that decide a dispute", "People who may accept changes to vLLM, by employer, and lead seats below them. 62 people, 11 leads.",
            "Source: vLLM's list of committers and governance rules, 30 December 2026; employers from commit addresses, posts and profiles, data/calc/maintainers_by_employer.csv. IBM owns Red Hat. Above the 11 stand five lead maintainers, three of whom run Inferact.", lead=True)


def agent():
    r = Q.calc("vllm_agent_weeks.csv"); r = [q for q in r if "2026-09-01" <= q["week_from"] <= "2026-12-21"]
    fig, ax = K.figure("A robot's name on half of all changes, and what it means", "Share of vLLM's changes that name the account vllm-agent as a co-author, by week, 2026", h=4.3, bottom=.17)
    x = [day(q["week_from"]) for q in r]; y = [100 * int(q["name_as_coauthor"]) / int(q["changes"]) for q in r]
    ax.bar(x, y, width=5, color=C.WAIT); ax.axvline(D.date(2026, 10, 9), color=C.INK2, lw=1.5, ls=(0, (6, 4)))
    ax.text(D.date(2026, 10, 7), 55, "14 October: the test robot starts\nto bring old proposals up to date.\nEach time it leaves this name", ha="right", va="top", fontsize=10)
    ax.text(x[-1], y[-1] + 1.5, f"{y[-1]:.0f}%", ha="center", fontweight="bold"); ax.set_ylim(0, 68); ax.set_yticks([0, 20, 40, 60], ["0", "20%", "40%", "60%"]); ax.grid(axis="x", visible=False)
    ax.set_xticks([D.date(2026, 9, 1), D.date(2026, 10, 1), D.date(2026, 11, 1), D.date(2026, 12, 1)], ["Sep", "Oct", "Nov", "Dec"])
    K.save(fig, "charts/inferact-agent.svg", "Source: git history of vLLM, 30 December 2026, our count, data/calc/vllm_agent_weeks.csv; change 61592 of 14 October. As the only author the account made 11 changes since July.",
           "Share of vLLM changes that name vllm-agent", "Zero until mid-October 2026, then rising from 35 percent to between 50 and 60 percent in December. " + ", ".join(f"{a}: {b:.0f}%" for a, b in zip(x, y)))


def market():
    r = Q.calc("flash1214_daily.csv"); x = [day(q["date"]) for q in r]; names = [k for k in r[0] if k != "date"]
    fig, ax = K.figure("Quick with a new model, never alone, and gone again", "Tokens of DeepSeek V4.1 Flash 1214 sold each day on the marketplace OpenRouter, trillions, December 2026", h=4.9, bottom=.16)
    for n in names:
        y = [float(q[n]) for q in r]; me = n == "Inferact"
        ax.plot(x, y, color=N if me else C.INK2 if "maker" in n else M if n in ("Together AI", "Morph") else C.WAIT, lw=3.2 if me else 1.8, ls=(0, (5, 3)) if "maker" in n else "-", zorder=5 if me else 2)
        if me:
            i = y.index(max(y)); ax.scatter([x[i]], [y[i]], s=60, color=N, edgecolors="white", zorder=6)
    for d, v, s, b in ((D.date(2026, 12, 16), 9.95, "DeepSeek, the maker", False), (D.date(2026, 12, 17), 5.05, "Together", False), (D.date(2026, 12, 26), 4.3, "Morph", False), (D.date(2026, 12, 18), 3.35, "Inferact, best day: 2.6", True), (D.date(2026, 12, 28), .32, "Inferact", True)):
        ax.text(d, v, s, ha="center" if v != 3.35 else "left", va="bottom", fontsize=10, fontweight="bold" if b else "normal", zorder=7, bbox=dict(fc="white", ec="none", pad=.8, alpha=.85))
    ax.set_ylim(0, 11); ax.set_yticks([0, 2, 4, 6, 8, 10], ["0", "2T", "4T", "6T", "8T", "10T"]); ax.set_xlim(D.date(2026, 12, 14), D.date(2026, 12, 30)); ax.set_xticks([D.date(2026, 12, k) for k in (14, 17, 20, 23, 26, 30)], ["14 Dec", "17", "20", "23", "26", "30 Dec"]); ax.grid(axis="x", visible=False)
    K.save(fig, "charts/inferact-market.svg", "Source: OpenRouter's public counts for eight sellers of this model, 14 to 30 December 2026; data/calc/flash1214_daily.csv. Gray: Fireworks, DeepInfra, ModelRun and InferenceNet. Other sellers, and customers outside the marketplace, are not shown.",
           "Tokens of one new model by seller", "; ".join(f"{n}: best day {max(float(q[n]) for q in r):.2f}, last day {float(r[-1][n]):.2f} trillion" for n in names))


def pipeline():
    r = Q.calc("inferact_pipeline.csv"); lab = [f"{q['first_word_limit_s']} s" if q["first_word_limit_s"] != "full" else "no limit" for q in r]
    fig, ax = K.figure("The headline is one column of seven", "Requests a second for each chip while half of all users get the first word within the limit. Pale: left out by the makers", h=4.6, bottom=.2)
    for k, n, c, ls, m in (("weights_split", "weights split", C.INK2, "-", "s"), ("experts_split", "experts split", C.WAIT, "-", "^"), ("pipeline", "pipeline, the new layout", N, "-", "o")):
        p = [(i, float(q[k])) for i, q in enumerate(r) if q[k]]; ax.plot(*zip(*p), color=c, ls=ls, marker=m, ms=8, lw=2.2, mec="white", label=n)
    ax.axvspan(1.6, 2.4, color=C.TINT[N], zorder=0); ax.text(2, 3.86, "the headline:\n17% and 23% more", ha="center", va="bottom", fontsize=9.5)
    ax.text(0, 2.02, "here it loses", ha="center", va="top", fontsize=9.5); ax.text(6, 3.7, "here it ties", ha="center", fontsize=9.5); ax.axvspan(3.6, 5.4, color="white", alpha=.72, zorder=3); ax.text(4.5, 3.86, "beyond saturation,\nnot compared", ha="center", va="bottom", fontsize=9.5, zorder=5)
    ax.set_xticks(range(len(r)), lab); ax.set_ylim(1.8, 4.3); ax.set_yticks([2, 2.5, 3, 3.5]); ax.set_xlabel("limit for the first word"); ax.grid(axis="x", visible=False); ax.legend(loc="lower right", fontsize=10)
    K.save(fig, "charts/inferact-pipeline.svg", "Source: Inferact, November 2026, grade C: MiniMax M3.1 Flash on two B300, vLLM nightly build, 100,000 cached and 7,500 to 12,500 new tokens, random text. The scale starts at 1.8.",
           "Three ways to read prompts on two chips", "; ".join(f"limit {a}: weights {q['weights_split']}, experts {q['experts_split'] or 'not reached'}, pipeline {q['pipeline']}" for a, q in zip(lab, r)))


def advantage():
    Q.advantage("charts/inferact-advantage.svg", ME, "Inferact", "Strong in people, neutrality and the project; weak where money is made")


if __name__ == "__main__":
    timeline(); doors(); stack(); seats(); agent(); market(); pipeline(); advantage()
