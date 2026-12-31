"""A sketch of page 5.3: where a customer's dollar goes at a host that rents its chips. A chain of averages of different firms and dates, not the books of one deal.

    python scripts/calc/one_dollar.py       # prints the cents and writes data/calc/one_dollar_model.csv

Steps, each with a low, a middle and a high value (sources in data/calc/one_dollar.csv):
    rent       share of the customer's dollar that the host hands on for chips: 40 to 70 cents, middle 50 (estimates only, grade E)
    cloud      what the cloud does with a dollar of sales: wear of chips and network 46, buildings 19, power 6, own operating income 5.7, interest 23 on top (CoreWeave, third quarter of 2026, grade A)
    hardware   NVIDIA's part of the hardware that wears out: 63 to 90 cents of a dollar, middle 75 (weak, grade E)
    maker      what NVIDIA keeps as operating income, 66.9, and what it spends on what it sells, 25.2 (grade A)
    parts      memory 45 and chip with packaging 31 of the cost of a B200 module (grade E); operating income of SK hynix 79.7, of TSMC 58.7 (grade A)
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "data/calc"
RENT, NV = (.40, .50, .70), (.63, .75, .90)
WEAR, HALLS, POWER, OWN, INTEREST = .46, .19, .06, .057, .23


def dollar(rent, nv):
    chips = rent * WEAR * nv
    return {"Host, before staff, network and empty hours": 1 - rent, "Lenders of the cloud": rent * INTEREST, "NVIDIA, operating income": chips * .669, "Buildings": rent * HALLS, "Power": rent * POWER, "Cloud, before interest": rent * OWN,
            "Memory makers, operating income": chips * .252 * .45 * .797, "TSMC, operating income": chips * .252 * .31 * .587}


if __name__ == "__main__":
    low, mid, high = (dollar(r, n) for r, n in zip(RENT, NV)); out = []
    for k in mid:
        v = sorted((low[k], high[k])); out.append(dict(who=k, cents_middle=round(100 * mid[k], 1), cents_low=round(100 * v[0], 1), cents_high=round(100 * v[1], 1)))
    with (ROOT / "one_dollar_model.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, out[0], lineterminator="\n"); w.writeheader(); w.writerows(out)
    [print(r) for r in out]
