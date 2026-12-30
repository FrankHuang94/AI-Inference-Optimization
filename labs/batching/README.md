# Lab: static against continuous batching

Shows, in about 2 seconds on a laptop CPU, why refilling a seat at once matters.

```bash
python labs/batching/lab.py
```

Supports page [1.4](../../docs/part-1-foundations/1.4-batching-speed-cost.md). It needs no packages. The [browser simulator](../../docs/interactive/batching-simulator.html) follows the same rules; `tests/test_foundations.py` compares the two step by step.

## What it shows

1. **Waste under static batching.** Everyone waits for the longest answer. With random lengths, 36% of the work is useful at 8 requests and 24% at 32.
2. **The gain from continuous batching.** 2.7 times at 8 requests and 4.1 times at 32, on the same chip, from scheduling alone.
3. **The trade-off.** More users in each step give more tokens for the chip and fewer for each user.

## Checked against

A formula: the useful share equals the average length divided by the average of the longest in each batch. The simulation agrees within 3%.

## What it simplifies

| Here | In a real server |
|---|---|
| Prompts are read for free | Reading competes with writing |
| Memory never runs out | The cache limits the number of seats |
| Every step costs the same for each seat | Steps get slower as conversations grow |
| Lengths follow one simple random rule | Real lengths have several humps and long tails |
