# Lab: the KV cache

Shows, in about 5 seconds on a laptop CPU, what the cache saves and what it costs.

```bash
pip install numpy
python labs/kv-cache/lab.py
```

Supports page [1.3](../../docs/part-1-foundations/1.3-kv-cache.md). The [browser calculator](../../docs/interactive/kv-cache-calculator.html) uses the same formulas; `tests/test_foundations.py` compares the two.

## What it shows

1. **Same output, less work.** A two-layer model with random weights writes the same tokens with and without a cache. For a 200-token answer it processes 219 tokens instead of 23,900.
2. **The count follows a formula.** Without a cache, the work is the sum of all lengths so far. With one, it is the prompt plus one token for each step.
3. **Real sizes.** The cache per token for four models, from their published settings.

## Checked against

Table 1 of [arXiv 2505.09343](https://arxiv.org/abs/2505.09343): 70.272 KB for DeepSeek-V3, 327.680 KB for Qwen 2.5 72B and 516.096 KB for Llama 3.1 405B. The formulas match to the byte.

## What it simplifies

| Here | In a real server |
|---|---|
| Random weights, 64-word vocabulary | A trained model |
| One user | Many users whose caches compete for memory |
| The cache is one growing list | Fixed-size blocks, shared openings and spare copies |
| Standard and latent attention only | Newer models mix several designs; see `data/models.csv` |
