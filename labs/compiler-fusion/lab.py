"""What a compiler does to one block of a small language model. JAX with XLA, on an ordinary processor.

The same mathematics runs twice: step by step, each step a ready program of its own, and compiled as a whole. Three programs are compared:
the whole block, only its small steps (scale, normalize, activate, add), and only large multiplications. Weights are random.

    pip install jax==0.12.2
    python labs/compiler-fusion/lab.py            # about half a minute; add --save to write results.json
"""
import json
import os
import re
import statistics
import sys
import time
from pathlib import Path

os.environ.setdefault("JAX_PLATFORMS", "cpu")
import jax
import jax.numpy as jnp

TOKENS, WIDTH, HEADS, INNER, ROUNDS = 256, 1024, 16, 2816, 7
SHAPES = dict(q=(WIDTH, WIDTH), k=(WIDTH, WIDTH), v=(WIDTH, WIDTH), o=(WIDTH, WIDTH), g=(WIDTH, INNER), u=(WIDTH, INNER), d=(INNER, WIDTH))
keys = jax.random.split(jax.random.PRNGKey(0), 12)
W = {n: jax.random.normal(keys[i], s) * .02 for i, (n, s) in enumerate(SHAPES.items())} | dict(n1=jnp.ones(WIDTH), n2=jnp.ones(WIDTH))
x0 = jax.random.normal(keys[8], (TOKENS, WIDTH))
angle = jnp.arange(TOKENS)[:, None] / (10000 ** (jnp.arange(0, WIDTH // HEADS, 2) / (WIDTH // HEADS)))[None]
COS, SIN = jnp.cos(angle), jnp.sin(angle)


def normalize(x, w):
    return x * jax.lax.rsqrt(jnp.mean(x * x, -1, keepdims=True) + 1e-5) * w


def turn(a):
    """Rotary positions: mark where each token stands."""
    r, i = a[..., ::2], a[..., 1::2]
    return jnp.stack([r * COS - i * SIN, r * SIN + i * COS], -1).reshape(a.shape)


def attention(x, W):
    q, k, v = [(x @ W[n]).reshape(TOKENS, HEADS, WIDTH // HEADS).transpose(1, 0, 2) for n in "qkv"]
    score = turn(q) @ turn(k).transpose(0, 2, 1) / jnp.sqrt(WIDTH // HEADS)
    share = jax.nn.softmax(jnp.where(jnp.tril(jnp.ones((TOKENS, TOKENS), bool)), score, -jnp.inf), -1)
    return (share @ v).transpose(1, 0, 2).reshape(TOKENS, WIDTH) @ W["o"]


def whole_block(x, W):
    x = x + attention(normalize(x, W["n1"]), W); h = normalize(x, W["n2"])
    return x + (jax.nn.silu(h @ W["g"]) * (h @ W["u"])) @ W["d"]


def small_steps(x, W):
    a = x * W["n1"]
    return normalize(x + jax.nn.silu(normalize(a, W["n2"])) * a, W["n1"])


def large_multiplications(x, W):
    return ((x @ W["q"]) @ W["k"]) @ W["v"]


def middle_ms(run, n=15):
    run(); t = []
    for _ in range(n):
        s = time.perf_counter(); run(); t.append((time.perf_counter() - s) * 1000)
    return statistics.median(t)


def compare(f):
    lowered = jax.jit(f).lower(x0, W); before = lowered.as_text(); ready = lowered.compile(); after = ready.as_text()
    steps = [o for o in re.findall(r'= "?(?:stablehlo|chlo)\.(\w+)', before) if o not in ("constant", "return")]
    entry = re.findall(r"^\s+(?:ROOT )?%?[\w.\-]+ = .*? ([a-z][\w\-]*)\(", after[after.index("ENTRY"):], re.M)
    programs = [o for o in entry if o not in ("parameter", "constant", "tuple", "get-tuple-element", "bitcast")]
    apart, joined = [], []
    for _ in range(ROUNDS):                                          # taking turns, so that a busy machine hurts both sides
        with jax.disable_jit():
            apart.append(middle_ms(lambda: f(x0, W).block_until_ready()))
        joined.append(middle_ms(lambda: ready(x0, W).block_until_ready()))
    r = sorted(a / b for a, b in zip(apart, joined))
    return dict(steps_before=len(steps), programs_after=len(programs), step_by_step_ms=round(statistics.median(apart), 2), compiled_ms=round(statistics.median(joined), 2),
                times_as_fast=round(statistics.median(r), 2), lowest=round(r[0], 2), highest=round(r[-1], 2), handed_to_a_library="__ynn_fusion" in after)


if __name__ == "__main__":
    out = {n: compare(f) for n, f in (("whole block", whole_block), ("small steps", small_steps), ("large multiplications", large_multiplications))}
    for n, r in out.items():
        print(f"{n:22} {r['steps_before']:3} steps -> {r['programs_after']:2} programs   {r['step_by_step_ms']:6.2f} -> {r['compiled_ms']:5.2f} ms   {r['times_as_fast']:.2f} times as fast ({r['lowest']} to {r['highest']})")
    if "--save" in sys.argv:
        Path(__file__).with_name("results.json").write_text(json.dumps(dict(jax=jax.__version__, date=time.strftime("%Y-%m-%d"), machine="4 processor cores, no GPU", **out), indent=1) + "\n", encoding="utf-8")
