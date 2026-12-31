"""Business case 4.6.6: Fin (Intercom) moved one step to its own machines, Salesforce moved small models out. Every input is published unless marked MODEL.

Fin: bill of one step, F. Reid, interview of 26 February 2026; cost ratios by size of model, study of 10 September 2025 (data/calc/fin_cost_study.csv).
Salesforce: price of Bedrock's Custom Model Import for each minute, AWS price page; price of the machine ml.g6e.xlarge, AWS price list of 29 December 2026; waiting times from the joint post of 14 October 2025.
"""
BILL, RATIO = 250_000, .05                      # dollars a month on GPT-4.1; own cost of Qwen 3 14B, GPT-4.1 = 1
A100, SPEED, HOURS = 1.91, 70_000, 730          # dollars an hour (reserved), tokens a second at full load, hours a month
UNIT, OWN = .05718 * 60, 2.6054                 # Bedrock: one copy for an hour; own machine for an hour
RESERVED = (3, 2)                               # "2-3x cheaper" than on demand, Fin's study
CUT, FASTER, P95 = .40, .44, 7.2                # "up to 40%" lower cost; 44% lower wait; 7.2 seconds on Bedrock, slowest 5%


def fin():
    after = BILL * RATIO; machines = after / (A100 * HOURS); capacity = machines * SPEED * 3600 * HOURS
    return dict(after=after, saving_year=(BILL - after) * 12, machines=machines, capacity=capacity, use={k: BILL / p * 1e6 / capacity for k, p in (("written", 8.0), ("new", 2.0), ("stored", .5))}, full_load=A100 / (SPEED * 3600 / 1e6))


def salesforce():
    return dict(ratio=UNIT / OWN, break_even=OWN / UNIT, even_reserved=[OWN / n / UNIT for n in RESERVED], busy_reserved=[(1 - CUT) * OWN / n / UNIT for n in RESERVED], busy_at_cut=(1 - CUT) * OWN / UNIT, own_wait=P95 / (1 - FASTER), warm_low=UNIT * 5 / 14 / OWN)


if __name__ == "__main__":
    f = fin(); print(f"Fin: about ${f['after']:,.0f} a month after (MODEL: ratio of the study times the bill), saving ${f['saving_year'] / 1e6:.2f}M a year"); print(f"  pays for {f['machines']:.0f} A100 all month; use of their capacity if the old bill was all written, new or stored text: " + ", ".join(f"{100 * v:.0f}% ({k})" for k, v in f["use"].items())); print(f"  a million tokens at full load: ${f['full_load']:.4f}")
    s = salesforce(); print(f"Salesforce: bought hour {s['ratio']:.2f} times the own machine; cheaper only below {100 * s['break_even']:.0f}% of the hours; a cut of 40% fits {100 * s['busy_at_cut']:.0f}% busy; slowest 5% before: {s['own_wait']:.1f} seconds"); print(f"  kept awake by a call every 14 minutes: at least {100 * s['warm_low']:.0f}% of the own machine's price"); print("  against a machine reserved for years: cheaper only below " + " to ".join(f"{100 * v:.0f}%" for v in s["even_reserved"]) + "; 40% cheaper at " + " to ".join(f"{100 * v:.0f}%" for v in s["busy_reserved"]))
