"""Pictures for the Modal deep dive. Data: milestones, funding, revenue, gpu_prices; data/calc/modal_*.csv, seller_ranks.csv."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import company_kit as Q
from timeline import column_timeline

ME = "modal"
N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def timeline():
    column_timeline("svg/modal-timeline.svg", "From a tool for data teams to a cloud for agents", "Blue: product. Orange: money and price. Violet: suppliers. Red: trouble.",
                    "Timeline of Modal from October 2023 to December 2026.",
                    [("md8-ms-modal-ga23", "Open to everyone, after two years of building; Series A, $16M", M), ("md8-ms-modal-sandbox25", "Sells closed rooms for AI agents", N), ("l311-ms-modalgpu25", "Wakes programs together with their GPU memory", N), ("fund_modal_2025-09-29_11", "Series B, $87M at $1.1B", M),
                     ("fund_modal_2026-05-21_12", "Series C, $355M at $4.65B", M), ("md8-ms-modal-endpoints26", "Sells finished model servers, and shows their code", N), ("l312-ms-modal1m26", "One million rooms at once, in a test", N), ("md8-ms-modal-incident26", "A customer's open program had served as base for an attack on Hugging Face", B),
                     ("fund_modal_2026-10-14_13", "Series D, $750M at $15.75B; run rate above $1B", M), ("md8-ms-modal-gvisor26", "Helps to run gVisor, the wall around its containers", X), ("md8-ms-modal-priceup26", "Raises prices of new chips by 9 to 27%", M), ("md8-ms-modal-rubin26", "Rents 576 Rubin chips for five years", X)],
                    "Source: data/milestones.csv and data/funding.csv; company posts and a filing, 2023 to 2026.")


def doors():
    Q.doors("svg/modal-doors.svg", "Time on other people's computers, by the second", "List prices of 30 December 2026",
            [("Functions", "The customer's own code, started when it is needed", "Pay per second", "H100 at $4.29 an hour; processor and memory extra"), ("Sandboxes", "A closed room in which an AI agent may run code", "Pay per second", "$0.14 a core-hour, $0.024 a GiB-hour"),
             ("Models", "Shared by the token, or a server of one's own", "Pay per token or second", "DeepSeek V4.1 Flash 1214: $0.25 in, $1.00 out"), ("Clusters", "Several machines joined for training", "Pay per second", "B300 at $8.99 an hour")],
            "Source: modal.com/pricing, opened 30 December 2026.")


def stack():
    Q.stack("svg/modal-stack.svg", "Its own floor under other people's engines", "Only parts that Modal names in public", "Customers: Ramp, Meta, Figma, Decagon, Sakana AI",
            [("Private", "own code", C.COMPUTE, [("Start", "file system, container runtime, snapshots"), ("Buying", "a planner that rents where it is cheapest"), ("Router", "sends a session back to its saved text")]),
             ("Open source", "shared work", C.INK2, [("gVisor", "the wall between customers; Modal helps to run it"), ("SGLang, vLLM", "the engines"), ("DFlash", "guessers from Z Lab, tuned by Modal")]),
             ("Rented", "from others", C.MONEY, [("22 hosting companies", "from Amazon to small markets"), ("NVIDIA chips only", "every GPU on its price list")])],
            "Source: Modal posts, May to November 2026; its list of suppliers of 1 October 2026, copied by the Third Party Index.",
            "Private: file system, runtime, snapshots, buying, router. Open source: gVisor, SGLang, vLLM, DFlash. Rented: 22 hosting companies, NVIDIA chips only.")


def rectangles():
    h = np.linspace(0, 24, 241); bump = lambda c, w, a: a * np.exp(-((h - c + 12) % 24 - 12) ** 2 / (2 * w * w))
    single = .6 + bump(14, 1.7, 8.4); cs = [(2, 2.2, 5), (6, 1.8, 6), (9, 2, 6), (12, 1.6, 7), (15, 2, 6), (18, 1.8, 7), (21, 2.1, 6)]
    pool = 3 + sum(bump(*c) for c in cs)
    fig, axs = K.plt.subplots(1, 2, figsize=(9.6, 4.3)); fig.subplots_adjust(top=.70, bottom=.17, left=.06, right=.98, wspace=.12)
    fig.text(.03, .94, "Chips are sold in rectangles. Demand comes in peaks", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, .87, "An invented day. Orange: chips under contract. Blue: chips in use.", fontsize=10.5, color=C.INK2, va="center")
    for ax, y, t in ((axs[0], single, "One customer with a contract"), (axs[1], pool, "Seven customers in one pool")):
        top = y.max() * 1.04; use = y.mean() / top; ax.fill_between(h, 0, top, color=C.TINT[M], lw=0); ax.plot([0, 24, 24, 0, 0], [0, 0, top, top, 0], color=M, lw=1.8); ax.fill_between(h, 0, y, color=N, lw=0)
        ax.set_title(f"{t}: {use * 100:.0f}% in use", fontsize=11.5, loc="left", fontweight="bold", pad=8); ax.set_xticks([0, 6, 12, 18, 24], ["0:00", "6:00", "12:00", "18:00", "24:00"]); ax.set_yticks([]); ax.grid(False); ax.set_xlim(-.2, 24.2); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/modal-rectangles.svg", "Source: our illustration with made-up curves, not measured data. The idea and the word are from Modal's chief executive, October 2026.", "Contracts and demand over one day", f"One customer uses {single.mean() / (single.max() * 1.04) * 100:.0f} percent of a contract sized for its peak; seven customers together use {pool.mean() / (pool.max() * 1.04) * 100:.0f} percent. Invented curves.")


def kimi():
    q = Q.calc("modal_kimi_k26.csv"); f = lambda k: [float(r[k]) for r in q]; u = [r["users_at_once"] for r in q]
    bx, ax_, by, ay = f("before_tokens_per_s_per_user"), f("after_tokens_per_s_per_user"), f("before_million_tokens_per_min_per_gpu"), f("after_million_tokens_per_min_per_gpu")
    fig, ax = K.figure("At equal load: twice the work, and almost three times the speed for each user", "Kimi K2.6 on four B200. The numbers in the circles are the users at once.", h=5.0, bottom=.17, right=.95)
    for x, y, c, t, dx, dy in ((bx, by, C.WAIT, "before", 6, -.17), (ax_, ay, N, "after", 8, .1)):
        ax.plot(x, y, color=c, lw=2.4, zorder=2); ax.scatter(x, y, s=250, color=c, edgecolors="white", linewidths=1.5, zorder=4)
        for a, b, k in zip(x, y, u):
            ax.text(a, b, k, ha="center", va="center", color="white" if c == N else C.INK, fontweight="bold", fontsize=10, zorder=5)
        ax.text(x[0] + dx, y[0] + dy, t, fontweight="bold", va="center", fontsize=11)
    ax.annotate("", (bx[2], ay[2] - .12) if False else (ax_[2] - 12, ay[2] - .02), (bx[2] + 10, by[2] + .05), arrowprops=dict(arrowstyle="->", color=C.INK2, lw=1.6))
    ax.text(150, 1.98, f"four users:\n{ay[2] / by[2]:.1f} times the work", ha="right", fontsize=10.5); ax.annotate("", (ax_[3] + 3, ay[3] - .14), (bx[0] + 2, by[0] + .13), arrowprops=dict(arrowstyle="->", color=M, lw=1.6, ls=(0, (5, 3))))
    ax.text(170, .62, "Modal's 5.6 times,\nas we read it: one user\nbefore, six after", fontsize=10.5, color=C.INK, va="center")
    ax.set_xlabel("Tokens a second for each user"); ax.set_ylabel("Million tokens a minute for each GPU"); ax.set_xlim(0, 440); ax.set_ylim(0, 3)
    K.save(fig, "charts/modal-kimi.svg", "Source: Modal, chart in \"Trillion tokens, trillion parameters\", 2026, read by us within about 2%; grade D. Requests of about 100,000 tokens with 500 tokens of answer; engine SGLang.", "Speed for each user against work for each GPU, before and after Modal's changes",
           "; ".join(f"{k} users: {a:g} to {b:g} tokens a second, {c:g} to {d:g} million tokens a minute" for k, a, b, c, d in zip(u, bx, ax_, by, ay)))


def ranks():
    Q.ranks("charts/modal-ranks.svg", ME, "Modal", "Very fast on one model, slow on another", "Modal's place among all measured offers of each model, 30 December 2026. Left is best.")


def machine():
    q = Q.calc("modal_same_machine.csv"); n = len(q)
    fig, ax = K.figure("Add processor and memory before you compare", "One hour of the same machine: one H100, 16 virtual processors, 118 GiB of memory. List prices, December 2026.", h=4.3, left=.14, bottom=.13, top=.74)
    for i, r in enumerate(reversed(q)):
        x = 0
        for k, c in (("gpu_usd", N), ("cpu_usd", C.INK2), ("memory_usd", C.MEMORY)):
            if r[k]:
                ax.barh(i, float(r[k]), left=x, height=.56, color=c, edgecolor=C.SURFACE, lw=1.5); x += float(r[k])
        if not r["gpu_usd"]:
            ax.barh(i, float(r["all_in_usd"]), height=.56, color=C.WAIT); x = float(r["all_in_usd"]); ax.text(x / 2, i, "one price for everything", ha="center", va="center", fontsize=10)
        ax.text(float(r["all_in_usd"]) + .1, i, f"\\${float(r['all_in_usd']):.2f}", va="center", fontweight="bold")
    ax.set_yticks(range(n), [r["seller"] for r in reversed(q)]); ax.set_xlim(0, 9.9); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=t) for t, c in (("GPU", N), ("processor", C.INK2), ("memory", C.MEMORY))], loc="upper left", bbox_to_anchor=(.02, .83), ncols=3, fontsize=10)
    K.save(fig, "charts/modal-machine.svg", "Source: price pages of the five sellers, 30 December 2026; data/calc/modal_same_machine.csv. The size is that of Baseten's machine. Northflank's page does not say if its GPU price includes the rest; we assumed not.", "Price of one hour of the same H100 machine at five sellers", "; ".join(f"{r['seller']} {r['all_in_usd']} dollars" for r in q))


def revenue():
    t = [("Sep 2025", 60, None), ("May 2026", 300, 100), ("Oct 2026", 1000, 300)]
    fig, ax = K.figure("Seventeen times in thirteen months, by its own word", "Yearly run rate, millions of dollars. Not audited revenue.", h=4.4, bottom=.19, right=.93)
    for i, (d, v, s) in enumerate(t):
        ax.bar(i, v - (s or 0), width=.5, color=M); ax.text(i, v + 18, {60: "about \\$60M", 300: "above \\$300M", 1000: "above \\$1B"}[v], ha="center", fontweight="bold", fontsize=12)
        if s:
            ax.bar(i, s, bottom=v - s, width=.5, color=C.TINT[M], edgecolor=M, lw=1.5); ax.text(i, v - s / 2, "rooms for agents" if s > 200 else "", ha="center", va="center", fontsize=10); ax.text(i, (v - s) / 2, "functions,\nmostly inference" if s > 200 else "", ha="center", va="center", fontsize=10, color="white", fontweight="bold")
    ax.set_xticks(range(3), ["September 2025\n(chief executive to Reuters)", "May 2026\n(company; rooms \"more than a third\")", "October 2026\n(company; rooms $300M)".replace("$", "\\$")], fontsize=10); ax.set_ylim(0, 1130); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/modal-revenue.svg", "Source: Reuters, May 2026 (grade E); Modal, May and October 2026 (grade D). A run rate is one month times twelve. The split between functions and rooms is from the company and its chief executive.", "Modal's yearly run rate", "60 million dollars in September 2025, 300 million in May 2026, above 1 billion in October 2026, of which 300 million from sandboxes.")


def overlap():
    q = [r for r in Q.calc("modal_supplier_lists.csv") if r["seller"] != "Modal"]
    fig, ax = K.figure("Its customers buy from its rivals, too", "72 companies name Modal in their legal list of suppliers. How many of them also name ...", h=4.6, left=.17, bottom=.12)
    for i, r in enumerate(reversed(q)):
        v = int(r["of_the_72_that_name_modal"]); ax.barh(i, v, height=.58, color=C.INK2); ax.text(v + .4, i, str(v), va="center", fontweight="bold")
    ax.set_yticks(range(len(q)), [r["seller"] for r in reversed(q)]); ax.set_xlim(0, 36); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/modal-overlap.svg", "Source: Third Party Index, a catalog of companies' own supplier lists, 30 December 2026; our count in data/calc/modal_supplier_lists.csv. 40 of the 72 name at least one of Baseten, Fireworks, Together and DeepInfra.", "Other sellers named by the 72 companies that name Modal", "; ".join(f"{r['seller']} {r['of_the_72_that_name_modal']}" for r in q))


def advantage():
    Q.advantage("charts/modal-advantage.svg", ME, "Modal", "Close to its customers, clear in much, unique in little")


if __name__ == "__main__":
    timeline(); doors(); stack(); rectangles(); kimi(); ranks(); machine(); revenue(); overlap(); advantage()
