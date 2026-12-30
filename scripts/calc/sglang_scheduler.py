"""Deep dive 3.2: SGLang v1.0.1's default scheduler on toy sizes. One cell holds the notes of one token; the chip has 20.

Rules, from scheduler.py, prefill_admission.py, prefill_budget.py and schedule_batch.py: a step reads or writes, and reading goes first; a request
comes in only if its unread text plus its longest allowed answer fits into the free room, minus a bet on what the writers will still need; if the
bet is lost, the writer with the shortest answer stops, among equals the one with the longest prompt, and goes to the back of the queue. The bet starts at its floor, as on a busy server.
Left out: overlap (results arrive one step late) and the rounding to pages.
"""
POOL, READ, FLOOR = 20, 12, .7 * .14
JOBS = {"A": (1, 7, 8, 7), "B": (2, 6, 8, 8), "D": (3, 6, 3, 2), "C": (4, 4, 4, 4)}      # step of arrival, prompt, longest allowed answer, real answer
SHARED = 5                                                                               # A, B and D start with the same five tokens


def prompt(name):
    n = JOBS[name][1]
    return [("s", i) for i in range(SHARED)] + [(name, i) for i in range(n - SHARED)] if name != "C" else [("C", i) for i in range(n)]


def simulate(steps=12):
    """One record for each step: what happened, what lies in memory, who waits, and the bet."""
    reqs = {k: dict(name=k, out=0, own=0, held=0, most=v[2], real=v[3]) for k, v in JOBS.items()}
    text = lambda r: prompt(r["name"]) + [(r["name"], f"w{i}") for i in range(r["out"])]
    tree, run, wait, bet, frames = {}, [], [], FLOOR, []                                 # tree: every stored opening -> step of its last use

    def held(path):
        return any(len(path) <= r["held"] and tuple(text(r)[:len(path)]) == path for r in run)

    def used():
        return len(tree) + sum(r["own"] for r in run)

    def drop(n):
        gone = 0
        while n > gone:
            tips = [p for p in tree if not held(p) and not any(len(q) == len(p) + 1 and q[:len(p)] == p for q in tree)]
            if not tips:
                break
            del tree[min(tips, key=lambda p: tree[p])]; gone += 1
        return gone

    def store(tokens, step):
        for n in range(1, len(tokens) + 1):
            tree[tuple(tokens[:n])] = step

    for step in range(1, steps + 1):
        wait += [reqs[k] for k, v in JOBS.items() if v[0] == step]; note, came, left, act = [], [], READ, "waits"
        while wait:
            r = wait[0]; t = text(r); hit = 0
            while hit < len(t) - 1 and tuple(t[:hit + 1]) in tree:
                hit += 1
            for n in range(1, hit + 1):
                tree[tuple(t[:n])] = step
            r["held"] = hit; run.append(r)
            room = POOL - used() + sum(not held(p) for p in tree) - sum((q["most"] - q["out"]) * (1 if q in came else bet) for q in run if q is not r)
            need = len(t) - hit + r["most"] - r["out"] + 1
            if need >= room or len(t) - hit > left:
                run.remove(r); r["held"] = 0
                note.append(f"{r['name']} waits: it may need {need} cells, and the bet leaves {max(0, int(room))}.")
                break
            drop(used() + len(t) - hit - POOL); r["own"] = len(t) - hit; wait.pop(0); came.append(r); left -= len(t) - hit
            note.append(f"{r['name']} reads {len(t) - hit}" + (f" and finds {hit} in the tree." if hit else "."))
        if came:
            act = "reads"
            for r in came:
                store(text(r), step); r["held"], r["own"] = len(text(r)), 0; r["out"] += 1
            if len(run) > len(came):
                note.append("The writers pause.")
        elif run:
            act = "writes"
            while len(run) > 1 and len(run) > POOL - used() + sum(not held(p) for p in tree):
                r = min(run, key=lambda q: (q["out"], -len(prompt(q["name"])))); run.remove(r); r["own"] = r["held"] = 0; wait.append(r)
                bet = min(1, (sum(q["out"] for q in run) + 2 * len(run)) / (sum(q["most"] for q in run) + 1))
                why = "All answers are equally long, so" if all(q["out"] == r["out"] for q in run) else "The shortest answer is that of"
                note = [f"Memory is full. {why} {r['name']}{', with the longest prompt, leaves' if why[0] == 'A' else '. It leaves'}. The bet jumps to {bet:.2f}."]
            drop(used() + len(run) - POOL)
            for r in run:
                r["own"] += 1; r["out"] += 1
            if not note:
                note.append(" and ".join(", ".join(q["name"] for q in run).rsplit(", ", 1)) + (" write" if len(run) > 1 else " writes") + " one token" + (" each." if len(run) > 1 else "."))
        cells = [("used" if held(p) else "idle", "open" if p[-1][0] == "s" else p[-1][0]) for p in sorted(tree, key=lambda p: (p[0][0] != "s", [n for n, _ in p], len(p)))] + [("answer", r["name"]) for r in run for _ in range(r["own"])]
        for r in [q for q in run if q["out"] >= q["real"]]:
            run.remove(r); store(text(r)[:-1], step); r["own"] = r["held"] = 0; note.append(f"{r['name']} is done; its notes stay.")
        frames.append(dict(step=step, act=act, note=" ".join(note), cells=cells, running=[q["name"] for q in run], waiting=[q["name"] for q in wait], bet=round(bet, 2)))
    return frames


if __name__ == "__main__":
    for f in simulate():
        print(f"{f['step']:2d} {f['act']:6s} {len(f['cells']):2d}/{POOL} bet {f['bet']:.2f} wait {''.join(f['waiting']) or '-':3s} {f['note']}")
