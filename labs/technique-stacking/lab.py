"""Lab: what happens when two techniques are switched on together?

    python labs/technique-stacking/lab.py      # a few seconds on a laptop CPU

Part 1 uses no model. It reads public runs in which InferenceX switched 4-bit weights, speculation and split serving on and off
on the same machine with the same software, and compares the measured pair with the product of the two separate gains.

Part 2 fits one formula to the separate runs of one machine (four AMD MI355X running MiniMax-M3) and predicts the pair.
With the same number of users it is close. At equal speed for each user, the way gains are quoted, it is no better than multiplying.
Part 3 repeats that on two other setups without changing the formula. The conclusion is to measure the pair, not to compute it.

The formula is shared with docs/interactive/technique-stacking-calculator.html; tests/test_cards.py compares the two.
"""
from __future__ import annotations
import csv
import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
ROOT = HERE.parents[1]
KEPT = .9                               # the benchmark draws 80% to 100% of the nominal lengths
BUSY = .9                               # how full the readers of a split fleet may be (card 2.8, figure 6)

# milliseconds, fitted by fit() to 54 runs with nothing, with 4-bit weights, and with speculation. The 18 runs with both were left out.
MACHINE = dict(fixed=4.69, seat=1.70, read=.0127, notes=4.75e-6, handle=.0236, fixed4=4.69, seat4=1.13, read4=.00963, kept=2.68, extra=1.00)

# ---------------------------------------------------------------- the formula


def token_ms(users: float, new: float, context: float, answer: float, four_bit=False, spec=False, writes_only=False, m: dict = MACHINE) -> float:
    """Milliseconds for each written token of each user.

    fixed + seat x sqrt(users): one pass of the model. Speculation makes the second part larger and writes `kept` tokens in one pass.
    notes: reading everyone's notes, once in each pass. read: reading new prompt text. handle: work for each written token that nothing here shrinks.
    """
    fixed, seat, read = (m["fixed4"], m["seat4"], m["read4"]) if four_bit else (m["fixed"], m["seat"], m["read"])
    one_pass = fixed + seat * (1 + (m["extra"] if spec else 0)) * math.sqrt(users) + users * context * m["notes"]
    return one_pass / (m["kept"] if spec else 1) + users * m["handle"] + (0 if writes_only else users * new / answer * read)


def users_at(speed: float, *a, most: float = 2000, **k) -> float:
    """The largest number of users that each still get `speed` tokens a second. 0 if one user alone cannot have it."""
    limit = 1000 / speed
    if token_ms(1, *a, **k) > limit:
        return 0.0
    lo, hi = 1.0, most
    if token_ms(hi, *a, **k) <= limit:
        return hi
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if token_ms(mid, *a, **k) <= limit else (lo, mid)
    return lo


def output(speed: float, prompt: float, answer: float, reuse: float = 0, four_bit=False, spec=False, machines: int = 0, m: dict = MACHINE) -> float:
    """Written tokens a second for each machine. machines > 0 splits a fleet of that size into readers and writers, in the best whole-number ratio."""
    new, context = prompt * (1 - reuse), prompt + answer / 2
    if not machines:
        return users_at(speed, new, context, answer, four_bit, spec, m=m) * speed
    write = users_at(speed, new, context, answer, four_bit, spec, True, m=m) * speed
    read_s = max(new, 1) * (m["read4"] if four_bit else m["read"]) / 1000
    return max(min(r * BUSY / read_s * answer, (machines - r) * write) for r in range(1, machines)) / machines


def stack(speed=60, prompt=7373, answer=922, reuse=.0, four_bit=True, spec=True, machines=0) -> dict:
    """Each chosen technique alone, their product, and all together, against the plain machine."""
    base = output(speed, prompt, answer)
    chosen = {k: v for k, v in dict(reuse=reuse, four_bit=four_bit, spec=spec, machines=machines).items() if v}
    alone = {k: (output(speed, prompt, answer, **{k: v}) / base if base else math.inf) for k, v in chosen.items()}
    return dict(base=base, alone=alone, product=math.prod(alone.values()), together=output(speed, prompt, answer, **chosen) / base if base else math.inf)


# ---------------------------------------------------------------- public runs

