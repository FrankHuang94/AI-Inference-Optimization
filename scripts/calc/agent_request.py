"""Chapter 3.12: where the time and money of one average agent request go. Inputs: TraceLab (arXiv 2606.30560, real use of Claude Code and Codex by 43 developers)
for the request; data/calc/sandboxes.csv for start times and prices. The developers mostly worked on their own computers, so the sandbox part is a model."""
import csv
from pathlib import Path

CALC = Path(__file__).resolve().parents[2] / "data/calc"
REQUEST_S, TOOL_SHARE, MODEL_SHARE, CALLS, TOKENS_USD = 4.3 * 60, .598, .410, 10.8, 1.01
SESSION_H, SESSION_TOKENS_USD = 8.2, 9.70
MIDDLE = dict(request_s=38.3, model_s=28.8, tools_s=.3)      # table 7 of the same paper: three separate middles, so they need not come from one request


def sandboxes():
    with (CALC / "sandboxes.csv").open(encoding="utf-8") as f:
        return {r["provider"]: {k: float(v) for k, v in r.items() if k != "provider" and v} for r in csv.DictReader(f)}


def request(provider="E2B"):
    s = sandboxes()[provider]; hour = s["usd_per_hour_2vcpu_4gib"]
    return dict(request_s=REQUEST_S, tools_s=TOOL_SHARE * REQUEST_S, model_s=MODEL_SHARE * REQUEST_S, start_share=(100 * s["burst10_median_s"] / REQUEST_S, 100 * s["burst100_median_s"] / REQUEST_S),
                new_room_each_call=(100 * CALLS * s["burst10_median_s"] / REQUEST_S, 100 * CALLS * s["burst100_median_s"] / REQUEST_S), rent_cents=100 * hour * REQUEST_S / 3600, tokens_usd=TOKENS_USD,
                left_on_usd=hour * SESSION_H, session_tokens_usd=SESSION_TOKENS_USD, model_twice_as_fast=100 * MODEL_SHARE / 2, tools_twice_as_fast=100 * TOOL_SHARE / 2)


if __name__ == "__main__":
    for k, v in request().items():
        print(k, [round(x, 1) for x in v] if isinstance(v, tuple) else round(v, 2))
