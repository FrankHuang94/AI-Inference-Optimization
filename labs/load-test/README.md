# Lab: the same server passes one load test and fails another

Shows, in about 15 seconds on a laptop processor, why a tester that waits for answers hides the queue.

```bash
python labs/load-test/lab.py
```

```bash
python labs/load-test/lab.py --size
```

```bash
python labs/load-test/lab.py --seats
```

Supports page [3.16](../../docs/part-3-frameworks/3.16-measuring-performance.md). It needs numpy. The planner, the seats and the memory are those of the [tiny engine](../tiny-engine/README.md). Only the arithmetic is replaced by a clock, fitted on the real model (`fit.json`: 187 steps, 5 left out). So no model has to be loaded.

## What it shows

1. **Closed against open loop.** Eight users who wait for each answer get 2.28 requests a second, and the slowest 1% wait half a second. When the same number of requests comes by chance, at 90% of that load, the slowest 1% wait 12.5 seconds.
2. **A tester that hides the queue.** If the tester keeps at most eight requests under way, it reports 0.43 seconds for the slowest 1%. The user waits 12.5.
3. **How many requests a test needs.** With 100 requests the slowest 1% comes out anywhere between 0.9 and 5.0 seconds.
4. **Large servers hide less.** The slowest 1% wait twice as long as the closed loop says at 34% of the load with 4 seats, and only at 96% with 64.

## What it simplifies

- Eight seats. With more seats the gap between the two kinds of test shrinks.
- Prompts of 48 words and answers of 4 to 48. Real lengths differ much more.
- Real requests come in waves, and not only by chance. That makes the open test harder still.
