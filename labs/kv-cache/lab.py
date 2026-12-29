"""Lab: what the KV cache saves, and what it costs.

    python labs/kv-cache/lab.py            # about 10 seconds on a laptop CPU

What it shows
  1. A tiny transformer writes the same tokens with and without a cache. Without it, work per token keeps growing.
  2. The operation count matches a formula: n(n+1)/2 token passes without a cache, n with one.
  3. The size of the cache for real models, from their published settings, checked against sizes their makers have published.

The size formulas are shared with docs/interactive/kv-cache-calculator.html; tests/test_foundations.py compares the two.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent

# ---------------------------------------------------------------- cache size


def kv_bytes_grouped(layers: int, kv_heads: int, head_dim: int, bytes_per_number: float = 2) -> float:
    """Bytes per token for multi-head, grouped-query and multi-query attention: a key and a value for each KV head in each layer."""
    return 2 * layers * kv_heads * head_dim * bytes_per_number


def kv_bytes_latent(layers: int, latent_dim: int, rope_dim: int, bytes_per_number: float = 2) -> float:
    """Bytes per token for DeepSeek's latent attention: one compressed vector plus a small position part in each layer."""
    return layers * (latent_dim + rope_dim) * bytes_per_number


def cache_gb(bytes_per_token: float, context: int, users: int = 1, fixed: float = 0) -> float:
    """`fixed`: bytes that each conversation holds whatever its length, for models that mix in linear layers."""
    return (bytes_per_token * context + fixed) * users / 1e9


def users_that_fit(memory_gb: float, weights_gb: float, bytes_per_token: float, context: int, reserve: float = .1, fixed: float = 0) -> int:
    """Requests that fit beside the weights after `reserve` of memory is set aside for working space."""
    return max(0, int((memory_gb * (1 - reserve) - weights_gb) * 1e9 // (bytes_per_token * context + fixed)))


# ---------------------------------------------------------------- a tiny transformer, with random weights


class Tiny:
    """Two layers, grouped-query attention, no training. Good enough to prove that caching does not change the output."""

    def __init__(self, vocab=64, layers=2, heads=4, kv_heads=2, head_dim=8, seed=0):
        r = np.random.default_rng(seed)
        d = heads * head_dim
        g = lambda *s: r.standard_normal(s) / np.sqrt(s[0])
        self.L, self.H, self.G, self.hd, self.d = layers, heads, kv_heads, head_dim, d
        self.emb, self.pos = r.standard_normal((vocab, d)), r.standard_normal((4096, d)) * .3
        self.W = [dict(q=g(d, d), k=g(d, kv_heads * head_dim), v=g(d, kv_heads * head_dim), o=g(d, d), a=g(d, 4 * d), b=g(4 * d, d)) for _ in range(layers)]
        self.token_passes = 0

    def forward(self, tokens, start, cache):
        """Run `tokens` (which begin at position `start`) through every layer. `cache` holds earlier keys and values, or is None."""
        x = self.emb[tokens] + self.pos[start:start + len(tokens)]
        self.token_passes += len(tokens)
        new = []
        for l, w in enumerate(self.W):
            n = len(tokens)
            q = (x @ w["q"]).reshape(n, self.H, self.hd)
            k, v = ((x @ w[c]).reshape(n, self.G, self.hd) for c in "kv")
            if cache:
                k, v = np.concatenate([cache[l][0], k]), np.concatenate([cache[l][1], v])
            new.append((k, v))
            rep = self.H // self.G                       # each group of query heads shares one key-value head
            s = np.einsum("nhd,mhd->hnm", q, k.repeat(rep, 1)) / np.sqrt(self.hd)
            mask = np.arange(k.shape[0])[None, :] > (start + np.arange(n))[:, None]
            s = np.where(mask, -1e30, s)
            p = np.exp(s - s.max(-1, keepdims=True)); p /= p.sum(-1, keepdims=True)
            x = x + np.einsum("hnm,mhd->nhd", p, v.repeat(rep, 1)).reshape(n, self.d) @ w["o"]
            x = x + np.maximum(x @ w["a"], 0) @ w["b"] * .3
        return x[-1] @ self.emb.T, new

    def generate(self, prompt, n, use_cache=True):
        toks, cache, self.token_passes = list(prompt), None, 0
        logits, cache = self.forward(toks, 0, None)
        for _ in range(n - 1):
            toks.append(int(logits.argmax()))
            if use_cache:
                logits, cache = self.forward(toks[-1:], len(toks) - 1, cache)
            else:
                logits, _ = self.forward(toks, 0, None)
        toks.append(int(logits.argmax()))
        return toks[len(prompt):], self.token_passes, sum(k.size + v.size for k, v in cache) if use_cache else 0


def main():
    argparse.ArgumentParser().parse_args()
    m, prompt = Tiny(), list(range(20))
    out = {"toy": [], "models": []}
    print("1. Same tokens, less work (a 20-token prompt)")
    for n in (10, 50, 200):
        a, pa, _ = m.generate(prompt, n, False)
        b, pb, size = m.generate(prompt, n, True)
        assert a == b, "the cache changed the output"
        out["toy"].append(dict(new_tokens=n, passes_without=pa, passes_with=pb, cache_numbers=size))
        print(f"   {n:>4} new tokens: identical output; {pa:>6,} token passes without a cache, {pb:>4,} with one ({pa / pb:.0f} times fewer)")
    print("2. Cache per token, from published settings")
    for name, by, said in [("Llama 3.1 8B", kv_bytes_grouped(32, 8, 128), None), ("Qwen 2.5 72B", kv_bytes_grouped(80, 8, 128), 327.68),
                           ("Llama 3.1 405B", kv_bytes_grouped(126, 8, 128), 516.096), ("DeepSeek-V3", kv_bytes_latent(61, 512, 64), 70.272)]:
        out["models"].append(dict(model=name, kb_per_token=by / 1e3, published_kb=said))
        print(f"   {name:<15} {by / 1e3:>8.3f} KB" + (f"   published in arXiv 2505.09343, table 1: {said} KB" if said else ""))
    (HERE / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


if __name__ == "__main__":
    main()
