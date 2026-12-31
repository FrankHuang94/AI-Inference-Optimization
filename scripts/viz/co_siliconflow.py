"""Pictures for the SiliconFlow deep dive. Data: milestones, funding; data/calc/profile_facts.csv, advantage_scores.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import company_kit as Q
import mini_kit as Z
from timeline import column_timeline

ME = "siliconflow"
N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def doors():
    Q.doors("svg/siliconflow-doors.svg", "Four ways to buy, from tokens to software", "Prices of 31 December 2026", [
        ("Shared tokens", "One copy of an open model for all", "By the token", "DeepSeek V4.1 Flash 1214: $0.30 for a million written tokens abroad"),
        ("Reserved machines", "A group of machines for one customer", "By the month", "386,100 to 772,200 yuan a group, about $58,000 to $116,000"),
        ("Installed software", "The engine in the customer's own center", "License and service", "1.3 million yuan a customer on average in 2025"),
        ("TokenPlus", "A gateway to several sellers, new since autumn 2026", "By the token", "Shows the offers side by side")],
        "Source: SiliconFlow price pages, 31 December 2026; prospectus, June 2026.")


def revenue():
    q = Z.facts(ME, "revenue_2025")
    Z.bars("charts/siliconflow-revenue.svg", "In 2025 the cloud overtook installed software, 53% against 47%", "Million yuan, 2025, audited", [(r["label"][0].upper() + r["label"][1:], float(r["value"]), G if "software" in r["label"] else M, f"{float(r['value']):.1f}") for r in q],
           "Source: draft prospectus of 30 June 2026, grade A. Whole revenue: 55.3 million yuan, about $7.7 million. Orange: the cloud, tokens and reserved machines.", "; ".join(f"{r['label']} {float(r['value']):.1f}" for r in q), left=.32)


def stack():
    Q.stack("svg/siliconflow-stack.svg", "A closed engine on many kinds of rented chips", "Only parts that the company or a partner has documented", "Customers: phone companies, toy and car makers, 716,000 paying users of tokens in 2025",
            [("Private", "own code", N, [("SiliconLLM", "engine, with versions for Ascend chips and for split serving"), ("Planner", "spreads work over chips of many makers"), ("TokenPlus", "gateway to other sellers")]),
             ("Open source", "anyone can use it", C.INK2, [("OneDiff, BizyAir", "picture models; no longer cared for"), ("Mooncake", "store for notes, by Moonshot; used in a test")]),
             ("Rented", "paid to others", M, [("NVIDIA", "H100, H200"), ("Huawei Ascend", "supplier and shareholder"), ("Moore Threads, MetaX", "Chinese chips"), ("Alibaba", "supplier and shareholder")])],
            "Source: draft prospectus of 30 June 2026; company posts, 2024 to 2026.", "Private: SiliconLLM, planner, TokenPlus. Open source: OneDiff, BizyAir, Mooncake. Rented: NVIDIA, Huawei Ascend, Moore Threads, MetaX, Alibaba.")


def ascend():
    q = Z.facts(ME, "ascend"); H = 3.9; fig, axs = K.plt.subplots(1, 2, figsize=(9.6, H)); fig.subplots_adjust(top=.68, bottom=.2, left=.05, right=.98, wspace=.12); alt = []
    fig.text(.03, 1 - .32 / H, "Three times the speed for the user costs more than three times the rent", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / H, "One Ascend 910C chip that writes answers of DeepSeek R1, by the speed that each user gets", fontsize=10.5, color=C.INK2, va="center")
    for ax, t in zip(axs, ("Tokens a second from one chip", "Rent for a million written tokens, yuan")):
        ax.set_title(t, loc="left", fontsize=11, fontweight="bold"); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.set_xticks(range(len(q)), [f"{float(r['label']):.0f} tokens\na second" for r in q])
    for i, r in enumerate(q):
        w, lo, hi = r["value"].split(";"); w, lo, hi = float(w), float(lo), float(hi); axs[0].bar(i, w, width=.55, color=N); axs[0].text(i, w + 50, f"{w:,.0f}", ha="center", fontweight="bold"); axs[1].bar(i, hi, width=.55, color=M); axs[1].text(i, hi + .14, f"{lo:g} to {hi:g}", ha="center", fontweight="bold"); alt.append(f"{float(r['label']):.0f} tokens a second for each user: {w:,.0f} tokens a second from the chip, {lo:g} to {hi:g} yuan")
    axs[0].set_ylim(0, 2350); axs[1].set_ylim(0, 6.4)
    K.save(fig, "charts/siliconflow-ascend.svg", "Source: Huawei and SiliconFlow, arXiv 2506.12708, June 2025, grade B: 8-bit weights, 4,096 tokens read, 256 written. Rent of October and December 2026: 8.9 to 10.3 yuan a chip-hour (Shanghai Metals Market, grade E). Our division, for a chip that is never idle.", "Work and rent of one Ascend chip by speed for each user", "; ".join(alt))


def computing():
    q = Z.facts(ME, "computing_2025"); tot = sum(float(r["value"]) for r in q); col = (G, M, C.WAIT)
    Z.share("charts/siliconflow-computing.svg", f"Of {tot:.0f} million yuan of computing a third was given away", "What the computing bought in 2025 was used for, million yuan. Revenue of the year: 55", [("2025", [(r["label"], round(float(r["value"])), c) for r, c in zip(q, col)])],
            "Source: draft prospectus of 30 June 2026, grade A; the three parts stand in different places of the accounts, the sum is ours.", "; ".join(f"{r['label']}: {float(r['value']):.0f} million yuan" for r in q), left=.08, h=2.75)


def margins():
    q = Z.facts(ME, "margin"); H = 4.0; fig, ax = K.figure("Software keeps 82 of 100 yuan. Computing costs more than twice what it brings", "What is left of 100 yuan of sales after the direct costs", h=H, left=.04, right=.97, top=.78, bottom=.2); alt = []
    for i, r in enumerate(q):
        a, b = (float(x) for x in r["value"].split(";"))
        for x, v, c in ((i - .19, a, None), (i + .19, b, 1)):
            col = G if v > 0 else B; ax.bar(x, v, width=.34, color=col if c else C.TINT[col], edgecolor=col, lw=1); ax.text(x, v + (8 if v > 0 else -8), f"{v:g}", ha="center", va="bottom" if v > 0 else "top", fontweight="bold" if c else "normal")
        alt.append(f"{r['label']}: {a:g} in 2024, {b:g} in 2025")
    ax.axhline(0, color=C.INK, lw=1.2); ax.set_xticks(range(len(q)), [r["label"] for r in q]); ax.set_yticks([]); ax.set_ylim(-325, 140); ax.grid(False); [ax.spines[k].set_visible(False) for k in ("left", "bottom")]
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, fc=C.TINT[C.INK], ec=C.INK2, label="2024 (pale)"), K.plt.Rectangle((0, 0), 1, 1, fc=C.INK2, ec=C.INK2, label="2025")], loc="upper right", bbox_to_anchor=(.98, .845), ncols=2, fontsize=10)
    K.save(fig, "charts/siliconflow-margins.svg", "Source: draft prospectus of 30 June 2026, audited by PwC, grade A.", "Gross margin of SiliconFlow by business", "; ".join(alt))


def caict():
    rows = []
    for r in Z.facts(ME, "caict"):
        sp, pl, ok, po = r["value"].split(";"); a, n = (int(x) for x in pl.split(" of ")); c = lambda x, y: G if x == 1 else B if x >= y - 1 and y > 3 or x == y else None; k = int(po.replace("shared ", "").split(" of ")[0]); m = int(po.split(" of ")[1])
        rows.append((r["label"], "", [(f"{float(sp):.0f} tokens a second", f"place {pl}", c(a, n)), (f"{ok}% of calls worked", ("shared place " + po[7:]) if "shared" in po else f"place {po}", G if k <= 2 and "shared" in po else c(k, m))]))
    Z.grid("svg/siliconflow-caict.svg", "A state institute's test: level with the best on one model, last with another", "Short questions to all sellers of the same model, August 2026", "; ".join(f"{a}: {x[0][0]}, {x[0][1]}; {x[1][0]}, {x[1][1]}" for a, _, x in rows), ("Speed", "Reliability"), rows,
           "Source: CAICT, Token service performance monitoring report, 23 October 2026, grade A. Number format and chips of the sellers are not stated.", legend=[(G, "first or shared first two"), (B, "last or next to last"), (C.PANEL, "between")], first=200)


def advantage():
    Q.advantage("charts/siliconflow-advantage.svg", ME, "SiliconFlow", "Good with the chips of others, weak where rivals compete on price")


def timeline():
    column_timeline("svg/siliconflow-timeline.svg", "Two companies, one team", "Blue: product. Orange: money. Violet: partner or owner. Red: trouble.", "Timeline of SiliconFlow and its predecessor from 2017 to December 2026.", TIMELINE,
                    "Source: data/milestones.csv and data/funding.csv; prospectus, company posts and press, 2017 to 2026.")


TIMELINE = [("sf9-ms-oneflow17", "OneFlow, a program for training large models", N), ("h8-deal-lightyear-oneflow23", "A co-founder of Meituan takes the team into an AI lab", X), ("sf9-ms-founded23", "The team starts again as SiliconFlow", X), ("sf9-ms-tokens24", "Sells tokens as well as software", N), ("di8-fund-sf-prea", "Series Pre-A, $10.5M", M),
            ("sf9-ms-r1ascend25", "DeepSeek R1 on Huawei's chips", N), ("sf9-ms-overload25", "Too many users: 30 requests an hour each", B), ("c210-ms-cm384-25", "Paper with Huawei on 384 linked chips", N), ("sf9-ms-abroad25", "Opens a service abroad", N), ("di8-fund-sf-b", "Series B, $76.5M at $738M", M),
            ("di8-ms-sf-prospectus", "Files for the stock exchange in Hong Kong", M), ("sf9-ms-sf-contract26", "Leases computing for 60 months, 3.5 billion yuan", M), ("fund_siliconflow_2026-09-22_37", "State funds and China Mobile's fund join", X), ("sf9-ms-sf-attack26", "Tells of an attack; keys are replaced", B)]

if __name__ == "__main__":
    doors(); revenue(); stack(); ascend(); computing(); margins(); caict()
    if TIMELINE:
        timeline(); advantage()
