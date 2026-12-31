# 2.19.2 DeepSeek: the V3/R1 inference system, with its arithmetic rebuilt

**Type:** case study 2.19.2 · **Checked:** 2026-12-29 · **Main source:** one company post, grade C · **Reading time:** 12 minutes

## The short version

- On 1 March 2025 DeepSeek published one full day of serving figures: tokens, machines, cost and what the tokens would have earned at list price. Few AI companies have shown this much.
- **The numbers hold together.** Cost and revenue rebuild exactly from their stated inputs. The published speeds and machine count also fit each other, within rounding.
- **The famous 545% is profit divided by cost.** As a normal gross margin it is 85%, and it covers GPU rent only. DeepSeek itself said real revenue was much lower.
- The lasting lesson is about software. The gain came from running the model, the cache and the network as one system.

## The organization and its workload

DeepSeek is a Chinese AI lab that trains open-weight models and serves them through a website, an app and an API. The figures cover V3 and R1 together, for the 24 hours from noon on 27 February 2025, Beijing time ([Day 6 post](https://github.com/deepseek-ai/open-infra-index/blob/56d86855fcf6e08fdfd45ce6280bd24322c93351/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md)).

| Stated for the day | Value |
|---|---|
| Input tokens | 608 billion, of which 342 billion came from the disk cache |
| Output tokens | 168 billion |
| Machines, eight H800 GPUs each | 226.75 on average, 278 at peak |
| Speed per machine | about 73,700 input tokens a second (cache hits included), or about 14,800 output tokens a second |
| Speed per user | 20 to 22 tokens a second |

## The constraint

DeepSeek-V3 has 671 billion parameters. Each token uses only 8 of the 256 specialist sub-networks, called *experts*, in each layer. That saves arithmetic but creates two problems. The experts fill GPU memory even when they sit idle, and each expert sees too few tokens at a time to run efficiently.

Export rules added a third. The H800 is the version of NVIDIA's H100 made for China. Its [links between GPUs inside a machine](https://arxiv.org/abs/2505.09343) run at 400 GB a second instead of 900, counting both directions. DeepSeek compensated with eight fast network cards per machine. That pushed the design toward spreading work across machines, where the cut did not apply.

## What they changed

![Diagram of DeepSeek's serving system: a prefill unit of 4 machines and a decode unit of 18 machines, joined by load balancers, above a shared disk cache that supplied 342 of 608 billion input tokens.](../../assets/svg/deepseek-architecture.svg)

**Figure 1. Reading and writing run on separate groups of machines, and a disk cache removes more than half of the reading.** Source: [DeepSeek Day 6 post](https://github.com/deepseek-ai/open-infra-index), 1 March 2025, redrawn; average machine counts are our calculation.

**Step 1. Split reading from writing.** *Prefill* reads the prompt; *decode* writes the answer. They need different settings, so each gets its own group of machines.

**Step 2. Spread the experts very thinly.** A decode unit shares one set of experts across 144 GPUs. Each GPU holds two routed experts and one shared expert per layer. The memory this frees goes to user requests, and each expert now collects tokens from many more users at once.

![Bar chart of memory per GPU. Experts take 49 GB when 16 GPUs share them, 26 GB with 32 GPUs and 8 GB with 144 GPUs, which leaves 17, 40 and 58 GB for requests.](../../assets/charts/deepseek-memory.svg)

**Figure 2. Going from 16 GPUs to 144 raises the memory left for requests from 17 GB to 58 GB.** Source: our calculation from the [published model dimensions](https://huggingface.co/deepseek-ai/DeepSeek-V3/blob/main/config.json) and the Day 6 post, February 2025 setup.

**Step 3. Hide the network.** Tokens must now travel to the GPU that holds their expert. DeepSeek splits each batch in two, so one half computes while the other half is in transit.

![Two timelines. With one batch the chip is idle while the network sends data. With two half-batches the chip computes one while the network carries the other.](../../assets/svg/deepseek-overlap.svg)

**Figure 3. Overlap turns network time from a stop into background work.** Source: DeepSeek Day 6 post, 1 March 2025, simplified.

**Step 4. Balance three ways.** One balancer evens out prompt work, one evens out cache use during writing, and one copies the busiest experts so that no GPU holds up the rest.

**Step 5. Keep old prompts on disk.** DeepSeek had [launched disk caching](https://api-docs.deepseek.com/news/news0802/) in August 2024. It credits its compact attention design for making this affordable: V3 stores [about 70 KB per token](https://arxiv.org/abs/2505.09343), against 516 KB for Llama 3.1 405B.

**Step 6. Give machines back at night.** Demand falls overnight, so the machines move to research and training.

![Step chart of machines in use. It holds at 278 from noon to midnight, falls to about 68 between 3:30 and 6:30, and returns to 278 by 8:30.](../../assets/charts/deepseek-nodes.svg)

**Figure 4. Handing machines back at night cut the bill by 18%.** Source: steps read by eye from the chart in the Day 6 post, 1 March 2025.

Had all 278 machines run all day, the cost would have been $106,752 and the margin 81% instead of 84.5%. The saving is real but modest. It also needs other work for the idle machines, which most providers do not have.

## Techniques used

| Technique | Role here |
|---|---|
| 2.2 Efficient attention | Latent attention shrinks the cache per token |
| 2.3 and 2.5 Prefix caching and offloading | 56% of input read from disk |
| 2.6 Quantization | 8-bit weights and expert traffic; attention stays in 16-bit |
| 2.8 Prefill and decode split | Separate groups with different settings |
| 2.9 and 2.10 Expert serving and parallelism | 32 GPUs per prefill unit, 144 per decode unit |
| [2.7 Speculative decoding](../cards/2.07-speculative-decoding.md) | V3 ships with a head that guesses the next token. A later paper reports 1.8 times the generation speed. The Day 6 post does not say whether it was switched on |

## Results

| Claim | Conditions | Grade |
|---|---|---|
| 14,800 output tokens a second per machine | V3 and R1, eight H800s, 8-bit, live traffic, 24-hour average, 20 to 22 tokens a second per user, 4,989 tokens of cached context | C |
| $87,072 daily cost | $2 per GPU-hour assumed; rent only | C |
| $562,027 theoretical revenue | Every token billed at R1 list price | D: hypothetical |
| 50,302 input and 17,373 output tokens a second per machine | [LMSYS replication](https://www.lmsys.org/blog/2025-05-05-large-scale-ep/), 5 May 2025: SGLang, eight H100s, 4,000-token prompts, 128 requests per GPU, 72 GPUs for decode, multi-token prediction imitated. The engine's makers ran the test; its version is not stated | D |

![Two bar charts comparing DeepSeek's live average, DeepSeek's lab profile and the SGLang replication for prefill and decode speed per machine.](../../assets/charts/deepseek-replication.svg)

**Figure 5. An outside team with open code got close, which makes the claimed level believable.** Source: LMSYS Org, 5 May 2025. Hardware and load differ, so only the general level is comparable.

The live reading speed in Figure 5 is about 32,200 tokens a second, because it leaves out tokens served from cache. That is half of DeepSeek's own lab rate. Our reading is that real traffic explains much of the gap: uneven prompts, spare capacity and imperfect balance. DeepSeek does not say.

## Checking the arithmetic

**Cost.** 226.75 machines × 8 GPUs × 24 hours × $2 = **$87,072**. Exact match.

**Revenue.** 342 billion × $0.14 + 266 billion × $0.55 + 168 billion × $2.19, all per million = **$562,100**. That is $73 above the stated figure, which is rounding.

**Machines.** Daily tokens divided by stated speeds give 95.5 prefill machines and 131.4 decode machines. The total is 226.9, against 226.75 stated. This is a consistency check, not independent proof, because an average speed is itself tokens divided by machine time. It does tell us two things DeepSeek did not say. The published speeds are all-day averages, not peaks. And about 42% of the machines were reading while 58% were writing.

![Two bars. Tokens divided by stated speed gives 95.5 prefill plus 131.4 decode machines, 226.9 in total. The stated average is 226.75.](../../assets/charts/deepseek-reconcile.svg)

**Figure 6. The published numbers fit each other, and imply a 42 to 58 split between reading and writing.** Source: our calculation from the Day 6 post, 1 March 2025; script in `scripts/calc/deepseek_day.py`.

**Memory.** This is a plausibility test, since DeepSeek published no figure to match. At 20 to 22 tokens a second, each decode GPU serves 84 to 93 users at once. Their caches need 29 to 32 GB, and the model needs about 22 GB. That fits in 80 GB with room to spare.

**The margin.** Profit over cost is 5.45, hence "545%". Profit over revenue is 84.5%. Two assumptions carry it: GPUs at $2 an hour, and every token billed at R1 prices.

![Line chart of margin against GPU rent. At $2 an hour margin is 85% at R1 prices and 69% at V3 prices. It reaches zero at $12.91 and $6.44.](../../assets/charts/deepseek-margin.svg)

**Figure 7. At V3 prices the same day would show a 69% margin, before any free usage.** Source: our model from the Day 6 post and DeepSeek's [V3](https://api-docs.deepseek.com/news/news1226/) and [R1](https://api-docs.deepseek.com/news/news250120/) price notes, December 2024 and January 2025.

The unit costs are more useful than the margin. At $2 per GPU-hour, writing a million tokens cost **$0.30** and computing a million uncached input tokens cost **$0.14**. R1 list prices were $2.19 and $0.55.

![Two stacked bars. Cached input is 44% of tokens and 9% of theoretical revenue; computed input is 34% and 26%; output is 22% and 65%.](../../assets/charts/deepseek-tokens-money.svg)

**Figure 8. Output was 22% of the tokens and 65% of the theoretical revenue.** Source: Day 6 post, 1 March 2025; R1 prices of 20 January 2025.

## What was not disclosed

- Actual revenue, and the split between paying and free users, or between V3 and R1.
- What DeepSeek really pays for GPUs. The $2 is a rental assumption.
- Staff, networking, storage and spare capacity. None is in the cost.
- Waiting time before the first word, and how often requests slowed or failed.
- Whether multi-token prediction was running. A July 2026 paper says that DeepSeek had used the one-token version in production, without a date ([card 2.7](../cards/2.07-speculative-decoding.md)).

## What others could and could not copy

**Could copy.** DeepSeek released the [kernels, network library and balancer](https://github.com/deepseek-ai/open-infra-index) that week. SGLang matched the general level within ten weeks. By December 2025 vLLM's team reported [2,200 tokens a second per H200 GPU](https://vllm.ai/blog/2025-12-17-large-scale-serving), or about 17,600 per machine, with the same pattern on a newer chip (project post, grade C).

**Could not copy.** DeepSeek chose the model's shape and the serving system together. It has enough traffic to keep 144-GPU units full, and research work to absorb idle nights. A provider with ten customers and ten models has neither. The engine itself also stayed private for twenty months. DeepSeek said it was a [heavily changed early fork of vLLM](https://github.com/deepseek-ai/open-infra-index/blob/56d86855fcf6e08fdfd45ce6280bd24322c93351/OpenSourcing_DeepSeek_Inference_Engine/README.md), too tied to its own systems to release. In October 2026 it opened a successor, DeepInfer. That release [leaves out](https://github.com/deepseek-ai/DeepInfer/blob/cdd32f0ce5827ccdb817745d961d27c5353ec61e/README.md) the cache store, the load balancer and part of the split.

**What came next.** DeepSeek kept shrinking the cache. Its September 2026 paper on V4.1-Flash, a smaller model, reports [890 bytes per token](https://arxiv.org/abs/2609.19969) for the part of the cache that must stay in GPU memory. The same part is what DeepSeek keeps on disk between visits. V3 needed 70 KB, about 79 times as much. The two are not quite like for like, because V4.1 also packs the cache into smaller numbers. Its [current price list](https://api-docs.deepseek.com/quick_start/pricing/) charges 97% less for a cached token than for a new one on V4-Pro. In the R1 price list the discount was 75%.

## The lesson

The nearest semiconductor comparison is a foundry that designs the process and the product together. Utilization matters as much as peak speed, and most of the advantage sits in integration. The comparison fails in one place: DeepSeek published the recipe, and rivals rebuilt much of it in weeks, not years.

For anyone reading a margin claim, ask three questions. Is it profit over cost or profit over revenue? Were all tokens really paid for? Who pays for the idle hours?

## Related pages

- [Speculative decoding and multi-token prediction](../cards/2.07-speculative-decoding.md)
- [vLLM deep dive](../../part-3-frameworks/deep-dives/3.01-vllm.md), the engine DeepSeek's own system grew from
- [Evidence rules](../../reference/evidence-rules.md)

## Sources

- [C] DeepSeek (2025-03-01). Day 6: DeepSeek-V3/R1 inference system overview. <https://github.com/deepseek-ai/open-infra-index>
- [C] DeepSeek (2025-04-14). The path to open-sourcing the DeepSeek inference engine. <https://github.com/deepseek-ai/open-infra-index>
- [B] DeepSeek-AI (2024). DeepSeek-V3 technical report. <https://arxiv.org/abs/2412.19437>
- [B] Zhao et al. (2025). Insights into DeepSeek-V3 (ISCA 2025). <https://arxiv.org/abs/2505.09343>
- [D] LMSYS Org (2025-05-05). Deploying DeepSeek on 96 H100 GPUs. <https://www.lmsys.org/blog/2025-05-05-large-scale-ep/>
- [B] DeepSeek-AI (2026-09-17). DeepSeek-V4.1-Flash. <https://arxiv.org/abs/2609.19969>
- [A] DeepSeek price notes: 2024-08-02, 2024-12-26, 2025-01-20 and the current page. <https://api-docs.deepseek.com/quick_start/pricing/>
