"""Deep dive 3.6: ten steps of one LMCache 0.6.0 server. Memory holds 10 pieces of 256 tokens; the disk gets a copy of every piece and never deletes.

Rules, from lru.py lines 82 to 92 and eviction_controller.py lines 160 to 189 at the pinned commit: pieces are listed in reverse, so the end of a
prompt is thrown away before its start; once a second a cleaner looks, and at 80% or more it drops a fifth of the entries. A full pool skips new
pieces instead of making room. The order was compared with the real class (tests/test_calc_scripts.py holds its output).
"""
ROOM, FULL, BITE = 10, .8, .2
ASKS = (("A", 4), ("B", 3), ("A", 5), ("C", 3), ("B", 4), ("A", 6))


def simulate():
    """One record for each step: the sentence, the pieces in memory with where they came from, and the pieces on disk."""
    order, disk, frames = [], [], []                                                       # order: first in line to be dropped stands first

    def put(names):
        new = [n for n in names if n not in order]; kept = new[:max(0, ROOM - len(order))]
        order.extend(reversed(kept)); disk.extend(n for n in kept if n not in disk)
        return kept, new[len(kept):]

    for who, pieces in ASKS:
        names = [f"{who}{i}" for i in range(1, pieces + 1)]; near = 0
        while near < pieces and names[near] in order:
            near += 1
        far = near
        while far < pieces and names[far] in disk and names[far] not in order:
            far += 1
        for n in reversed(names[:near]):
            order.remove(n); order.append(n)
        fetched, _ = put(names[near:far]); hit = near + len(fetched); fresh, skipped = put(names[hit:])
        come = {**{n: "memory" for n in names[:near]}, **{n: "disk" for n in fetched}, **{n: "new" for n in fresh}}
        frames.append(dict(who=who, act="asks", pieces=pieces, near=near, fetched=len(fetched), fresh=pieces - hit, skipped=len(skipped), memory=sorted(order), come=come, disk=len(disk), dropped=[]))
        if len(order) >= FULL * ROOM:
            drop = order[:max(1, int(len(order) * BITE))]; del order[:len(drop)]
            frames.append(dict(who="", act="cleans", memory=sorted(order), come={}, disk=len(disk), dropped=drop))
    return frames


def line(f):
    if f["act"] == "cleans":
        return "The cleaner finds memory 80% full and drops " + " and ".join(f["dropped"]) + "."
    parts = [t for n, t in ((f["near"], f"{f['near']} from memory"), (f["fetched"], f"{f['fetched']} from disk"), (f["fresh"], f"{f['fresh']} computed")) if n]
    return f"{f['who']} asks with {f['pieces']} pieces: " + ", ".join(parts) + (f". No room to store {f['skipped']} of them." if f["skipped"] else ".")


if __name__ == "__main__":
    for i, f in enumerate(simulate(), 1):
        print(f"{i:2d} {line(f):88s} {' '.join(f['memory']):30s} disk {f['disk']}")
