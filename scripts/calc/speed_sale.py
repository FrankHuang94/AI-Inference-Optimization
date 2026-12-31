"""What a saving on chips is worth to a small and to a large customer. A worked example with round numbers for business case 4.6.3, no measurement.

    python scripts/calc/speed_sale.py

A tool saves 30% of the machine time. The customer passes a third of the saving on to the seller, which is generous. The seller must send an engineer for four weeks to
each customer, at $300,000 a year for salary and everything else. The large customer can hire a team of six for the same work instead.
"""
SAVING, SHARE, ENGINEER, WEEKS, TEAM = .30, 1 / 3, 300_000, 4, 6


def customer(bill_a_month):
    saved = bill_a_month * 12 * SAVING; fee = saved * SHARE; setup = ENGINEER * WEEKS / 52
    return dict(bill_a_year=bill_a_month * 12, saved_a_year=saved, fee_a_year=fee, setup=setup, months_to_earn_the_setup=round(12 * setup / fee, 1), own_team_a_year=TEAM * ENGINEER, own_team_is_cheaper=TEAM * ENGINEER < fee)


if __name__ == "__main__":
    for name, bill in (("small", 10_000), ("middle", 200_000), ("large", 5_000_000)):
        r = customer(bill); print(f"{name:7}" + "  ".join(f"{k} {v:,.0f}" if not isinstance(v, bool) else f"{k} {v}" for k, v in r.items()))