GRIDS = [("MiniMax-M3 on MI355X", "m3", ("8k", "1k")), ("GLM-5 on B200", "glm5", ("8k", "1k")), ("GLM-5 on B300", "glm5b300", ("8k", "1k")), ("DeepSeek-R1 on B200", "r1", ("8k", "1k")), ("Qwen3.5 on B200", "qwen", ("1k",))]
SPOTS = (.1, .3, .5, .7, .9)            # where to read the curves: these shares of the range of speeds that all four curves cover


def runs(curve: str) -> list[dict]:
    with (ROOT / "data/curves.csv").open(newline="", encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if r["curve_id"] == curve]


def frontier(curve: str) -> list[tuple[float, float]]:
    """Speed for each user and total tokens a second for each GPU. Runs that are worse on both are dropped."""
    best, out = 0.0, []
    for s, t in sorted(((float(r["speed_per_user_tps"]), float(r["total_tps_per_gpu"])) for r in runs(curve)), reverse=True):
        if t > best:
            best = t
            out.append((s, t))
    return out[::-1]


def read_at(line, s: float) -> float:
    for (a, x), (b, y) in zip(line, line[1:]):
        if a <= s <= b:
            return x + (y - x) * (s - a) / (b - a)
    raise ValueError(f"no run near {s}")


def grid(tag: str, size: str, second: str = "spec") -> list[dict]:
    """Measured gains at five speeds: 4-bit alone, the second technique alone, the product, and both."""
    lines = [frontier(f"c217-cv-{tag}-{p}-{w}-{size}") for p, w in (("fp8", "plain"), ("fp4", "plain"), ("fp8", second), ("fp4", second))]
    lo, hi = max(x[0][0] for x in lines), min(x[-1][0] for x in lines)
    out = []
    for f in SPOTS:
        s = lo + (hi - lo) * f
        base, a, b, both = (read_at(x, s) for x in lines)
        out.append(dict(speed=s, four_bit=a / base, second=b / base, product=a * b / base ** 2, both=both / base, miss=a * b / base / both - 1))
    return out


# ---------------------------------------------------------------- fitting

KEYS = ["fixed", "seat", "read", "notes", "handle", "fixed4", "seat4", "read4", "kept", "extra"]


def points(tag: str, four_bit: bool, spec: bool, gpus: int) -> list[tuple]:
    """Users, new tokens, context, answer, measured milliseconds for each token."""
    out = []
    for size in ("1k", "8k"):
        for r in runs(f"c217-cv-{tag}-{'fp4' if four_bit else 'fp8'}-{'spec' if spec else 'plain'}-{size}"):
            if int(r["gpus"]) == gpus:
                p, a = KEPT * float(r["input_tokens"]), KEPT * float(r["output_tokens"])
                out.append((int(r["concurrency"]), p, p + a / 2, a, 1000 / float(r["speed_per_user_tps"])))
    return out


def fit(tag: str = "m3", gpus: tuple = (4, 4)) -> tuple[dict, float]:
    """Least squares on the relative errors of the three single settings, by damped Gauss-Newton steps in the logarithm of each constant."""
    data = [(points(tag, *s, gpus[s[0]]), s) for s in ((False, False), (True, False), (False, True))]

    def errors(v):
        m = dict(zip(KEYS, np.exp(v)))
        return np.array([token_ms(n, p, c, a, *s, m=m) / ms - 1 for d, s in data for n, p, c, a, ms in d])
    best = None
    for start in ([5, 1.5, .013, 5e-6, .02, 5, 1.2, .01, 2.6, .8], [8, 2.5, .03, 2e-6, .005, 8, 1.8, .02, 3, 1.2]):
        v, damp = np.log(start), 1e-2
        e = errors(v)
        for _ in range(400):
            J = np.array([(errors(v + np.eye(len(v))[i] * 1e-5) - e) / 1e-5 for i in range(len(v))]).T
            step = np.linalg.solve(J.T @ J + damp * np.eye(len(v)), -J.T @ e)
            new = np.clip(v + np.clip(step, -1, 1), -20, 4)
            en = errors(new)
            if en @ en < e @ e:
                done = e @ e - en @ en < 1e-13
                v, e, damp = new, en, max(damp / 3, 1e-9)
                if done:
                    break
            else:
                damp *= 4
                if damp > 1e8:
                    break
        if best is None or e @ e < best[1] @ best[1]:
            best = (v, e)
    return dict(zip(KEYS, np.exp(best[0]).tolist())), float(np.sqrt(np.mean(best[1] ** 2)))


