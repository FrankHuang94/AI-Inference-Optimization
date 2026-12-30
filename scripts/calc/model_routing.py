"""Sums on card 2.12, from list prices in data/prices.csv (29 December 2026) and published shares.

One request is 1,000 tokens in and 400 out. The agent session has the shape of card 2.3: 26 steps, 20,000 tokens at the start, 1,800 more
at each step, and 250 written. Prices for writing to a cache are in the unit notes of the price rows (5-minute cache).
"""
import csv
from pathlib import Path

P = {r["price_id"]: r for r in csv.DictReader((Path(__file__).parents[2] / "data/prices.csv").read_text(encoding="utf-8").splitlines())}


def model(pid, write):
    r = P[pid]
    return dict(new=float(r["input_usd_per_mtok"]), cached=float(r["cached_input_usd_per_mtok"]), write=write, out=float(r["output_usd_per_mtok"]))


OPUS, SONNET, HAIKU = model("w-pr-an-02", 5.0), model("w-pr-an-03", 2.5), model("w-pr-an-04", .125)
IN, OUT, START, GROW, WRITTEN, STEPS = 1000, 400, 20_000, 1800, 250, 26


def one(m):
    """Dollars for a thousand single requests."""
    return (IN * m["new"] + OUT * m["out"]) / 1000


def checker(m):
    """Dollars for a thousand checks: the model reads question and answer and writes ten tokens."""
    return ((IN + OUT) * m["new"] + 10 * m["out"]) / 1000


def router(large, small, share):
    return share * one(small) + (1 - share) * one(large)


def cascade(large, small, passed_on, check=0.0):
    return one(small) + check + passed_on * one(large)


def break_even(large, small, check=0.0):
    """The share of answers passed on at which a cascade costs as much as always using the large model."""
    return 1 - (one(small) + check) / one(large)


def session(plan, survive=True):
    """Dollars for one agent session. plan: the model at each step. survive=False: a model's cache is gone when the session returns to it."""
    seen, total, last = {}, 0.0, None
    for t, m in enumerate(plan):
        n, k = START + GROW * t, id(m)
        had = seen.get(k, 0) if survive or last in (None, k) else 0
        total += (had * m["cached"] + (n - had) * m["write"] + WRITTEN * m["out"]) / 1e6
        seen[k], last = n, k
    return total


def plans(large=OPUS, small=HAIKU):
    L, S, n = large, small, STEPS
    swap = [L if t % 2 == 0 else S for t in range(n)]
    return {"large": session([L] * n), "small": session([S] * n), "hand over": session([L] * 6 + [S] * (n - 6)), "swap": session(swap), "swap, cache lost": session(swap, False), "one step": session([L] * 13 + [S] + [L] * 12), "one step, cache lost": session([L] * 13 + [S] + [L] * 12, False)}


def mix(share_large, large=24.7, small=.24):
    """RouteLLM's prices for GPT-4 and Mixtral, dollars for a million tokens."""
    return share_large * large + (1 - share_large) * small


if __name__ == "__main__":
    for a, b, n in ((OPUS, HAIKU, "Opus 5.6 with Haiku 5.5"), (OPUS, SONNET, "Opus 5.6 with Sonnet 5.6")):
        print(f"{n}: large ${one(a):.2f}, small ${one(b):.2f} for 1,000 requests; router at 70% ${router(a, b, .7):.2f}; cascade at 30% ${cascade(a, b, .3):.2f}")
        print(f"   break-even {break_even(a, b):.1%} with a free check, {break_even(a, b, checker(a)):.1%} if the large model checks")
        z = plans(a, b)
        print("   session: " + ", ".join(f"{k} ${v:.3f} ({v / z['large'] - 1:+.0%})" for k, v in z.items()))
    print(f"RouteLLM: router ${mix(.134):.2f} ({1 - mix(.134) / 24.7:.1%} lower), coin toss ${mix(.4903):.2f} ({1 - mix(.4903) / 24.7:.1%} lower)")
