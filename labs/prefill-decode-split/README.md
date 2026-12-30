# Lab: read and write on different machines?

Compares a fleet that mixes reading and writing with the best split of the same fleet, in under a second on a laptop CPU.

```bash
python labs/prefill-decode-split/lab.py
```

Supports card [2.8](../../docs/part-2-techniques/cards/2.08-prefill-decode-split.md). It needs no packages. The [browser simulator](../../docs/interactive/prefill-decode-split-simulator.html) follows the same rules; `tests/test_cards.py` compares the two.

## The model

Time for one step = 5.75 ms + 1.5 ms × √seats + time to read everyone's notes + time to read the prompts that arrive meanwhile.

Only the first two numbers are fitted. The size of the notes comes from the model's configuration file, the bandwidth from the data sheet, and the reading speed from page 1.1.

## Checked against

- **18 public measurements** of MiniMax-M2.5 on four H200 chips (InferenceX, 5 June 2026). For 8,000-token prompts the model is within 6% at all nine loads. For 1,000-token prompts it is within 14% at eight. The ninth run, with 16 users, was slower than the run with 32, which no smooth model can follow.
- **A formula for waiting lines** with random arrivals. A simulated line agrees within 3%.

## What it shows

1. On identical machines, splitting gains little at slow speeds and more at high ones.
2. When most of the prompt is cached, splitting loses, because there is little left to read.
3. Small fleets lose at high speeds, because a whole machine must read even when there is little to read. An [independent test](https://inferencex.semianalysis.com) with six chips shows the same shape: a gain at middle speeds and a loss at the top.

## What it simplifies

| Here | In a real fleet |
|---|---|
| Both halves use the same chips and layout | Each half can have its own. The largest published gains come from that |
| All prompts and answers have equal length | Lengths vary, and so does the right ratio |
| The notes move once, at full link speed | Links are shared, and transfers fail |
| The mixed fleet reads smoothly | Large prompts freeze writers unless they are cut into chunks |