def predict_pair(tag: str, gpus: tuple, m: dict) -> dict:
    """The runs with both techniques were not fitted. Compare the formula with them at the same number of users, then the formula and the product at equal speed."""
    held = [abs(token_ms(n, p, c, a, True, True, m=m) / ms - 1) for n, p, c, a, ms in points(tag, True, True, gpus[1])]
    model, product = [], []
    for size, prompt in (("8k", 7373), ("1k", 922)):
        if not runs(f"c217-cv-{tag}-fp4-spec-{size}"):
            continue
        for q in grid(tag, size):
            v = [output(q["speed"], prompt, 922, four_bit=a, spec=b, m=m) / gpus[a] for a, b in ((False, False), (True, True))]
            if v[0] and v[1]:
                model.append(v[1] / v[0] / q["both"] - 1)
                product.append(q["miss"])
    return dict(runs=len(held), median=float(np.median(held)), largest=float(max(held)), readings=len(model), model=float(np.mean(np.abs(model))), product=float(np.mean(np.abs(product))))


def main():
    out = {"grids": [], "split": [], "check": []}
    print("1. 4-bit weights and speculation, measured (five speeds for each grid)")
    miss = []
    for name, tag, sizes in GRIDS:
        for z in sizes:
            g = grid(tag, z)
            miss += [q["miss"] for q in g]
            out["grids"].append(dict(name=name, size=z, points=g))
            print(f"   {name}, {z}: " + " | ".join(f"{q['speed']:.0f}: {q['four_bit']:.2f} x {q['second']:.2f} = {q['product']:.2f}, real {q['both']:.2f}" for q in g))
    out["miss"] = dict(readings=len(miss), over=sum(x > 0 for x in miss), median=float(np.median(miss)), low=min(miss), high=max(miss))
    print(f"   multiplying is too high in {out['miss']['over']} of {len(miss)} readings; median {np.median(miss):+.0%}, from {min(miss):+.0%} to {max(miss):+.0%}")
    print("   4-bit weights and split serving, MiniMax-M3 on MI355X")
    for z in ("8k", "1k"):
        g = grid("m3", z, "plain-split")
        out["split"].append(dict(size=z, points=g))
        print(f"   {z}: " + " | ".join(f"{q['speed']:.0f}: {q['four_bit']:.2f} x {q['second']:.2f} = {q['product']:.2f}, real {q['both']:.2f}" for q in g))
    m, rms = fit()
    print("2. One machine: " + ", ".join(f"{k} {v:.3g}" for k, v in m.items()) + f"; typical error {rms:.1%}")
    print("3. The runs with both techniques, which were not fitted")
    for name, tag, gpus in (("MiniMax-M3 on MI355X", "m3", (4, 4)), ("GLM-5 on B300", "glm5b300", (8, 4)), ("GLM-5 on B200", "glm5", (8, 4))):
        mm, r = (MACHINE, rms) if tag == "m3" else fit(tag, gpus)
        q = dict(name=name, fit=r, **predict_pair(tag, gpus, mm))
        out["check"].append(q)
        print(f"   {name}: same number of users, median error {q['median']:.0%}, largest {q['largest']:.0%} | equal speed, average error {q['model']:.0%}, against {q['product']:.0%} for multiplying (fit {r:.1%})")
    print("4. A stack on the fitted machine, 7,400 tokens in, 920 out, 60 tokens a second")
    for label, k in (("4-bit", dict(spec=False)), ("4-bit and speculation", {}), ("and 80% reuse", dict(reuse=.8)), ("and split over 16 machines", dict(reuse=.8, machines=16))):
        s = stack(**k)
        print(f"   {label}: together {s['together']:.2f}, multiplied {s['product']:.2f}")
    (HERE / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


if __name__ == "__main__":
    main()
