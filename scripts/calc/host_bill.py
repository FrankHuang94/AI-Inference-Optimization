"""What the same work costs at Baseten, Fireworks and Together, for every open model that all three sell on one day.

    python scripts/calc/host_bill.py       # prints the table and writes data/calc/host_bill.csv and data/calc/host_customers.csv

1. An agent's call: 94,000 tokens in, 91% of them cached, 1,000 out (OpenRouter's State of AI, December 2026; the same call as on page 4.1).
   A chat question: 1,000 tokens in, nothing cached, 300 out (round numbers near the public chat traces in data/workloads.csv).
   List prices of 29 and 30 December 2026, data/prices.csv, standard tier. Large customers pay less; how much is not public.
2. Customers in common: companies that name one, two or three of the hosts in their legal list of suppliers, by the Third Party Index
   (lists for each host, read on 31 December 2026). Only counts are stored. The lists do not say for which work, or how much.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "data"
CALLS = {"agent": (94000, .91, 1000), "chat": (1000, 0, 300)}
MODELS = [("DeepSeek V4.1 Flash 1214",) * 3, ("DeepSeek V4.1 Flash 1017",) * 3, ("DeepSeek V4.1 Flash",) * 3, ("GLM-5.3", "GLM 5.3", "GLM-5.3"), ("GLM-5.3-Flash", "GLM 5.3 Flash", "GLM-5.3-Flash"),
          ("Kimi K3.1 Pro",) * 3, ("Kimi K3",) * 3, ("Muse Spark Open", "Muse Spark Open", "Muse Spark Open 816B A42B")]
HOSTS = ("Baseten", "Fireworks AI", "Together AI")
NAMED = {"Baseten": 94, "Fireworks AI": 85, "Together AI": 28}                                         # companies in each list
PAIRS = [("Baseten", "Fireworks AI", 33), ("Baseten", "Together AI", 15), ("Fireworks AI", "Together AI", 11)]
SPLIT = {"one of the three": 113, "two of the three": 35, "all three": 8}


def price(host, model):
    with (ROOT / "prices.csv").open(newline="", encoding="utf-8") as f:
        q = [r for r in csv.DictReader(f) if r["provider"] == host and r["model"] in (model, model + " (Standard)") and "2026-12-29" <= r["date"] <= "2026-12-31"]
    if len(q) != 1:
        raise SystemExit(f"{host}, {model}: {len(q)} prices")
    return float(q[0]["input_usd_per_mtok"]), float(q[0]["cached_input_usd_per_mtok"]), float(q[0]["output_usd_per_mtok"])


def cents(p, call):
    n, hit, out = CALLS[call]
    return 100 * (n * (1 - hit) * p[0] + n * hit * p[1] + out * p[2]) / 1e6


def table():
    out = []
    for names in MODELS:
        p = {h: price(h, m) for h, m in zip(HOSTS, names)}
        for c in CALLS:
            v = {h: cents(p[h], c) for h in HOSTS}; low = min(v.values())
            out.append(dict(model=names[0], call=c, **{h.split()[0].lower() + "_cents": round(v[h], 4) for h in HOSTS}, dearest_to_cheapest=round(max(v.values()) / low, 2), cheapest="; ".join(h for h in HOSTS if v[h] < low * 1.0001)))
    return out


def customers():
    assert sum(SPLIT.values()) + SPLIT["two of the three"] + 2 * SPLIT["all three"] == sum(NAMED.values()), "the lists do not add up"
    assert sum(n for *_, n in PAIRS) == SPLIT["two of the three"] + 3 * SPLIT["all three"]
    t = [dict(group=f"names {h}", companies=n) for h, n in NAMED.items()] + [dict(group=f"names {k}", companies=n) for k, n in SPLIT.items()] + [dict(group=f"names {a} and {b}", companies=n) for a, b, n in PAIRS]
    return [r | dict(source_url="https://thirdpartyindex.com/vendors/baseten", as_of="2026-12-31", evidence="B") for r in t]


if __name__ == "__main__":
    for name, t in (("host_bill", table()), ("host_customers", customers())):
        with (ROOT / "calc" / f"{name}.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, t[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(t)
        print(f"\n{name}"); [print("  ", " | ".join(str(v) for v in r.values())) for r in t]
