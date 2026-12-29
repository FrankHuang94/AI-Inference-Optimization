"""Lab: speculative decoding on a toy model, checked against the formula in the original paper.

    python labs/speculative-decoding/lab.py            # about 10 seconds on a laptop CPU
    python labs/speculative-decoding/lab.py --tokens 20000   # quicker, noisier

What it shows
  1. The accept-or-correct rule returns exactly the target model's distribution, even with a poor draft.
  2. Tokens per round follow (1 - a^(K+1)) / (1 - a) when acceptance is the same at every position.
  3. The same drafts that help an idle chip hurt a full one.

Both "models" are small tables of probabilities (a Markov chain), so this runs without PyTorch. The time model at the
end is a deliberate simplification, described in README.md and shared with the browser simulator.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent


def expected_tokens(a: float, k: int) -> float:
    """Leviathan et al. 2023, equation (1): expected tokens per target pass, with K drafts accepted at rate a."""
    return k + 1.0 if a >= 1 else (1 - a ** (k + 1)) / (1 - a)


def speedup(a: float, k: int, c: float, load: float = 0.0) -> float:
    """Speedup over plain decoding.

    c    = cost of one draft token relative to one target pass (the paper's cost coefficient).
    load = share of a plain decode pass that is limited by arithmetic rather than by reading memory.
           0 is the paper's assumption (extra positions are free); 1 means every extra position costs a full token.
    A pass that checks K drafts takes 1 + load*K units, plus c*K for drafting. With load = 0 this is Theorem 3.8.
    """
    return expected_tokens(a, k) / (1 + load * k + c * k)


def best_k(a: float, c: float, load: float, kmax: int = 16) -> tuple[int, float]:
    k = max(range(kmax + 1), key=lambda j: speedup(a, j, c, load))
    return k, speedup(a, k, c, load)


def make_models(vocab: int, similarity: float, rng: np.random.Generator):
    """A target P and a draft Q; similarity 1 makes them identical, 0 makes the draft unrelated."""
    P = rng.dirichlet(np.full(vocab, .3), size=vocab)
    noise = rng.dirichlet(np.full(vocab, .3), size=vocab)
    return P, similarity * P + (1 - similarity) * noise


def speculative_generate(P, Q, n_tokens, k, rng):
    """Generate with the accept-or-correct rule. Returns the tokens and the number of tokens gained in each round."""
    vocab = P.shape[0]
    cp, cq = P.cumsum(1), Q.cumsum(1)
    resid = np.maximum(P - Q, 0)
    norm = resid.sum(1, keepdims=True)
    cr = np.divide(resid, norm, out=P.copy(), where=norm > 0).cumsum(1)

    def draw(cdf_row):
        return min(int(np.searchsorted(cdf_row, rng.random() * cdf_row[-1], side="right")), vocab - 1)

    out, gains, last = [], [], 0
    while len(out) < n_tokens:
        guesses, prev = [], last
        for _ in range(k):                      # the draft model guesses K tokens, one after another
            prev = draw(cq[prev])
            guesses.append(prev)
        made, prev = 0, last
        for g in guesses:                       # the target model checks them, left to right
            if rng.random() < P[prev, g] / Q[prev, g]:
                out.append(g); made += 1; prev = g
            else:                               # first miss: replace it from the leftover distribution and stop
                prev = draw(cr[prev])
                out.append(prev); made += 1
                break
        else:                                   # all accepted: the same pass also yields one bonus token
            prev = draw(cp[prev])
            out.append(prev); made += 1
        last = prev
        gains.append(made)
    return np.array(out[:n_tokens]), np.array(gains)


def plain_generate(P, n_tokens, rng):
    cp, out, last = P.cumsum(1), np.empty(n_tokens, int), 0
    u = rng.random(n_tokens)
    for i in range(n_tokens):
        last = min(int(np.searchsorted(cp[last], u[i] * cp[last, -1], side="right")), P.shape[0] - 1)
        out[i] = last
    return out


def transition_gap(tokens, P):
    """Average total-variation distance between observed next-token frequencies and the target model's probabilities."""
    counts = np.zeros_like(P)
    np.add.at(counts, (tokens[:-1], tokens[1:]), 1)
    n = counts.sum(1)
    emp = counts / np.maximum(n[:, None], 1)
    return float((np.abs(emp - P).sum(1) / 2 * n).sum() / n.sum())


def stationary(P):
    v = np.full(P.shape[0], 1 / P.shape[0])
    for _ in range(2000):
        v = v @ P
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tokens", type=int, default=200_000)
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    out = {"tokens": a.tokens, "seed": a.seed, "exactness": [], "formula": [], "load": []}

    print("1. Is the output still the target model's? (gap = distance from the target's probabilities; lower is closer)")
    for sim in (.9, .5, .1):
        P, Q = make_models(12, sim, rng)
        spec, gains = speculative_generate(P, Q, a.tokens, 4, rng)
        plain = plain_generate(P, a.tokens, rng)
        draft_only = plain_generate(Q, a.tokens, rng)
        row = dict(similarity=sim, gap_plain=transition_gap(plain, P), gap_speculative=transition_gap(spec, P),
                   gap_draft_alone=transition_gap(draft_only, P), tokens_per_round=float(gains.mean()))
        out["exactness"].append(row)
        print(f"   draft similarity {sim:.1f}: plain {row['gap_plain']:.4f} | speculative {row['gap_speculative']:.4f} | "
              f"draft alone {row['gap_draft_alone']:.4f} | {row['tokens_per_round']:.2f} tokens per round")

    print("2. Tokens per round against the formula (acceptance made equal at every position)")
    V = 10
    for alpha in (.5, .7, .9):
        # Every row of P is the same and every row of Q is the same, so acceptance does not depend on position.
        p = np.full(V, 1 / V)
        q = p.copy(); q[: V // 2] += (1 - alpha) / (V // 2); q[V // 2:] -= (1 - alpha) / (V - V // 2)
        assert abs(np.minimum(p, q).sum() - alpha) < 1e-12 and (q >= 0).all()
        for k in (2, 4, 8):
            _, gains = speculative_generate(np.tile(p, (V, 1)), np.tile(q, (V, 1)), a.tokens // 4, k, rng)
            m, f = float(gains.mean()), expected_tokens(alpha, k)
            out["formula"].append(dict(acceptance=alpha, k=k, measured=m, formula=f))
            print(f"   acceptance {alpha:.1f}, K={k}: measured {m:.3f}, formula {f:.3f}, off by {abs(m / f - 1):.2%}")

    print("3. The load effect (acceptance 0.7, a draft token costs 2% of a target pass)")
    for load in (0, .05, .1, .25, .5, .8, 1):
        k, s = best_k(.7, .02, load)
        out["load"].append(dict(load=load, speedup_fixed_k5=speedup(.7, 5, .02, load), best_k=k, speedup_best_k=s))
        print(f"   compute-bound share {load:.2f}: fixed K=5 gives {speedup(.7, 5, .02, load):.2f}x; best K={k} gives {s:.2f}x")
    if a.tokens == 200_000 and a.seed == 7:
        (HERE / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


if __name__ == "__main__":
    main()
