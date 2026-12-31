# Lab: what a compiler joins, and what it cannot

Shows, in about 15 seconds on a laptop processor, why a compiler helps with many small steps and hardly with large multiplications.

```bash
pip install jax==0.12.2
```

```bash
python labs/compiler-fusion/lab.py
```

Supports page [3.8](../../docs/part-3-frameworks/layers/3.08-compilers.md). It uses JAX, Google's library, with its compiler XLA. `--save` writes `results.json`, which the page prints.

## What it shows

| Program | Steps before | Programs after | Times as fast |
|---|---|---|---|
| One block of a small language model | 120 | 23 | 1.88 |
| Only its small steps | 37 | 7 | 5.31 |
| Only three large multiplications | 3 | 3 | 1.19 |

The compiler joins small steps, so that the numbers pass through the processor once and not many times. It cannot join large multiplications. It hands them to a finished library.

## What it simplifies

- A processor, not a GPU. The direction carries over, the size does not.
- "Step by step" means that every step is a ready program of its own. Real engines already join some steps by hand.
- Seconds vary from run to run. An earlier run gave 1.79, 5.34 and 1.06. A run on 31 December 2026, on a machine with other work, gave 1.91, 4.11 and 1.07.
