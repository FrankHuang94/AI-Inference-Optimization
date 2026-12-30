"""Case 2.19.6: what does a cache save on real coding sessions, and why do studies report different hit rates?

data/calc/agent_traffic.json holds our counts from two public traces: TraceLab v0.0.2 (University of Washington, CC BY 4.0,
huggingface.co/datasets/UW-SyFI/TraceLab) and AgentX v1.0 (SemiAnalysis, Apache 2.0). Prices are list prices from data/prices.csv.
Main sums: every call at the price of one model for $2.00 a million tokens. Second sum: every call at today's list price of the model that it used.
"5 minutes" and the other lifetimes are a replay with one rule: after a longer pause everything is read again, otherwise only the growth is new.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
J = json.loads((ROOT / "data/calc/agent_traffic.json").read_text())
ALL = J["tracelab"]["all"]
I, P, O = ALL["I"], ALL["P"], ALL["O"]                       # tokens read, of these from the cache, and written
PRICES = {r["price_id"]: r for r in csv.DictReader((ROOT / "data/prices.csv").open())}
R = PRICES["w-pr-an-03"]      # Claude Sonnet 5.6; GPT-6.2 Sol has the same prices
NEW, CACHED, OUT = (float(R[k]) for k in ("input_usd_per_mtok", "cached_input_usd_per_mtok", "output_usd_per_mtok"))
STORE, STORE_HOUR = 1.25 * NEW, 2 * NEW                       # price of new text that is kept: 5 minutes, one hour
NAMES = {"1 minute": "1 minute", "5 minutes": "5 minutes", "observed": "Cache hits as recorded", "30 minutes": "30 minutes", "1 hour": "1 hour, dearer to store", "never expires": "Forever"}


OWN = {"claude-opus-4-8": ("e06-pr-opus48", 1.25), "claude-opus-4-7": ("e06-pr-opus47", 1.25), "claude-opus-4-6": ("e06-pr-opus46", 1.25), "claude-fable-5": ("e06-pr-fable5", 1.25), "claude-sonnet-4-6": ("e06-pr-sonnet46", 1.25), "claude-sonnet-5": ("e06-pr-sonnet5", 1.25),
       "claude-haiku-4-5-20251001": ("w-pr-an-07", 1.25), "gpt-5.6-sol": ("e05-pr-oa-56sol", 1.25), "gpt-5.5": ("e06-pr-gpt55", 1), "gpt-5.4": ("e06-pr-gpt54", 1), "gpt-5.3-codex": ("e06-pr-gpt53c", 1)}      # price row; what new text costs when it is stored, as a multiple of the input price
OTHER = "gpt-5.3-codex"                                      # stands in for 19 small models with 3% of the tokens


def own_prices(models=None):
    """Dollars at the list price of the model that each call used: without a cache, then new, cached and written text. Surcharges for long prompts are left out."""
    none, new, old, out = 0, 0, 0, 0
    for m, t in (models or J["by_model"]).items():
        i, w = OWN.get(m, OWN[OTHER]); r = PRICES[i]; a, c, o = (float(r[k]) / 1e6 for k in ("input_usd_per_mtok", "cached_input_usd_per_mtok", "output_usd_per_mtok"))
        none += t["I"] * a + t["O"] * o; new += (t["I"] - t["P"]) * a * w; old += t["P"] * c; out += t["O"] * o
    return none, (new, old, out)


def bill(new, cached_price=CACHED, store=STORE):
    return new * store / 1e6, (I - new) * cached_price / 1e6, O * OUT / 1e6


def policy(name):
    return sum(bill(J["policy"][name], store=STORE_HOUR if name == "1 hour" else STORE))


NONE = (I * NEW + O * OUT) / 1e6
LONG = J["after_long_pause"]

if __name__ == "__main__":
    print(f"{J['tracelab']['sessions']:,} sessions; read {I / 1e9:.1f} billion, written {O / 1e6:.0f} million, {I / O:.0f} to 1; from the cache {P / I:.1%}")
    print(f"no cache ${NONE:,.0f}")
    for k in NAMES:
        t = policy(k); print(f"{NAMES[k]}: reuse {1 - J['policy'][k] / I:.1%}, ${t:,.0f}, {NONE / t:.1f} times less")
    n, b = own_prices(); print(f"at the price of the model used: no cache ${n:,.0f}, with it ${sum(b):,.0f}, {n / sum(b):.1f} times less; new, cached, written", [f"{x / sum(b):.0%}" for x in b], f"| models with an own price row cover {sum(v['I'] for k, v in J['by_model'].items() if k in OWN) / I:.0%}")
    e = J["example"]["steps"]; n, b = own_prices({J["example"]["model"]: dict(I=sum(s[0] for s in e), P=sum(s[1] for s in e), O=sum(s[3] for s in e))}); print(f"the short session at its own price: ${n:.2f} and ${sum(b):.2f}")
    for s, c in (("a tenth", .1), ("a twentieth", .05), ("a fortieth", .025)):
        b = bill(J["policy"]["observed"], NEW * c); print("cached text at", s, [f"{x / sum(b):.0%}" for x in b])
    print(f"calls after more than 5 minutes: {LONG['calls'] / ALL['calls']:.1%} of calls, {(LONG['I'] - LONG['P']) / (I - P):.0%} of new tokens")
    q = J["session_cost"]; print("middle session", round(q["none"]["p50"], 2), round(q["obs"]["p50"], 2), "ratio", round(J["ratio_none_obs"]["p50"] if "ratio_none_obs" in J else q["ratio_none_obs"]["p50"], 1))
    t = J["timer_session"]; print("timer session", {k: round(v, 3) if isinstance(v, float) else v for k, v in t.items()})
    print("rates", {k: round(v, 3) for k, v in J["tracelab"]["rates"].items()})
