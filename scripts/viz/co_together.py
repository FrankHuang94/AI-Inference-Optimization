"""Pictures for the Together AI deep dive. Data: milestones, funding, gpu_prices; data/calc/together_lead.csv and seller_ranks.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import company_kit as Q
from story_kit import two_panels
from svgkit import wrap
from timeline import column_timeline

ME = "together_ai"
N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def timeline():
    column_timeline("svg/together-timeline.svg", "From idle university computers to a cloud of rented chips", "Blue: product or research. Orange: money or price. Violet: purchase or supplier. Red: something went wrong.",
                    "Timeline of Together AI from June 2022 to January 2027.",
                    [("tg8-ms-founded", "Starts with a plan to pool idle GPUs", C.INK2), ("tg8-ms-trc", "Runs a Stanford test on idle university GPUs", N), ("tg8-ms-redpajama", "RedPajama, open training text", N), ("tg8-ms-api", "Sells access and clusters from data centers", N),
                     ("tg8-ms-dao", "Tri Dao, of FlashAttention, joins", N), ("b05-ms-together23", "Its engine goes on sale; a 70B model falls from $3.00 to $0.90", M), ("tg8-ms-turbo24", "One model in three number formats", N), ("tg8-ms-codesandbox", "Buys CodeSandbox", X),
                     ("fund_together_ai_2025-02-20_08", "Series B, $305M at $3.3B", M), ("ms-sd-atlas25", "ATLAS, a guesser that learns from traffic", N), ("tg8-ms-cmsilver", "SemiAnalysis lowers its clusters from Gold to Silver", B), ("fund_together_ai_2026-07-01_09", "Series C, $800M at $8.3B", M),
                     ("tg8-ms-capacity26", "Chips from IBM, Larsen & Toubro and HUMAIN", X), ("tg8-ms-cmbronze", "Rating falls to Bronze", B), ("c216-ms-tkcc26", "A compiler run by AI agents", N), ("tg8-ms-leak", "Says that stored prompts were stolen", B), ("tg8-ms-h100renew", "Renews old chips at a price 72% higher", M),
                     ("c214-ms-together-off", "Pictures and video leave the shared service (planned)", N)],
                    "Source: data/milestones.csv and data/funding.csv; company posts, SemiAnalysis, a supplier's SEC filing, 2022 to 2026.")


def value():
    Q.rounds("charts/together-value.svg", ME, "Value: $1.25 billion in 2024, $8.3 billion in 2026", "Value by round, billions of US dollars. Only the last is stated as after the new money.",
             "Source: data/funding.csv; company posts and release, 2023 to 2026 (D). A loan on machines is left out.", "Seed and Series A in 2023: value not published. 1.25 billion in March 2024, 3.3 billion in February 2025, 8.3 billion in July 2026.",
             skip=("tg8-fund-trinity",), short={"fund_together_ai_2024-03-13_07": "Series A2"})


def doors():
    Q.doors("svg/together-doors.svg", "Four ways to buy, from single tokens to whole clusters", "List prices of 30 December 2026",
            [("Shared service", "Open models by the token, in fast, normal and spare-capacity tiers", "Pay per million tokens", "GLM-5.3: $1.26 in, $3.96 out"), ("Reserved service", "Your own machines, or a fixed amount of tokens with a promise", "Pay per GPU-hour or month", "H100 at $5.49, B300 at $11.49"),
             ("GPU clusters", "Bare chips with a job manager, to train or serve what you like", "Pay per GPU-hour", "H100 at $3.99; half price if it may be taken back"), ("Training and sandboxes", "Tuning on your data; closed rooms for code that an AI writes", "Per token, or per hour", "Training from $11 a B200-hour")],
            "Source: Together AI price page and documentation, opened 30 December 2026.")


def stack():
    Q.stack("svg/together-stack.svg", "An engine of its own, with open engines beside it", "Only parts that Together or a supplier has documented", "Customers: Decagon, DuckDuckGo, Datadog, Luma AI and others",
            [("Private", "own code", C.COMPUTE, [("Inference engine", "since 2023; kernels of its own"), ("ATLAS and other guessers", "learn from live traffic"), ("Together Compiler", "AI agents re-tune live models")]),
             ("Open source", "anyone can use it", C.INK2, [("vLLM, TensorRT-LLM", "named in two customers' stories"), ("NVIDIA Dynamo, SMG", "routing in front of the engine"), ("FlashAttention, Mamba", "from its scientists' university labs")]),
             ("Rented", "and some owned", C.MONEY, [("ChronoScale", "6,144 H100"), ("Rumble, IBM", "B300, $270M and $240M"), ("IREN, Hypertec", "sites in Canada and the US"), ("L&T, HUMAIN", "India and Saudi Arabia, from 2027")])],
            "Source: Together AI posts, 2023 to 2026; filings of ChronoScale, Rumble and IREN; releases of IBM, Larsen & Toubro and HUMAIN, 2026.",
            "Private: inference engine, ATLAS guessers, Together Compiler. Open source: vLLM, TensorRT-LLM, Dynamo, SMG, FlashAttention, Mamba. Rented and some owned: ChronoScale, Rumble, IBM, IREN, Hypertec, Larsen & Toubro, HUMAIN.")


def lead():
    r = Q.calc("together_lead.csv"); num = lambda v: float(v) if v else None; col = {"speed for each user": C.COMPUTE, "work of the machine": M, "not stated": C.INK2}
    fig, ax = K.figure("For each user the claimed lead is small. For the machine it is up to 3 times", "How many times faster than an open engine, by Together's own tests. The tests are not alike.", h=5.2, bottom=.26, left=.08, top=.76)
    for i, q in enumerate(r):
        lo, mid, hi, c = num(q["low"]), num(q["middle"]), num(q["high"]), col[q["kind"]]
        if lo and hi:
            ax.bar(i, hi - lo, bottom=lo, width=.2, color=C.TINT.get(c, C.GRID), edgecolor=c, lw=1.2, zorder=2)
        if not (lo and hi and not mid):
            ax.scatter([i], [mid or hi], s=120, facecolor=c if mid else C.SURFACE, edgecolor=c, linewidths=2, zorder=4)
        t = f"{lo:g} to {hi:g}" if lo and hi and not mid else f"{mid:g}" if mid and not lo else f"{mid:g}\n({lo:g} to {hi:g})" if mid else f"up to {hi:g}"
        ax.text(i, (hi or mid) + .22, t, ha="center", va="bottom", fontweight="bold", fontsize=10.5)
    ax.axhline(1, color=C.INK2, lw=1.5, ls=(0, (6, 4))); ax.text(-.42, .9, "1 = no lead", fontsize=9.5, color=C.INK2, va="top")
    ax.set_xticks(range(len(r)), [f"{K.MONTH(q['date'])}\n" + "\n".join(wrap("against " + q["against"], 9, 80)) for q in r], fontsize=9); ax.set_xlim(-.5, len(r) - .5); ax.set_ylim(.5, 5.3); ax.set_yticks([1, 2, 3, 4], ["1×", "2×", "3×", "4×"]); ax.grid(axis="x", visible=False)
    fig.legend(handles=[K.plt.Line2D([], [], marker="o", color=c, ls="", ms=9, label=k) for k, c in col.items()], loc="upper left", bbox_to_anchor=(.02, .865), ncols=3, fontsize=10)
    K.save(fig, "charts/together-lead.svg", "Source: Together AI posts, 2023 to 2026, all grade D; data/calc/together_lead.csv. Hollow: only an upper limit is given. July 2024: read by us from two charts, with one request and with 16 at once. In the highest of the six pairs of November 2026 Together used eight chips and the other side four.",
           "Together AI's claimed lead over open engines", "; ".join(f"{q['date']}, {q['kind']}: {q['low'] or ''} {q['middle'] or ''} {q['high'] or ''} times against {q['against']}" for q in r))


def ranks():
    Q.ranks("charts/together-ranks.svg", ME, "Together AI", "In front on some models, near the back on another", "Together AI's place among all measured offers of each model, 30 December 2026. Left is best.")


def decagon():
    def left(s, x, y):
        s.box(x, y, 432, 50, "Together AI writes", "customer story, opened December 2026", C.INK2, size=13.5, body_size=12)
        s.box(x, y + 60, 212, 78, "under 400 ms", "the model's part of 95 of 100 turns; before \"seconds\"", N, size=18, body_size=12); s.box(x + 220, y + 60, 212, 78, "a sixth of the cost", "for each turn, against closed models", M, size=16, body_size=12)
    def right(s, x, y):
        s.box(x, y, 432, 50, "Modal and Decagon write", "joint article of 5 November 2025", C.INK2, size=13.5, body_size=12)
        s.box(x, y + 60, 212, 78, "65% less delay", "for the same voice product", N, size=17, body_size=12); s.box(x + 220, y + 60, 212, 78, "SGLang inside", "with a guesser that Modal trained", C.INK2, size=16, body_size=12)
    two_panels("svg/together-decagon.svg", "One voice product, two suppliers who tell the story", "Decagon sells voice agents for customer service. Both sellers are named as its host.",
               "Two panels. Left: Together says 95 of 100 turns take under 400 milliseconds and cost a sixth. Right: Modal and Decagon say delay fell 65 percent on SGLang with a guesser that Modal trained.",
               ("What Together takes credit for", left, "A co-founder confirms the saving: a fifth to a seventh", G), ("What Modal takes credit for", right, "Their article gives no figure for cost", C.INK),
               "Source: Together AI customer page; Modal and Decagon, 5 November 2025; The New York Times, 1 July 2026, read in The Star.", h=330)


def rent():
    g = {r["gpu_price_id"]: float(r["usd_per_gpu_hour"]) for r in K.rows("gpu_prices.csv")}; now = g["tg8-gpu-chrn"]
    items = [("pays a supplier now", now, C.TINT[M], "about "), ("pays from March 2027", now * 1.72, C.TINT[M], "about "), ("charges, chip in a cluster", g["tg8-gpu-h100-od"], M, ""), ("charges, chip behind a model", g["together-01"], M, "")]
    fig, ax = K.figure("One old contract: the rent of an H100 rises 72%", "US dollars for one hour of an H100. Light: what Together pays one supplier. Full: its list price, December 2026.", h=3.9, left=.27, bottom=.16)
    for i, (t, v, c, a) in enumerate(reversed(items)):
        ax.barh(i, v, height=.55, color=c, edgecolor=M, lw=1.4); ax.text(v + .07, i, f"{a}\\${v:.2f}" if not a else f"{a}\\${v:.1f}", va="center", fontweight="bold")
    ax.set_yticks(range(4), [q[0] for q in reversed(items)]); ax.set_xlim(0, 6.6); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/together-rent.svg", "Source: ChronoScale 10-K and 8-K, 2026 (grade A for revenue, number of chips and the 72%); the hourly rate is our division and assumes that every chip was billed all year. List prices: data/gpu_prices.csv. One contract, not its whole bill; the renewal covers half of the chips and asks for a better network.",
           "H100 hour: what Together pays and charges", f"Pays about {now:.1f} dollars now and about {now * 1.72:.1f} from March 2027; charges {g['tg8-gpu-h100-od']:.2f} in a cluster and {g['together-01']:.2f} behind a model.")


def advantage():
    Q.advantage("charts/together-advantage.svg", ME, "Together AI", "The people are the clearest strength; most of the rest can be copied")


if __name__ == "__main__":
    timeline(); value(); doors(); stack(); lead(); ranks(); decagon(); rent(); advantage()
