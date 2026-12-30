"""Sums on card 2.11: what share of the input a fleet finds in its caches, with blind and with cache-aware routing.

The case is Golubev's test of June 2026: 8 servers, 150 shared openings of 2,048 tokens, 128 new tokens, 9,000 requests.
A tiny simulation keeps the most recently used openings on each server. How many fit is NOT published; 19 is our fit.
"""
import random
from collections import OrderedDict

SERVERS, GROUPS, SHARED, NEW, REQUESTS, ROOM = 8, 150, 2048, 128, 9000, 19
SHARE = SHARED / (SHARED + NEW)


def hits(servers=SERVERS, room=ROOM, sticky=False, seed=1):
    """Share of all input tokens that were found in a cache."""
    order = [g for g in range(GROUPS) for _ in range(REQUESTS // GROUPS)]
    random.Random(seed).shuffle(order)
    cache, found = [OrderedDict() for _ in range(servers)], 0
    for i, g in enumerate(order):
        c = cache[g % servers if sticky else i % servers]
        if g in c:
            found += 1; c.move_to_end(g)
        else:
            c[g] = 1
            if len(c) > room: c.popitem(last=False)
    return found / REQUESTS * SHARE


# one step of an agent: 86,200 tokens (average), of which 91% was read before; reading speed of one GLM-5.2 server, 8 B200 (llm-d calibration)
STEP, REUSED, READING = 86200, .91, 24027


def step_seconds(right_server):
    return STEP * (1 - REUSED if right_server else 1) / READING


if __name__ == "__main__":
    print(f"shared part of each prompt {SHARE:.1%}; simple rule for blind routing {SHARE / SERVERS:.1%}; for sticky {(1 - GROUPS / REQUESTS) * SHARE:.1%}; blind with endless memory {(1 - SERVERS * GROUPS / REQUESTS) * SHARE:.1%}")
    for n in (1, 2, 4, 8, 16): print(f"{n:>2} servers: blind {hits(n):.1%}, cache-aware {hits(n, sticky=True):.1%}")
    for r in (15, 17, 19, 25, 40, 75, 150): print(f"room for {r:>3} openings: blind {hits(room=r):.1%}, cache-aware {hits(room=r, sticky=True):.1%}")
    print(f"agent step: right server {step_seconds(True):.2f} s, wrong server {step_seconds(False):.2f} s, extra {step_seconds(False) - step_seconds(True):.2f} s")
