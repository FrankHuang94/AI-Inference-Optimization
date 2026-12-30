"""Deep dive 3.4: ten steps of Dynamo v1.8.0's cache-aware router with three servers (--router-mode kv; the default mode deals requests out in turn).

Price of a server, from lib/router/plugins/builtin/src/default/scorer.rs lines 123 to 191 and the default weights in selection_config.rs lines 106 to 121:
  1.0 x max(0, blocks waiting there + blocks of this prompt - 1.0 x blocks found on the chip - 0.75 x blocks found in ordinary memory) + blocks in use, with the new ones.
The lowest price wins. Ties are broken at random in the code; here the first server wins. The text and the lengths are invented.
"""
ON_CHIP, IN_MEMORY = 1.0, .75


class Server:
    def __init__(self, name):
        self.name, self.chip, self.memory, self.reading, self.active = name, [], [], {}, {}

    def price(self, prompt):
        def match(store, blocks):
            n = 0
            while n < len(blocks) and blocks[n] in store:
                n += 1
            return n
        near = match(self.chip, prompt); far = match(self.memory, prompt[near:])
        read = max(0, sum(self.reading.values()) + len(prompt) - ON_CHIP * near - IN_MEMORY * far)
        use = len({b for q in self.active.values() for b in q} | set(prompt))
        return dict(server=self.name, found=near, copied=far, read=read, use=use, price=read + use)


def simulate():
    servers = [Server(n) for n in "ABC"]; of, frames = {}, []
    rules = ["s1", "s2", "s3", "s4"]; one = rules + ["a1", "a2"]; two = rules + ["b1", "b2"]

    def arrive(i, prompt, note):
        table = [s.price(prompt) for s in servers]; k = min(range(3), key=lambda j: table[j]["price"]); s = servers[k]
        s.reading[i] = len(prompt) - table[k]["found"]; s.active[i] = prompt; of[i] = (s, prompt); frames.append(dict(note=note, table=table, pick=s.name))

    def event(note, first=(), done=()):
        for i in first:
            s, p = of[i]; s.reading.pop(i); s.chip += [b for b in p if b not in s.chip]
        for i in done:
            of[i][0].active.pop(i)
        frames.append(dict(note=note, table=None, pick=""))

    arrive(1, one, "Chat 1 arrives. All servers are empty, so all cost the same. A gets it.")
    event("Chat 1 has its first word. A reports six stored blocks.", first=(1,))
    arrive(2, two, "Chat 2 opens with the same four blocks. A has them, so A is cheaper.")
    arrive(3, [f"x{i}" for i in range(16)], "A document of 16 blocks. Nobody knows it, and A is busy. B gets it.")
    event("Chat 2 has its first word. Chat 1 ends, but its blocks stay on A.", first=(2,), done=(1,))
    arrive(4, one + ["a3", "a4"], "Chat 1 comes back, longer. A finds six of its eight blocks.")
    arrive(5, rules + ["r5", "t5"], "Chat 5 has the same opening, but A is too busy now. C reads it all.")
    event("All answers are finished. The blocks stay where they are.", first=(3, 4, 5), done=(2, 3, 4, 5))
    a = servers[0]
    for b in ("a3", "a4", "a1", "a2"):
        a.chip.remove(b)
    a.memory += ["a1", "a2"]; event("A runs short of room. Two blocks of chat 1 move to ordinary memory.")
    arrive(6, one, "Chat 1 returns. A block in ordinary memory counts three quarters.")
    return frames


if __name__ == "__main__":
    for i, f in enumerate(simulate(), 1):
        print(f"{i:2d} {f['note']}")
        for t in f["table"] or []:
            print(f"     {t['server']}: read {t['read']:g} + in use {t['use']} = {t['price']:g}" + ("  <-" if t["server"] == f["pick"] else ""))
