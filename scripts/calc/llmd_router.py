"""Deep dive 3.5: llm-d v1.1's recommended routing rule on three servers. Stay with the server that holds the text, until it is too busy.

Rules, read in llm-d-router v1.1.0: a prompt is cut into blocks of 64 tokens, matched from the start (approximateprefix); a server is a holder
if it has at least 80% of them (prefixcacheaffinity/plugin.go lines 289 to 297); the wait of a server is its unread tokens divided by 15,928 a second;
if the best holder waits over 18 s longer than the best other server, everybody is a candidate (lines 310 to 328); the least unread text wins
(tokenload/token_load.go lines 94 to 128) and ties go round in turn. The projects, lengths and times are ours. later=True is the rule on the main
branch of 30 December 2026: limit 5 s, and the unread part of the request itself counts.
"""
RATE, LIMIT, HOLDER, BLOCK = 15928.0, 18.0, .80, 64


def simulate(later=False):
    """One record for each request: the servers' share and wait before the choice, the choice, and the time to the first word."""
    limit = 5.0 if later else LIMIT; servers = {n: dict(jobs=[], known=set(), free=0.0) for n in "ABC"}; turn, rows = 0, []

    def text(tag, n, tail=(), extra=0):
        return [(tag, i) for i in range(n // BLOCK)] + [(tag, tail, i) for i in range(extra // BLOCK)]

    def ask(t, who, prompt):
        nonlocal turn
        found, wait = {}, {}
        for n, s in servers.items():
            found[n] = next((i for i, b in enumerate(prompt) if b not in s["known"]), len(prompt))
            wait[n] = (sum(k for k, end in s["jobs"] if end > t) + ((len(prompt) - found[n]) * BLOCK if later else 0)) / RATE
        hold = [n for n in servers if found[n] / len(prompt) >= HOLDER]; rest = [n for n in servers if n not in hold]
        if not hold:
            why, able = "nobody", list(servers)
        elif rest and min(wait[n] for n in hold) - min(wait[n] for n in rest) > limit:
            why, able = "too busy", list(servers)
        else:
            why, able = "stay", hold
        load = {n: sum(k for k, end in servers[n]["jobs"] if end > t) + (len(prompt) - found[n]) * BLOCK for n in able}
        best = [n for n in able if load[n] == min(load.values())]; pick = best[turn % len(best)]; turn += len(best) > 1
        s = servers[pick]; new = (len(prompt) - found[pick]) * BLOCK; s["free"] = max(s["free"], t) + new / RATE; s["jobs"].append((new, s["free"])); s["known"] |= set(prompt)
        rows.append(dict(time=t, who=who, why=why, pick=pick, share={n: found[n] / len(prompt) for n in servers}, wait=wait, read=new, first=s["free"] - t, queue={n: sum(k for k, end in q["jobs"] if end > t) / RATE for n, q in servers.items()}))

    ask(0, "project 1", text("one", 96000)); ask(0, "project 2", text("two", 96000)); ask(0, "project 3", text("three", 64000))
    ask(10, "project 1 again", text("one", 96000, "next", 4032))
    for i in range(1, 17):
        ask(20, f"helper {i}", text("one", 96000, f"helper {i}", 24000))
    ask(24, "project 2 again", text("two", 96000, "next", 4032))
    return rows


if __name__ == "__main__":
    for later in (False, True):
        print("rule on the main branch, not released" if later else "rule of v1.1")
        for r in simulate(later):
            print(f"  {r['time']:2d} s {r['who']:16s} " + " ".join(f"{n} {100 * r['share'][n]:3.0f}% {r['wait'][n]:5.1f}s" for n in "ABC") + f"  {r['why']:8s} -> {r['pick']}, reads {r['read']:6d}, first word after {r['first']:.1f} s")
        print("  longest wait for the first word:", round(max(r["first"] for r in simulate(later)), 1), "s")
