# Lab: what happens when two techniques are switched on together?

Compares measured pairs of techniques with the product of their separate gains, in about a second on a laptop CPU.

```bash
python labs/technique-stacking/lab.py
```

Supports page [2.17](../../docs/part-2-techniques/2.17-how-techniques-combine.md). It needs `numpy`. The [browser calculator](../../docs/interactive/technique-stacking-calculator.html) uses the same formula and the same readings; `tests/test_cards.py` compares the two.

## Part 1: measured, no model

InferenceX ran the same model on the same type of chip with the same software, and switched techniques on and off. We read each curve at five speeds and compare. One thing is not equal: in three of the five setups the 4-bit runs used groups half as wide, and with DeepSeek R1 the width changes from point to point, so their gain includes another group size. Only MiniMax-M3 kept four chips throughout.

- **4-bit weights with speculation, 45 readings on five setups.** Multiplying the two gains is too high in 38. The median error is +14%, and the range runs from −24% to +51%. With equal chips (MiniMax-M3) it is too high in 9 of 10, with a median of +20%.
- **4-bit weights with split serving, 10 readings on one setup.** Here multiplying is too *low* in nine. On two groups of four chips, the split alone loses at high speeds. On top of 4-bit weights, much of that loss disappears. Still, in 8 of the 10 readings 4-bit weights alone do as well as the pair or better.

## Part 2: a formula for one machine

Time for each written token = (fixed + seat × √users + reading the notes) ÷ tokens kept + handling + reading new prompts.

Ten constants are fitted to 54 runs of MiniMax-M3 on four AMD MI355X chips: plain, 4-bit, and speculation. The typical error is 2.8%.

## How far to trust it

The 18 runs with *both* techniques were left out of the fit. We added the "handling" term after a first version missed them, so they are not a blind test for this machine. The other two setups are.

| Setup | Same number of users: median error, largest | Equal speed: average error | Multiplying, for comparison |
|---|---|---|---|
| MiniMax-M3, MI355X | 2%, 15% | 21% | 18% |
| GLM-5, B300 | 7%, 11% | 10% | 11% |
| GLM-5, B200 | 14%, 55% | 25% | 17% |

**The formula explains, and it does not predict.** It shows why gains overlap. For the size of a real combination it is no better than multiplying, and both are too rough to buy hardware on. Measure the pair.

## What it simplifies

| Here | In a real server |
|---|---|
| Counts the users who are writing | Some users are still waiting for their first word, more so with speculation. This is why the formula fails at equal speed |
| One guess length for speculation | Engines change it with load |
| The best whole-number split of the fleet, readers at most 90% busy | Traffic shifts, and so does the best ratio |
| Reused text costs nothing to read | Finding and moving notes takes time (cards 2.3 and 2.5) |
