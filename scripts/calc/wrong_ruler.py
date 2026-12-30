"""Page 3.16: what an InferenceX run of May 2026 did in truth. The tester built prompts that were about five times longer than it counted.

Inputs, for DeepSeek R1 on a B300 server with 4 chips and 128 requests at once: the published total (row p316-bm-ix-ruler-bad), its part for prompts, and
the prompt length per request from the public server logs of both runs: 59.3 million prompt tokens for 1,536 requests before the repair, 11.4 million after it.
data/calc/prompt_length_check.csv holds, for every result of DeepSeek R1 with SGLang on one server from January to July 2026 that has a server log, how many tokens the
server held for each request."""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"
PROMPT_PART = 1061                                   # tokens a second for each chip, result 407835
REQUESTS, BEFORE, AFTER = 1536, 59_289_728, 11_363_008       # prompt tokens that the server computed


def published(which):
    with (DATA / "benchmarks.csv").open(encoding="utf-8") as f:
        return float(next(r for r in csv.DictReader(f) if r["benchmark_id"] == f"p316-bm-ix-ruler-{which}")["throughput"])


def recount():
    bad, good = published("bad"), published("good"); factor = BEFORE / AFTER
    return dict(published=bad, prompt_before=round(BEFORE / REQUESTS), prompt_after=round(AFTER / REQUESTS), factor=round(factor, 2), counted_right=round(PROMPT_PART * factor + bad - PROMPT_PART), after_repair=good)


def too_long(limit=1.5):
    """Results whose requests were more than `limit` times longer than the tester said, and all results with a log."""
    with (DATA / "calc/prompt_length_check.csv").open(encoding="utf-8") as f:
        q = [float(r["tokens_in_memory_per_request"]) / float(r["prompt_tokens_stated"]) for r in csv.DictReader(f)]
    return sum(x > limit for x in q), len(q)


if __name__ == "__main__":
    print(recount(), too_long())
