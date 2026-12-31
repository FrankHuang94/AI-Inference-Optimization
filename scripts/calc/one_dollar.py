"""A sketch of page 5.3: where a customer's dollar goes at a host that rents its chips. A chain of averages of different firms and dates, not the books of one deal.

    python scripts/calc/one_dollar.py       # prints the cents and writes data/calc/one_dollar_model.csv

Steps, each with a low, a middle and a high value (sources in data/calc/one_dollar.csv):
    rent       direct costs of the host, all counted as rent of chips: 40 to 70 cents of the customer's dollar, middle 50 (outside estimates only, grade E). Hosts with published figures lie outside: Cerebras' cloud 76, SiliconFlow 219
    cloud      what the cloud does with a dollar of sales: wear of chips and network 46, buildings 19, power 6, own operating income 5.7, the rest is other costs (CoreWeave, third quarter of 2026, grade A)
    hardware   NVIDIA's part of the hardware that wears out: 63 to 90 cents of a dollar, middle 75 (a guess, grade E)
    maker      what NVIDIA keeps as operating income, 66.9, and what it spends on what it sells, 25.2 (grade A)
    parts      memory 45 and chip with packaging 31 of the cost of a B200 module (grade E); operating income of SK hynix 79.7, of TSMC 58.7 (grade A)
The pieces add up to the whole dollar. The interest of the cloud, 23 cents of each dollar that it takes in, does not come out of it: the cloud earns only 5.7 to pay it with.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "data/calc"
RENT, NV = (.40, .50, .70), (.63, .75, .90)
WEAR, HALLS, POWER, OWN, INTEREST = .46, .19, .06, .057, .23
OWED = "Interest that the cloud owes"


def dollar(rent, nv):
    wear, chips = rent * WEAR, rent * WEAR * nv; d = {"Host, before research and sales": 1 - rent, "NVIDIA, operating income": chips * .669, "Buildings": rent * HALLS, "Power": rent * POWER, "Cloud, before interest": rent * OWN, "Memory makers, operating income": chips * .252 * .45 * .797, "TSMC, operating income": chips * .252 * .31 * .587}
    d["Other costs of the cloud"] = rent * (1 - WEAR - HALLS - POWER - OWN); d["Other hardware, and costs of NVIDIA and its suppliers"] = wear - sum(d[k] for k in ("NVIDIA, operating income", "Memory makers, operating income", "TSMC, operating income"))
    return d


def newest_rack(rent=RENT[1]):
    """The same dollar with the parts of a Vera Rubin rack: memory 26% of its price, NVIDIA's chips about half (Morgan Stanley, relayed, grade E). Returns the operating income of NVIDIA from its chips alone,
    of NVIDIA with the same 12 points for network chips and processors that the middle case adds in the older rack, and of the makers of memory."""
    return rent * WEAR * .50 * .669, rent * WEAR * (.50 + NV[1] - NV[0]) * .669, rent * WEAR * .26 * .797


def owed(rent):
    return rent * INTEREST


if __name__ == "__main__":
    low, mid, high = (dollar(r, n) for r, n in zip(RENT, NV)); out = []; assert abs(sum(mid.values()) - 1) < 1e-9
    for k in sorted(mid, key=lambda k: -mid[k]):
        v = sorted((low[k], high[k])); out.append(dict(who=k, cents_middle=round(100 * mid[k], 1), cents_low=round(100 * v[0], 1), cents_high=round(100 * v[1], 1)))
    out.append(dict(who=OWED, cents_middle=round(100 * owed(RENT[1]), 1), cents_low=round(100 * owed(RENT[0]), 1), cents_high=round(100 * owed(RENT[2]), 1)))
    with (ROOT / "one_dollar_model.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, out[0], lineterminator="\n"); w.writeheader(); w.writerows(out)
    [print(r) for r in out]; print("newest rack: NVIDIA %.1f from its chips, %.1f with the rest, memory %.1f cents" % tuple(100 * x for x in newest_rack()))
