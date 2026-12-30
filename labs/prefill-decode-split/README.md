# Lab: read and write on different machines?

Compares a fleet that mixes reading and writing with the best split of the same fleet, in under a second on a laptop CPU.

```bash
python labs/prefill-decode-split/lab.py
```

Supports card [2.8](../../docs/part-2-techniques/cards/2.08-prefill-decode-split.md). It needs no packages. The [browser simulator](../../docs/interactive/prefill-decode-split-simulator.html) follows the same rules; `tests/test_cards.py` compares the two.

## The model

Time for one step = 5.75 ms + 1.5 ms × √seats + time to read everyone's notes + time to read the prompts that arrive meanwhile.

Only the first two numbers are fitted. The size of the notes comes from the model's configuration file, the bandwidth from the data sheet, and the reading speed from page 1.1.

Each prompt also waits 0.08 s before it is read. That is a delay, not work. Two tests say so. The fit is about twice as good without it (5.3% typical error against 9.9%). And the busiest B200 readers needed 41 ms of chip time for a prompt of 922 tokens and 284 ms for 7,373, so short prompts carry almost no fixed cost.

## How far to trust it

- **Fitted, not tested, on machines that do both jobs.** The 18 public runs of MiniMax-M2.5 on four H200 chips (InferenceX, 5 June 2026) supplied the two numbers. The fit is within 6% at all nine loads for 8,000-token prompts and within 14% at eight for 1,000. The ninth run, with 16 users, was slower than the run with 32, which no smooth model can follow.
- **Compared, not fitted, on split machines.** InferenceX also ran the same model split and together on B200 chips, with six to fourteen chips in the split. No number here was adjusted to it.

| Tokens a second for each user | 31 | 49 | 60 | 75 | 97 |
|---|---|---|---|---|---|
| Public test, small fleet, B200 | 1.29× | 1.25× | 1.05× | 0.82× | 0.76× |
| This model, three H200 machines | 1.15× | 1.11× | 1.06× | 1.00× | 0.91× |

The shape agrees: a gain at middle speeds, then a loss. The model finds a smaller gain and a smaller loss.

- **A formula for waiting lines** with random arrivals. A simulated line agrees within 3%.

## What it shows

1. With many identical machines, splitting gains 16% to 25% on long chat prompts. For long texts with short answers it gains more, and more at higher speeds: from 4% to 75%.
2. When most of the prompt is cached, splitting gains nothing, because there is little left to read.
3. Small fleets lose at high speeds, because a whole machine must read even when there is little to read.

**A correction made in review.** An earlier version charged the 0.08 s to the split fleet as work and not to the mixed one. That made the split look worse than it is. An independent reviewer found it before publication.

## What it simplifies

| Here | In a real fleet |
|---|---|
| Both halves use the same chips and layout | Each half can have its own. The largest published gains come from that |
| All prompts and answers have equal length | Lengths vary, and so does the right ratio |
| The notes move once, at full link speed | Links are shared, and transfers fail |
| Each reader has its own waiting line. One shared line would add up to 4 points of gain | Routers send work to the least busy reader |
| Only the split fleet has a limit on the first word | Both have one |
| The mixed fleet reads smoothly | Large prompts freeze writers unless they are cut into chunks |
