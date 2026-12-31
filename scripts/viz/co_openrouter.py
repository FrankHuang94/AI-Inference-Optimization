"""Pictures for the OpenRouter deep dive. Data: milestones, deals; data/calc/profile_facts.csv, advantage_scores.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import company_kit as Q
import mini_kit as Z
from svgkit import SVG
from timeline import column_timeline

ME = "openrouter"
N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def doors():
    Q.doors("svg/openrouter-doors.svg", "The tokens cost what the seller asks. OpenRouter lives on the fee", "Prices of 31 December 2026", [
        ("Standard", "Every model, with credits bought in advance", "5.5% on top of each purchase", "At least $0.80 by card"),
        ("Business", "Work kept in the EU or the US, rules for the whole company", "8% on top of each purchase", "Token prices as above"),
        ("Own keys", "The seller bills the customer; OpenRouter only passes requests on", "Free up to $25,000 of use a month", "5% of the list price above that"),
        ("Contract", "Invoice, promised service, single sign-on", "By agreement", "The fee can be cut, the token prices cannot")],
        "Source: OpenRouter price page and FAQ, 31 December 2026. Some models are free, with 50 requests a day.")


def money():
    s = SVG(960, 318, "Where the money goes", "A customer buys credits for 100 dollars and pays 105.50. OpenRouter keeps 5.50. The seller receives the price that it has set at OpenRouter for each token used, up to 100 dollars. With own keys the customer pays the seller directly, and OpenRouter takes nothing up to 25,000 dollars a month.")
    s.heading("Of $105.50 the shop keeps $5.50", "A customer who buys credits for $100 by card")
    s.box(28, 96, 210, 76, "Customer", "pays $105.50 in advance", C.INK2, size=15); s.box(375, 96, 210, 76, "OpenRouter", "keeps $5.50", M, size=15); s.box(722, 96, 210, 76, "Seller of the tokens", "gets its price, up to $100", N, size=15)
    s.line(242, 134, 371, 134, C.INK2, 2.4, arrow=True); s.text(306, 124, "$105.50", 13, C.INK, True, "middle"); s.line(589, 134, 718, 134, C.INK2, 2.4, arrow=True); s.text(653, 124, "up to $100", 13, C.INK, True, "middle")
    s.path("M133,176 C133,262 827,262 827,176", C.WAIT, 2, dash="6 5", arrow=True); s.text(480, 262, "with own keys: the customer pays the seller directly, no fee up to $25,000 a month, then 5%", 12.5, C.INK2, anchor="middle")
    s.source("Source: OpenRouter price page, FAQ and rules for sellers, 31 December 2026. A discount that users see comes out of the seller's part."); s.save("svg/openrouter-money.svg")


def stack():
    Q.stack("svg/openrouter-stack.svg", "A thin layer that stands on other people's networks", "Only parts that OpenRouter or a supplier has documented", "More than 15 million users, by its own count; Hugging Face sends its users too",
            [("Private", "own code", N, [("Router", "price, waiting and failures of each seller"), ("Counting and billing", "each request, each cent"), ("Test bench", "bait and fingerprints for every offer")]),
             ("Open source", "anyone can use it", C.INK2, [("Kits for programmers", "Apache 2.0; one plugs into Vercel's kit")]),
             ("Rented", "paid to others", M, [("Cloudflare", "carries the interface"), ("Vercel", "carries the web pages"), ("Stripe", "cards and tax; the owner since November"), ("Search firms", "web search for models")])],
            "Source: OpenRouter documentation and posts, 2026. Cloudflare and Vercel sell gateways of their own.", "Private: router, counting and billing, test bench. Open source: kits for programmers. Rented: Cloudflare, Vercel, Stripe, web search.")


def rule():
    q = Z.facts(ME, "rule"); fig, axs = K.plt.subplots(1, 4, figsize=(9.6, 3.7)); H = 3.7; fig.subplots_adjust(top=.62, bottom=.16, left=.03, right=.98, wspace=.25); alt = []
    fig.text(.03, 1 - .32 / H, "The new rule: sooner and safer, and 6% dearer", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / H, "The same week of requests, half under the old rule for choosing a seller, half under the new one", fontsize=10.5, color=C.INK2, va="center")
    show = {"first word (typical)": ("First word, typical", lambda v: f"{v / 1000:.2f} s"), "first word (slowest 5%)": ("First word, slowest 5%", lambda v: f"{v / 1000:.1f} s"), "refused at least once": ("Refused at least once", lambda v: f"{v:g}%"), "cost of a request": ("Cost of a request", lambda v: f"{v:g}")}
    for ax, r in zip(axs, q):
        a, b = (float(x) for x in r["value"].split(";")); t, f = show[r["label"]]; worse = b > a
        ax.bar([0, 1], [a, b], width=.58, color=[C.WAIT, M if worse else G]); ax.set_title(t, loc="left", fontsize=10.8, fontweight="bold"); alt.append(f"{t}: {f(a)} old, {f(b)} new")
        for i, v in enumerate((a, b)):
            ax.text(i, v + max(a, b) * .03, f(v), ha="center", fontweight="bold", fontsize=10.5)
        ax.set_xticks([0, 1], ["old", "new"]); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.set_ylim(0, max(a, b) * 1.2); ax.set_xlim(-.6, 1.6)
    K.save(fig, "charts/openrouter-rule.svg", "Source: OpenRouter, 28 October 2026, grade C. One week, 24 million requests with 103 billion input tokens, open models. Cost: old rule = 100.", "Old and new rule for choosing a seller", "; ".join(alt))


def growth():
    q = {r["label"]: float(r["value"]) for r in Z.facts(ME, "growth")}
    Z.bars("charts/openrouter-growth.svg", "Fifty-two times the tokens, eight times the money", "Change from the first full week of January to the last of November 2026. 1 = no change", [("Paid tokens", q["paid tokens"], N, "52 times"), ("Money spent on them", q["paid spending"], M, "8.4 times"), ("Average price of a token", q["price of a token"], C.WAIT, "0.16 times, or 84% less")],
           "Source: OpenRouter, State of AI, December 2026, grade C. OpenRouter earns a share of the money, not of the tokens.", "Paid tokens 52 times, spending 8.4 times, price of a token 0.16 times.", left=.25, xmax=56)


def sellers():
    q = Z.facts(ME, "sellers"); col = (G, C.TINT[G], B, C.WAIT); parts = [(r["label"], int(r["value"]), c) for r, c in zip(q, col)]; tot = sum(v for _, v, _ in parts)
    Z.share("charts/openrouter-sellers.svg", f"{parts[0][1]} of {tot} sellers say that they store no prompts", "What the sellers on OpenRouter's list state about the text that customers send", [("Sellers", parts)],
            "Source: OpenRouter's list of sellers, 31 December 2026, our count. These are the sellers' own statements. One of them, Modal, has passed the audit that OpenRouter introduced in December.", "; ".join(f"{n}: {v}" for n, v, _ in parts), left=.1, h=2.75)


def advantage():
    Q.advantage("charts/openrouter-advantage.svg", ME, "OpenRouter", "Good marks for its owner and its neutrality, few for technology")


def timeline():
    column_timeline("svg/openrouter-timeline.svg", "From an add-on for the browser to a part of Stripe", "Blue: product. Orange: money and fees. Violet: a partner or an owner. Red: trouble.", "Timeline of OpenRouter from March 2023 to December 2026.", TIMELINE,
                    "Source: data/milestones.csv, data/funding.csv and data/deals.csv; git history, company posts, Stripe, 2023 to 2026.")


TIMELINE = [("or9-ms-windowai23", "First code of Window AI, an add-on for the browser", N), ("or9-ms-openrouter23", "OpenRouter appears in that code", N), ("h-mixtral23", "Mixtral: eight sellers of one model within a week", M), ("rt8-fund-openrouter-seed", "Seed round, $12.5M", M), ("rt8-ms-orfee25", "Fee set at 5.5% of each purchase", M),
            ("or9-ms-exacto25", "Picks sellers by broken orders to tools", N), ("h-agentcross26", "Agents send more tokens than people", N), ("or9-ms-outage26", "Down for 38 minutes, two days later for 35 more", B), ("fund_openrouter_2026-05-28_33", "Series B, $113M at $1.3B", M), ("rt8-ms-orrouting26", "New rule: price, speed and failures count together", N),
            ("rt8-ms-stripeclose26", "Stripe completes the purchase", X), ("rt8-ms-hfor26", "Hugging Face hands over its routing", X), ("di8-ms-or-offboard", "Three sellers dropped after thefts of text", B), ("di8-ms-or-canary", "Bait for every seller", N), ("or9-ms-tiers26", "Four levels of trust", N)]

if __name__ == "__main__":
    doors(); money(); stack(); rule(); growth(); sellers()
    if TIMELINE:
        timeline(); advantage()
