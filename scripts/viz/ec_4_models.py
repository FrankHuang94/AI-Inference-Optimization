"""Pictures for page 5.4: business models."""
import sys
from pathlib import Path
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc, esc
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "calc"))
import token_cost as T  # noqa: E402

# who carries what
S, B, N = ("the seller", "", C.MONEY), ("the customer", "", C.COMPUTE), ("both", "", C.DRAFT)
Z.grid("svg/models-risk.svg", "The more a seller carries, the more it can earn, or lose", "Who bears four risks under each way to charge", "Grid of eight ways to charge and four risks: empty hours, falling token prices, faults at night, age of the chip. By the token the seller bears all four. Chip by the hour: the seller bears empty hours and age, both bear faults. Chip on a contract: the customer bears empty hours and prices, both faults, the seller the age. Machines for one customer: both share empty hours, the seller bears faults and age. Share of savings, license or support, and platform in the customer's cloud: the customer bears nearly all. Fee of a marketplace: the sellers behind it.",
       ["Empty hours", "Falling token prices", "Faults at night", "Age of the chip"],
       [("By the token", "", [S, S, S, S]), ("Chip by the hour", "on demand", [S, B, N, S]), ("Chip on a contract", "for one to five years", [B, B, N, S]), ("Machines for one customer", "with the seller's software", [N, B, S, S]), ("Share of the savings", "", [B, N, B, B]), ("License or support", "", [B, B, N, B]), ("Platform in the customer's cloud", "", [B, B, N, B]), ("Fee of a marketplace", "", [("sellers behind it", "", C.WAIT), N, N, ("sellers behind it", "", C.WAIT)])],
       "Source: price and contract pages named in data/calc/business_models.csv, our reading, December 2026. A host that rents its chips passes the age of the chip on to its cloud.", first=235)

# what one hour of a B200 brings
P = {r["gpu_price_id"]: float(r["usd_per_gpu_hour"]) for r in K.rows("gpu_prices.csv")}; Q = {(r["chip"], r["term"]): float(r["usd_per_chip_hour"]) for r in calc("rent_by_term.csv")}; G = {r["offer"] + "|" + r["seller"]: r for r in calc("support_prices.csv")}
O = [float(r["b200_income_usd_per_hour"]) for r in calc("price_war_offers.csv")]; m = T.middle_seller(); own = sum(T.example().values())
L = [("Support for the free engine (Red Hat)", [(.29, C.NETWORK, "s", "$0.29")]), ("License (NVIDIA AI Enterprise)", [(1.0, C.NETWORK, "s", "$1.00")]), ("Bare chip: for three years, by the hour", [(Q[("B200", "3 years")], C.MONEY, "o", f"${Q[('B200', '3 years')]:.2f}"), (Q[("B200", "by the hour")], C.MONEY, "o", f"${Q[('B200', 'by the hour')]:.2f}")]),
     ("Machine for one customer with software", [(P["cl9-gpu-nb-tf-b200"], C.MONEY, "o", f"${P['cl9-gpu-nb-tf-b200']:.2f}"), (P["cl9-gpu-go-b200"], C.MONEY, "o", f"${P['cl9-gpu-go-b200']:.2f}")]),
     ("Tokens, chip half full", [(m["lowest"] / 2, C.COMPUTE, "D", f"${m['lowest'] / 2:.2f}"), (m["middle"] / 2, C.COMPUTE, "D", f"${m['middle'] / 2:.2f}"), (max(O) / 2, C.COMPUTE, "D", f"${max(O) / 2:.0f}")]), ("Tokens, chip always full", [(m["lowest"], C.COMPUTE, "D", f"${m['lowest']:.2f}"), (m["middle"], C.COMPUTE, "D", f"${m['middle']:.2f}"), (max(O), C.COMPUTE, "D", f"${max(O):.0f}")])]
Z.dots("charts/models-hour.svg", f"What one hour of a B200 brings. It costs its owner about ${own:.2f}", "Dollars, on a scale that multiplies. For tokens: cheapest, middle and dearest of 48 sellers", L,
       "Source: price lists of Red Hat's reseller, NVIDIA and Google; Nebius by press (E); American Compute; prices for DeepSeek V4.1 Flash 1214 at OpenRouter and InferenceX, December 2026; scripts/calc/token_cost.py. List prices, not bills.",
       "Dot chart. " + "; ".join(f"{n}: " + ", ".join(t.lstrip('_') for *_, t in q) for n, q in L) + f". Cost of an owned hour about ${own:.2f}.", left=.365, log=True, ticks=[.3, 1, 3, 10, 30, 100], fmt=lambda v: f"${v:g}")

# margins that accounts show
A = [("License at the customer's site, SiliconFlow, 2025", 82.5, C.GOOD), ("License at the customer's site, Z.ai, 2026", 37.9, C.GOOD), ("Support, Red Hat, year before its sale", 85.2, C.GOOD), ("Chips by the hour, CoreWeave, after wear", 21, C.MONEY), ("Chips by the hour, Nebius, after wear", 41.4, C.MONEY), ("Tokens of its own models, Z.ai, 2026", 24.6, C.COMPUTE), ("Tokens and chips, others' models, SiliconFlow", -119, C.BAD)]
n = len(A); fig, ax = K.figure("A license can keep far more of each dollar than a machine does", "Gross margin in public accounts, in percent of sales. SiliconFlow sells both", h=4.9, left=.42, bottom=.145, top=.83)
for i, (lab, v, c) in enumerate(reversed(A)):
    ax.barh(i, v, height=.58, color=c); ax.text(max(v, 0) + 3, i, f"{v:g}", va="center", fontweight="bold", fontsize=11)
ax.axvline(0, color=C.INK2, lw=1); ax.set_yticks(range(n), [a for a, *_ in reversed(A)]); ax.set_xticks([]); ax.set_xlim(-125, 105); ax.grid(False); [ax.spines[k].set_visible(False) for k in ("bottom", "left")]
K.save(fig, "charts/models-margin.svg", "Source: accounts of the firms, 2019, 2025 and 2026, data/calc/business_models.csv, chain_margins.csv and margin_conflicts.csv, grade A; Red Hat's gross margin was seen in search results only (E). CoreWeave and Nebius: third quarter 2026; a third of Nebius' sales was a one-off, without it about 12 (ours, if it cost nothing). Z.ai: first half. SiliconFlow: 2025.", "A license can keep far more of each dollar than a machine does",
       "Bars: " + "; ".join(f"{a} {v:g}%" for a, v, _ in A) + ".")

# a fee on a falling price
F = calc("market_fee.csv"); Z.columns("charts/models-fee.svg", "A fee is a share of a falling price", "What OpenRouter's 5.5% brings on a million paid tokens, in cents, 2026", [(r["week"].replace(" 2026", ""), float(r["fee_cents"]), C.MONEY) for r in F], "Source: OpenRouter's fee and its average price for a token, our multiplication, data/calc/market_fee.csv, grade B and C.",
          "Columns: " + ", ".join(f"{r['week']} {r['fee_cents']} cents" for r in F) + ".", fmt="{:g}")
