"""Chapter 3.10: what does "push the error on" buy? One layer with 64 weights in a row and 200 outputs, whose inputs move together, as in a real model.

Plain rounding rounds every weight alone. The careful way, GPTQ, rounds one column and then corrects the columns that are not rounded yet. The update is
the one in LLM Compressor 0.16.0, modifiers/gptq/gptq_quantize.py, lines 173 to 189, written for one matrix. A toy: random numbers, not a model."""
import numpy as np

N, ROWS, SAMPLES, CAUSES = 64, 200, 4096, 12


def layer():
    r = np.random.default_rng(0); mix = r.normal(size=(N, CAUSES)); x = r.normal(size=(SAMPLES, CAUSES)) @ mix.T + .3 * r.normal(size=(SAMPLES, N))
    return x, r.normal(size=(ROWS, N)) * .1


def step(w, bits):
    return np.abs(w).max(1, keepdims=True) / (2 ** (bits - 1) - 1)


def plain(w, s):
    return np.round(w / s) * s


def push_on(w, s, h, damp=.01):
    w = w.copy(); q = np.zeros_like(w); h = h + damp * np.diag(h).mean() * np.eye(N)
    u = np.linalg.cholesky(np.linalg.inv(h)).T                       # which inputs move together
    for i in range(N):
        q[:, i:i + 1] = np.round(w[:, i:i + 1] / s) * s
        error = (w[:, i:i + 1] - q[:, i:i + 1]) / u[i, i]
        w[:, i:] -= error * u[i, i:]                                 # let the columns still to come cancel the error
    return q


def compare(bits=4):
    """Errors in percent: of the weights and of the layer's output, for both ways."""
    x, w = layer(); s = step(w, bits); out = x @ w.T; size = lambda a, b: 100 * float(np.sqrt((a ** 2).sum() / (b ** 2).sum()))
    return {n: dict(weights=round(size(q - w, w), 1), output=round(size(x @ q.T - out, out), 1)) for n, q in (("plain", plain(w, s)), ("push on", push_on(w, s, 2 * x.T @ x / SAMPLES)))}


if __name__ == "__main__":
    for b in (8, 4, 3):
        print(b, "bits", compare(b))
