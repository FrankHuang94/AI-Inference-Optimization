# Lab: speculative decoding

Shows, in about 10 seconds on a laptop CPU, why guessing ahead is safe and when it pays.

```bash
pip install numpy
python labs/speculative-decoding/lab.py
```

Supports [technique card 2.7](../../docs/part-2-techniques/cards/2.07-speculative-decoding.md). The [browser simulator](../../docs/interactive/speculative-decoding-simulator.html) uses the same formulas; `tests/test_speculative.py` compares the two.

## What it shows

1. **Exactness.** The accept-or-correct rule gives the large model's own word odds, even when the guesser is poor. The table prints the distance from the true odds for plain decoding, speculative decoding, and the guesser alone.
2. **The formula.** Measured tokens per round match (1 − a^(K+1)) ÷ (1 − a) to within 1%.
3. **The load effect.** The same settings that speed up an idle chip slow down a full one. The best number of guesses falls to zero.

## Expected output

`results.json` holds the full run. Headline: at 70% acceptance and five guesses, speed is 2.67 times plain decoding on an idle chip and 0.82 times when half of each pass is limited by arithmetic.

## Checked against

- Equation 1, Theorem 3.8 and Table 1 of Leviathan, Kalman and Matias, [arXiv 2211.17192](https://arxiv.org/abs/2211.17192). The tests reproduce all six published speeds in Table 1.

## What it simplifies

| Here | In a real server |
|---|---|
| The "models" are small tables of word odds | Neural networks with billions of weights |
| Every position is accepted equally often in part 2 | Acceptance falls with each position |
| One number, `load`, stands for how busy the chip is | A gradual shift from waiting on memory to waiting on arithmetic, different for every model and chip |
| One request | Many requests that share each pass and gain unequally |
| No memory cost for the guesser | The guesser and its cache take GPU memory |

Use the shape of the curves, not the exact numbers.
