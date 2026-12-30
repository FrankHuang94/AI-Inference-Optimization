"""Page 3.16: what an InferenceX run of May 2026 did in truth. The tester built prompts that were about five times longer than it counted.

Inputs, for DeepSeek R1 on a B300 server with 4 chips and 128 requests at once: the published total (row p316-bm-ix-ruler-bad), its part for prompts, and
the prompt length per request from the public server logs of both runs: 59.3 million prompt tokens for 1,536 requests before the repair, 11.4 million after it."""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"
PROMPT_PART = 1061                                   # tokens a second for each chip, result 407835
REQUESTS, BEFORE, AFTER = 1536, 59.3e6, 11.4e6       # prompt tokens that the server computed


def published(which):
    with (DATA / "benchmarks.csv").open(encoding="utf-8") as f:
        return float(next(r for r in csv.DictReader(f) if r["benchmark_id"] == f"p316-bm-ix-ruler-{which}")["throughput"])


def recount():
    bad, good = published("bad"), published("good"); factor = BEFORE / AFTER
    return dict(published=bad, prompt_before=round(BEFORE / REQUESTS), prompt_after=round(AFTER / REQUESTS), factor=round(factor, 2), counted_right=round(PROMPT_PART * factor + bad - PROMPT_PART), after_repair=good)


if __name__ == "__main__":
    print(recount())
