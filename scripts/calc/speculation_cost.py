"""What speculation does to the cost of slow and fast output tokens, like for like.

Inputs are read from InferenceX (SemiAnalysis) on-and-off comparison pages, opened 29 December 2026:
https://inferencex.semianalysis.com/compare-spec-decode/qwen-3-5-b200-fp8-mtp-vs-none and .../glm-5-1-b200-fp4-mtp-vs-none
Both sides use the same chip, engine (SGLang), precision and layout (four chips per copy, prefill and decode together).
Costs are the site's own estimate of owning and running the chip, per million output tokens. Points are interpolated by the site.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUNS = {  # model: [(tokens/s per user, output tokens/s per chip off, on, USD per million output tokens off, on)]
    "Qwen3.5 397B": [(74, 508, 905, .946, .531), (124, 294, 655, 1.635, .734), (175, 149, 482, 3.232, .997)],
    "GLM-5": [(40, 545, 634, .882, .758), (57, 288, 468, 1.670, 1.027), (75, 141, 342, 3.411, 1.404)],
}


def run():
    out = {}
    for name, pts in RUNS.items():
        slow, fast = pts[0], pts[-1]
        out[name] = dict(points=[dict(user_tps=u, out_off=a, out_on=b, usd_off=c, usd_on=d, gain=b / a) for u, a, b, c, d in pts],
                         fast_penalty_off=fast[3] / slow[3], fast_penalty_on=fast[4] / slow[4], fast_on_vs_slow_off=fast[4] / slow[3])
    return out


if __name__ == "__main__":
    d = run()
    (ROOT / "data/calc/speculation_cost.json").write_text(json.dumps(d, indent=1) + "\n")
    print(json.dumps({k: {q: round(v[q], 2) for q in v if q != "points"} for k, v in d.items()}, indent=1))
