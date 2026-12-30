# Lab: how much input can a cache reuse?

Shows, in under a second on a laptop CPU, what makes a prefix cache work and what breaks it.

```bash
python labs/prefix-cache/lab.py
```

Supports card [2.3](../../docs/part-2-techniques/cards/2.03-prefix-caching.md). It needs no packages. The [browser simulator](../../docs/interactive/prefix-cache-simulator.html) follows the same rules; `tests/test_cards.py` compares the two.

## What it shows

1. **Enough memory.** An agent with a 20K opening that adds 2K tokens at each of 40 steps finds 97% of its input in the cache.
2. **Memory runs short.** With uneven pauses, reuse fades. If users return in strict rotation, it collapses to the shared opening, because the notes dropped are always the ones needed next.
3. **Percentages hide the work.** A fall from 97% to 88% sounds small. It means three and a half times as much text to read.
4. **One changed first line.** Nothing is reused, however much memory there is.

## Checked against

- **A formula for unlimited memory:** everything except each step's own new text is reused, and the shared opening is read once. The simulation agrees exactly.
- **A published test.** [PrefixBench](https://arxiv.org/abs/2609.19657) (September 2026) sent random openings to vLLM with too little memory. It measured reuse of 88.9%, 46.6%, 12.6% and 5.6%. The same dropping rule in this lab lands within three points each time. The paper does not state two lengths, so we assumed them.

## What it simplifies

| Here | In a real server |
|---|---|
| Blocks of 1,024 tokens | 64 tokens by default in vLLM 0.36.0, so less is lost at the edges |
| One machine | Several, so a request can land where its notes are not |
| Notes live in one kind of memory | They may move to slower memory (card 2.5) |
| Every session has the same shape | Sessions vary widely (page 1.5) |
