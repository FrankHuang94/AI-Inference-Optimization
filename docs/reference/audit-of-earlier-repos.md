# Audit of the earlier repositories

The two repositories written in June 2026 (`ai_inference_claude` and `vllm_sglang_claude`) contain no source links. We check a page before linking to it. This file records what was wrong or out of date, with a source for each correction. The earlier repositories are never edited.

**Status, 29 December 2026:** Session 1 checked the pages linked from the four sample pages, plus the passages listed below. The full audit is Session 2 work.

## Pages checked

| Page | Safe to link? | Read it for | Do not rely on |
|---|---|---|---|
| [ai_inference_claude: when speculative decoding fails](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/07_speculative_decoding/05_when_speculative_decoding_fails.md) | Yes, with the notes below | The list of failure modes | The 4 to 16 batch-size crossover |
| [vllm_sglang_claude: vLLM scheduler](https://github.com/FrankHuang94/vllm_sglang_claude/blob/HEAD/04_vllm_scheduler.md) | Yes, as history of the V0 engine | Why scheduling is hard; continuous batching | File paths, queues, settings and defaults |
| [vllm_sglang_claude: speculative decoding](https://github.com/FrankHuang94/vllm_sglang_claude/blob/HEAD/12_speculative_decoding.md) | **No** until section 12 is corrected | | All worked speedups |
| [vllm_sglang_claude: business and market](https://github.com/FrankHuang94/vllm_sglang_claude/blob/HEAD/20_business_market_and_ecosystem.md) | **No** | | Governance, contributor counts, who uses which engine |
| [ai_inference_claude: vLLM deep dive](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/08_serving_frameworks/01_vllm_deep_dive.md) | **No**, replaced by [3.1](../part-3-frameworks/deep-dives/3.01-vllm.md) | | Component names, defaults |

## Errors

| # | Where | What it says | What is right | Source |
|---|---|---|---|---|
| 1 | `vllm_sglang_claude/12_speculative_decoding.md`, sections 2.2 and 12 | Adds one bonus token to (1 − β^(K+1)) ÷ (1 − β). Gives 2.5×, 3.1× and 3.75× for its three examples | The formula already includes the bonus token. The three results should be **1.8×, 2.4× and 3.0×**. The page overstates speed by 27% to 38% | Equation 1 and Theorem 3.8, [arXiv 2211.17192](https://arxiv.org/abs/2211.17192); our [lab](../../labs/speculative-decoding/README.md) |
| 2 | Same page, section 2.2 | "β = 0.7, K = 4 … numerator ≈ 3.8 … ~2.7×" | Numerator 2.77, speed **1.98×**. The 3.8 comes from 1 + 4 × 0.7, which ignores that a miss ends the round | Same |
| 3 | `vllm_sglang_claude/20_…`, section 2 | vLLM is a graduated project of LF AI & Data, and contributors sign a CLA | It entered **incubation** there in 2024 and became a **PyTorch Foundation** hosted project on 7 May 2025. The repository uses a DCO sign-off | [PyTorch Foundation](https://pytorch.org/blog/press-release-pytorch-foundation-expands-welcomes-projects-vllm-deepspeed/); `DCO` file in vLLM v0.36.0 |
| 4 | Same page, section 2 | "200+" contributors | About 4,100 people in the git history on 29 December 2026, and already 740 on GitHub's count in January 2025 | Git history; [vLLM, January 2025](https://vllm.ai/blog/2025-01-10-vllm-2024-wrapped-2025-vision) |
| 5 | `ai_inference_claude/…/05_when_speculative_decoding_fails.md` | Gains usually vanish at a batch size of 4 to 16 | Too low as a rule. In one independent test a three-guess drafter still gained 1.21× at 128 requests; a 21-token tree lost by 64. The crossover depends on the method | [arXiv 2601.11580](https://arxiv.org/abs/2601.11580) |

## Out of date

| # | Where | Then | Now (vLLM v0.36.0, 25 December 2026) | Source |
|---|---|---|---|---|
| 6 | Both repositories | Scheduler in `vllm/core/scheduler.py` with a swapped queue; `--preemption-mode swap` | V0 engine deleted in v0.11.0 (4 October 2025). Swapping is gone; evicted requests are computed again | [V1 guide](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/usage/v1_guide.md) |
| 7 | Both | Block size 16 | Default **64** since v0.34.0 | [`cache.py`](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/vllm/config/cache.py#L201) |
| 8 | Both | Set `gpu_memory_utilization` to about 0.9 | Leave it unset. Default is 1.0 on NVIDIA and AMD, because memory is now measured after warm-up | [Tuning guide](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/configuration/optimization.md) |
| 9 | Both | Turn on chunked prefill and prefix caching | Both are on by default | [V1 guide](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/usage/v1_guide.md) |
| 10 | Both | Medusa is a supported vLLM method | Removed on 14 October 2026; absent from v0.33.0 on | [Commit 8530aed2b7](https://github.com/vllm-project/vllm/commit/8530aed2b7) |
| 11 | `ai_inference_claude`, speculative decoding files | EAGLE-2 and EAGLE-3 are the frontier | Block drafters (DFlash, DSpark, DFlash 2) and load-aware checking are in the main engines | [Card 2.7](../part-2-techniques/cards/2.07-speculative-decoding.md) |
| 12 | Both | Python overhead is vLLM's main weakness | Overlapped scheduling has been the default since v0.14.0 (January 2026) | [Release notes](https://github.com/vllm-project/vllm/releases/tag/v0.14.0) |

## Unverified numbers not carried over

- "Inference is 80% to 90% of total compute spend" (`vllm_sglang_claude/20_…`). No source given.
- API prices marked up "5 to 15 times" over compute cost (same page). No source given.
- The table saying which provider uses which engine (same page). No source given.
