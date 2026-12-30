"""Deep dive 3.3: ten steps of TensorRT-LLM v1.3.0's newer scheduler (cache manager V2, used for Llama, DeepSeek, gpt-oss and others).

Rules, read in scheduler_v2.py at the pinned commit: writers first, in order of arrival, one token each; then new prompts, whole, while the budget lasts;
a prompt that begins like one being read in this step waits one step and reuses it; a writer that finds no room takes the oldest idle block, then suspends
the last request that started, then itself; a suspended request keeps its place in the queue, and its blocks move to ordinary memory only when the room is
needed. Full blocks of finished requests stay in the tree. Toy sizes are ours: blocks of 4 tokens, 7 blocks of memory, a budget of 12 tokens a step. Overlap and guessing are left out.
"""
BLOCK, ROOM, BUDGET = 4, 7, 12


class Request:
    def __init__(self, name, prompt, answer):
        self.name, self.prompt, self.answer, self.state = name, prompt, answer, "waiting"
        self.tokens, self.made, self.blocks = 0, 0, []                                    # blocks: names of the blocks it holds, in order


def simulate():
    """One record for each step: the sentence, every block in memory with its owner and state, and the state of every request."""
    A, B, C = Request("A", ["S1", "A2"], 7), Request("B", ["S1", "B2"], 6), Request("C", ["C1", "C2"], 4)
    queue, memory, idle, host, frames = [A, B, C], [], [], [], []                          # idle: blocks that nobody uses now, the oldest first

    def holders(b):
        return [r for r in queue if b in r.blocks and r.state == "writing"]

    def take(b):
        if b in memory:
            if b in idle:
                idle.remove(b)
            return True
        if len(memory) == ROOM:
            if not idle:
                return False
            old = idle.pop(0); memory.remove(old); host.append(old); moved.append(old)
        memory.append(b); (host.remove(b) if b in host else None)
        return True

    def leave(r, state):
        r.state = state
        if state == "done" and r.tokens % BLOCK:                                            # a half-filled block has no name yet and is simply free again
            memory.remove(r.blocks.pop())
        for b in r.blocks:
            if not holders(b) and b not in idle:
                idle.append(b)

    for _ in range(10):
        budget, wrote, said, moved, held, reading = BUDGET, [], [], [], False, set()
        for r in queue:                                                                    # first the writers
            if r.state not in ("writing", "suspended") or held:
                continue
            want = -(-(r.tokens + 1) // BLOCK); more = [f"{r.name}{i}" for i in range(len(r.blocks) + 1, want + 1)]
            if r.state == "suspended":
                gone = [b for b in r.blocks + more if b not in memory]; spare = ROOM - len(memory) + len([b for b in idle if b not in r.blocks])
                if len(gone) > spare:
                    continue
                r.state = "writing"; said.append(f"{r.name} comes back.")
                for b in r.blocks:
                    take(b)
            if more and not all(take(b) for b in more):
                later = [q for q in queue[queue.index(r) + 1:] if q.state == "writing"]
                if later:
                    leave(later[-1], "suspended"); said.append(f"{later[-1].name} is paused for {r.name}."); take(more[0])
                else:
                    leave(r, "suspended"); said.append(f"{r.name} needs a block and finds none. It started last, so it pauses itself."); held = True
                    continue
            r.blocks += more; r.tokens += 1; r.made += 1; budget -= 1; wrote.append(r.name)
        for r in queue:                                                                    # then new prompts
            if r.state != "waiting":
                continue
            known = [b for b in r.prompt if b in memory and b not in reading]
            if any(b in reading for b in r.prompt):
                said.append(f"{r.name} begins like {next(q.name for q in queue if q.state == 'writing')}, so it waits one step to reuse the block."); continue
            todo = (len(r.prompt) - len(known)) * BLOCK
            if todo > budget:
                said.append(f"{r.name} does not fit the budget."); break
            if all(take(b) for b in r.prompt):
                r.blocks = list(r.prompt); r.tokens = len(r.prompt) * BLOCK; r.made = 1; r.state = "writing"; budget -= todo; reading |= set(r.prompt) - set(known)
                said.insert(0, f"{r.name} reads {todo} tokens" + (f" and reuses {len(known) * BLOCK}." if known else "."))
        if moved:
            said.append(" and ".join(moved) + (" moves" if len(moved) == 1 else " move") + " to ordinary memory.")
        if wrote and len(said) < 2:
            said.insert(0, (" and ".join([", ".join(wrote[:-1]), wrote[-1]]) if len(wrote) > 1 else wrote[0]) + (" write one token each." if len(wrote) > 1 else " writes one token."))
        cells = [(b, "used" if holders(b) else "idle") for b in sorted(memory)]
        for r in queue:
            if r.state == "writing" and r.made >= r.answer:
                leave(r, "done"); said.append(f"{r.name} is done.")
        frames.append(dict(note=" ".join(said), cells=cells, host=sorted(host), states={r.name: r.state for r in queue}, used=BUDGET - budget))
    return frames


if __name__ == "__main__":
    for i, f in enumerate(simulate(), 1):
        print(f"{i:2d} budget {f['used']:2d}/12  " + " ".join(b + ("" if s == "used" else "*") for b, s in f["cells"]).ljust(30) + f" host {' '.join(f['host']) or '-':6s} {f['states']}  {f['note']}")
