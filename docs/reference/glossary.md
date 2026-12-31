# Glossary

**Type:** reference · **Checked:** 2026-12-31 · **Question:** what does this word mean, in one plain sentence? · **Reading time:** for looking up

## The short version

- **390 words**, each in plain English. The page behind each is where the idea is used, often in plainer words.
- [Chips by name](#chips-by-name): which one is newer, which one is a rack, and what an hour costs.
- Our own words beside the trade words are listed on [page 0.1](../part-0-start-here/0.1-one-page-map.md).
- Some words mean two things. Kernel, router, foundry and Triton are the usual traps; the entry says so.
- Words in capital letters stand under their letters: TTFT is under "Time to first token".

## Where the words belong

![Request path from question to answer, with the words of this glossary placed where they are used: tokens and gateway at the entrance, scheduler and batch in the engine, KV cache beside it, kernels and chips below, and the measures of speed at the exit.](../assets/svg/glossary-path.svg)

**Figure 1. The words follow the request, from the text that comes in to the money.** Source: this repo, `data/glossary.csv`, December 2026.

## Chips by name

By maker, and from old to new. A rack is one machine of many chips.

| Name | Maker and date | What it is | Fast memory of one chip | Rent by the hour |
|---|---|---|---|---|
| A100 | NVIDIA, announced November 2020 | One chip, the generation before the H100. Here with 80 GB; the first version of May 2020 had 40 | 80 GB |  |
| H100 | NVIDIA, announced March 2022 | One chip, sold in servers of eight | 80 GB | $3.88 |
| H800 | NVIDIA | An H100 for China with slower links between the chips | | |
| H200 | NVIDIA, announced November 2023 | An H100 with 1.76 times the memory | 141 GB | $4.35 |
| B200 | NVIDIA, announced March 2024 | One chip of the next generation, sold in servers of eight. NVIDIA's first with numbers in 4 bits that have a floating point | 180 GB | $7.50 |
| GB200 | NVIDIA, announced March 2024 | The generation of the B200 as a rack: 72 chips that work as one machine | 186 GB |  |
| B300 | NVIDIA, announced March 2025 | A B200 with half as much memory again: 288 GB built in against 192 (of these 180 can be used) | 288 GB | $9.00 |
| GB300 | NVIDIA, announced March 2025 | The same rack with the chip of the B300 | 288 GB | $15.86 |
| Rubin (Vera Rubin) | NVIDIA, announced January 2026 | The generation after that, again 72 chips in a rack | 288 GB |  |
| Groq 3 (LPX) | NVIDIA, announced March 2026 | A chip with memory only on the chip itself. Many of them write for one model, beside a rack of NVIDIA's | 0.5 GB |  |
| MI300X | AMD, on sale December 2023 | One chip, sold in servers of eight | 192 GB |  |
| MI355X | AMD, on sale June 2025 | One chip, sold in servers of eight. Rival of the B200 and B300 | 288 GB |  |
| MI455X | AMD, on sale July 2026 | The chip of AMD's first rack of 72 | 432 GB |  |
| TPU 7x (Ironwood) | Google, announced April 2025 | Google's own chip, for rent in its cloud | 192 GB |  |
| Trainium3 | AWS, on sale December 2025 | Amazon's own chip, for rent in its cloud | 144 GB |  |
| WSE-3 | Cerebras, announced March 2024 | A whole wafer as one chip | 44 GB |  |
| Ascend 950DT | Huawei, announced September 2025 | Huawei's chip for writing. A sister chip reads | 144 GB |  |

Rents are the middle of public price lists on 20 December 2026 (American Compute, grade C; for the GB300 only four sellers). Blank: we have no such count. More on [page 3.18](../part-3-frameworks/3.18-hardware.md). Source: `data/hardware_generations.csv`.

## The words

### A

- **Ablation.** Switching one part off to see what it brings. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **Accelerator.** Any chip made to speed up one kind of calculation. ([3.18](../part-3-frameworks/3.18-hardware.md))
- **Acceptance rate.** The share of guesses that the large model keeps. ([2.7](../part-2-techniques/cards/2.07-speculative-decoding.md))
- **Accuracy loss.** What a smaller format costs in right answers. Short tests often miss it. ([2.6](../part-2-techniques/cards/2.06-quantization.md))
- **Activation.** The numbers that flow through a model during a calculation, as against the fixed weights. ([2.6](../part-2-techniques/cards/2.06-quantization.md))
- **Active parameters.** The weights that one token really uses. They set the speed; all weights set the memory. ([2.9](../part-2-techniques/cards/2.09-moe-serving.md))
- **Agent.** A program that lets a model work in a loop: think, use a tool, read the result, go on. ([1.5](../part-1-foundations/1.5-workloads.md))
- **Agent loop.** The cycle of an agent's work: think, use a tool, read the result, go on. A task takes from a few rounds to hundreds. ([1.5](../part-1-foundations/1.5-workloads.md))
- **AgentX.** The test of InferenceX with recorded coding sessions. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **AI-written kernel.** A kernel written by a model and checked by tests. ([2.16](../part-2-techniques/cards/2.16-ai-written-inference.md))
- **AlphaEvolve.** Google's system in which a model improves programs step by step. ([2.16](../part-2-techniques/cards/2.16-ai-written-inference.md))
- **Annual recurring revenue.** Yearly value of running contracts. Loosely used. Short: ARR. ([4.6.1](../part-4-companies/case-studies/01-valuations.md))
- **API.** A fixed way for one program to ask another. Models are sold through one. ([0.2](../part-0-start-here/0.2-life-of-one-request.md))
- **Artificial Analysis.** A site that measures sellers of models. Its terms forbid automated reading. ([4.1](../part-4-companies/4.01-market-map.md))
- **Assembly.** The lowest language that people write, one line for each instruction of a chip. ([3.9](../part-3-frameworks/layers/3.09-kernels.md))
- **Asset purchase.** Buying parts of a firm and not the firm. ([4.8](../part-4-companies/4.08-deals.md))
- **Attention.** The step in which each token looks back at all earlier ones and takes what it needs. ([1.1](../part-1-foundations/1.1-prefill-and-decode.md))
- **Attention head.** One of many parallel lookers in a layer. Each learns to look for something else. ([2.2](../part-2-techniques/cards/2.02-efficient-attention.md))
- **Attention sink.** The first few tokens, which a model uses as an anchor. If they are dropped, it fails. ([2.4](../part-2-techniques/cards/2.04-kv-cache-compression.md))
- **Autoregressive.** Each new token depends on all before it. That is why writing cannot simply be done at once. ([1.1](../part-1-foundations/1.1-prefill-and-decode.md))
- **Autoscaling.** Adding and removing servers with the traffic. ([3.11](../part-3-frameworks/layers/3.11-orchestration-routing.md))
- **Autotuning.** Trying many settings by machine and keeping the fastest. ([2.16](../part-2-techniques/cards/2.16-ai-written-inference.md))
- **AWQ.** A method that protects the 1% of weights that matter most. ([2.6](../part-2-techniques/cards/2.06-quantization.md))

### B

- **Backlog.** Orders that are signed and still to be delivered. ([4.1](../part-4-companies/4.01-market-map.md))
- **Backpressure.** Slowing the senders when the servers are full. ([2.11](../part-2-techniques/cards/2.11-scheduling-routing.md))
- **Bandwidth.** How much data can be moved in a second. ([1.2](../part-1-foundations/1.2-memory-bandwidth-roofline.md))
- **Bare metal.** Renting the machine without any software on it. ([4.1](../part-4-companies/4.01-market-map.md))
- **Baseline.** What a gain is compared with. The first question to ask. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **Batch.** Several requests that a chip handles together. ([1.4](../part-1-foundations/1.4-batching-speed-cost.md))
- **Batch discount.** The lower price for work that may wait, usually half. ([5.2](../part-5-economics/5.2-prices.md))
- **Batch job.** Work that may wait for hours, such as sorting a million documents overnight. Sold at about half the price. ([1.5](../part-1-foundations/1.5-workloads.md))
- **Batch size.** How many requests share a step. More means cheaper and slower for each user. ([1.4](../part-1-foundations/1.4-batching-speed-cost.md))
- **Bedrock.** Amazon's service for models of many makers. ([4.4.2](../part-4-companies/profiles/02-clouds.md))
- **Benchmark.** A fixed test that allows a comparison. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **Bit.** The smallest unit of information. A weight in 16 bits needs twice the room of one in 8. ([2.6](../part-2-techniques/cards/2.06-quantization.md))
- **Blended price.** One average of the prices for new, cached and written text. It depends on the mix, so ask for it. ([5.2](../part-5-economics/5.2-prices.md))
- **Bookings.** Orders signed, delivered or not. ([4.6.1](../part-4-companies/case-studies/01-valuations.md))
- **Break-even.** The point at which two ways cost the same. ([5.6](../part-5-economics/5.6-build-rent-buy.md))
- **Bring your own cloud.** The seller's software runs in the customer's own cloud account. ([4.1](../part-4-companies/4.01-market-map.md))

### C

- **Cache-aware routing.** Sending a request to the server that already holds its text. ([2.11](../part-2-techniques/cards/2.11-scheduling-routing.md))
- **CacheBlend.** A method of LMCache's makers to reuse text from the middle of a prompt. ([2.3](../part-2-techniques/cards/2.03-prefix-caching.md))
- **Cache discount.** How much cheaper cached text is, often 90%. ([2.19.5](../part-2-techniques/case-studies/05-prompt-caching-pricing.md))
- **Cached token.** A token of the prompt that was read before, so that its notes can be reused. Cheapest of all. ([2.3](../part-2-techniques/cards/2.03-prefix-caching.md))
- **Cache hit rate.** The share of prompt tokens that need not be read again because their notes were kept. Above 90% with coding agents. ([2.3](../part-2-techniques/cards/2.03-prefix-caching.md))
- **Cache tier.** One shelf in the order chip memory, server memory, drive, network store. Each is larger and slower than the one before. ([2.5](../part-2-techniques/cards/2.05-kv-cache-offloading.md))
- **Calibration.** Running some example text to find good scales for rounding. ([2.6](../part-2-techniques/cards/2.06-quantization.md))
- **Capital expenditure.** Money spent on machines and buildings. Short: capex. ([5.5](../part-5-economics/5.5-demand.md))
- **Cascade.** Asking a small model first and a large one only if needed. ([2.12](../part-2-techniques/cards/2.12-model-routing-cascades.md))
- **Chain of thought.** The written steps between question and answer. ([2.18.11](../part-2-techniques/breakthroughs/11-reasoning-agents.md))
- **Chat template.** The pattern in which a model expects roles and turns. If it is wrong, answers get worse. ([2.15](../part-2-techniques/cards/2.15-structured-output-agents.md))
- **Chiplet.** One of several small chips in one package. ([3.18](../part-3-frameworks/3.18-hardware.md))
- **Chunked prefill.** Reading a long prompt in pieces, between the words that others are waiting for. ([2.11](../part-2-techniques/cards/2.11-scheduling-routing.md))
- **Closed loop, open loop.** Two ways of testing: a new request only after an answer, or on a fixed clock. They give different results. ([3.16](../part-3-frameworks/3.16-measuring-performance.md))
- **Coding agent.** An agent that reads and changes program code. Claude Code, Codex and Cursor are examples. ([2.19.6](../part-2-techniques/case-studies/06-coding-agent-traffic.md))
- **Cog.** Replicate's program for packing a model. ([4.6.7](../part-4-companies/case-studies/07-lost-lead.md))
- **Cold start.** The time from "off" to the first answer. A minute or more for a large model. ([3.11](../part-3-frameworks/layers/3.11-orchestration-routing.md))
- **Collective operation.** A step in which all chips exchange results. Often the brake in a large group. ([2.10](../part-2-techniques/cards/2.10-parallelism-rack-scale.md))
- **Commit.** One accepted change in the history of a program. ([3.0](../part-3-frameworks/3.00-history.md))
- **Commodity.** A product that is the same from every seller, so only the price counts. ([4.1](../part-4-companies/4.01-market-map.md))
- **Company claim.** A number that only the seller has measured. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **Compiler.** A program that turns a program or model into fast instructions for one chip. ([3.8](../part-3-frameworks/layers/3.08-compilers.md))
- **Compute-bound.** Arithmetic is the limit. True for reading prompts. ([1.2](../part-1-foundations/1.2-memory-bandwidth-roofline.md))
- **Compute commitment.** A promise to rent chips for a sum over years. ([4.1](../part-4-companies/4.01-market-map.md))
- **Compute margin.** Sales less the cost of running models, often for paying users only. Not comparable with the gross margin. ([5.3](../part-5-economics/5.3-margins.md))
- **Conductor.** Our word for the software above many engines, such as Dynamo or llm-d. Trade word: orchestrator. ([3.15](../part-3-frameworks/3.15-comparison-guide.md))
- **Container.** A program packed with all it needs, so that it runs anywhere. ([3.11](../part-3-frameworks/layers/3.11-orchestration-routing.md))
- **Context.** All text that the model can see at the moment. ([1.3](../part-1-foundations/1.3-kv-cache.md))
- **Context window.** The longest text that a model can take in, counted in tokens. ([1.3](../part-1-foundations/1.3-kv-cache.md))
- **Continuous batching.** Requests join and leave at every step, so no seat stays empty. ([2.18.2](../part-2-techniques/breakthroughs/02-continuous-batching.md))
- **Copy-on-write.** Two requests share one page of notes until one of them changes it. ([2.18.4](../part-2-techniques/breakthroughs/04-pagedattention.md))
- **Cost of revenue.** The direct costs in the accounts. Firms draw the line differently. ([5.3](../part-5-economics/5.3-margins.md))
- **CPU.** The ordinary processor of a computer. It feeds the GPU, plans, and moves data. ([1.2](../part-1-foundations/1.2-memory-bandwidth-roofline.md))
- **CUDA.** NVIDIA's language and tools for its chips. ([3.9](../part-3-frameworks/layers/3.09-kernels.md))
- **CUTLASS.** NVIDIA's open building blocks for the fastest kernels. ([3.9](../part-3-frameworks/layers/3.09-kernels.md))

### D

- **Data center.** A building full of servers with power and cooling. ([5.1](../part-5-economics/5.1-cost-per-token.md))
- **Data parallelism.** Several full copies of a model, each with its own requests. ([2.10](../part-2-techniques/cards/2.10-parallelism-rack-scale.md))
- **Data residency.** The promise that data stay in one country. ([4.1](../part-4-companies/4.01-market-map.md))
- **Day-zero support.** An engine runs a new model on the day it comes out. It may still need repairs for weeks. ([3.19.5](../part-3-frameworks/case-studies/05-day-zero-support.md))
- **Decode.** Writing the answer, one token after the other. Here memory speed is the limit. ([1.1](../part-1-foundations/1.1-prefill-and-decode.md))
- **Dedicated deployment.** Chips that run only one customer's model. ([5.4](../part-5-economics/5.4-business-models.md))
- **DeepInfer.** The core of DeepSeek's engine, opened in October 2026. ([4.7](../part-4-companies/4.07-in-house-teams.md))
- **Denoising step.** One pass in which a picture model cleans up noise. Fewer passes mean a faster picture. ([2.14](../part-2-techniques/cards/2.14-multimodal-media.md))
- **Depreciation.** Spreading the price of a machine over its years of use. ([5.1](../part-5-economics/5.1-cost-per-token.md))
- **Design house.** A firm that designs chips and has no factory. ([6.1](../part-6-synthesis/6.1-value-capture.md))
- **Design software.** The tools with which chips are designed. Three firms sell most of them. ([6.1](../part-6-synthesis/6.1-value-capture.md))
- **Diffusers.** The most used open library for picture models. ([3.13](../part-3-frameworks/layers/3.13-media-frameworks.md))
- **Diffusion model.** A model that makes a picture by cleaning up noise in several passes. ([2.14](../part-2-techniques/cards/2.14-multimodal-media.md))
- **Disaggregation.** Another word for splitting reading from writing. ([2.8](../part-2-techniques/cards/2.08-prefill-decode-split.md))
- **Distillation.** Training a small model on the answers of a large one. ([2.13](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md))
- **Draft model.** The small helper that guesses. ([2.7](../part-2-techniques/cards/2.07-speculative-decoding.md))
- **DRAM.** The ordinary working memory of a computer. ([2.5](../part-2-techniques/cards/2.05-kv-cache-offloading.md))

### E

- **EAGLE.** A family of guessers that use the inner state of the large model. ([2.7](../part-2-techniques/cards/2.07-speculative-decoding.md))
- **Elasticity.** How strongly demand grows when the price falls. Above 1 total spending rises. ([5.5](../part-5-economics/5.5-demand.md))
- **Embedding.** Text turned into a list of numbers, so that similar texts lie close together. ([4.1](../part-4-companies/4.01-market-map.md))
- **Encoder.** The part of a model that turns a picture or sound into tokens. ([2.14](../part-2-techniques/cards/2.14-multimodal-media.md))
- **Endpoint.** The address behind which a model answers. ([4.1](../part-4-companies/4.01-market-map.md))
- **Epoch AI.** A research group that measures models and the price of their answers. ([5.2](../part-5-economics/5.2-prices.md))
- **Eviction.** Throwing out old notes when the memory is full. ([2.3](../part-2-techniques/cards/2.03-prefix-caching.md))
- **Evidence grade.** This repo's mark for proof, from A (independent test or public record) to E (press report or estimate). [The rules](evidence-rules.md).
- **Expert.** One of the many small blocks in a mixture-of-experts model. ([2.9](../part-2-techniques/cards/2.09-moe-serving.md))
- **Expert parallelism.** Spreading the experts of one model over many chips. ([2.9](../part-2-techniques/cards/2.09-moe-serving.md))
- **Expert pruning.** Removing whole experts from a model. ([2.13](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md))
- **Explicit caching.** The customer marks which part of the prompt is to be stored. ([2.3](../part-2-techniques/cards/2.03-prefix-caching.md))

### F

- **Fallback.** Switching to another seller or model when one fails. ([4.3.16](../part-4-companies/deep-dives/openrouter.md))
- **Few-step model.** A picture model trained to need only one to eight passes instead of about fifty. ([2.14](../part-2-techniques/cards/2.14-multimodal-media.md))
- **Fine-tuning.** Training a finished model a little further with one's own examples. ([4.5.1](../part-4-companies/comparisons/01-baseten-fireworks-together.md))
- **Firecracker.** Amazon's open program for very small virtual machines. ([3.12](../part-3-frameworks/layers/3.12-structured-output-runtimes.md))
- **FlashAttention.** A kernel for attention that avoids trips to slow memory. The idea is in every large engine. ([2.18.3](../part-2-techniques/breakthroughs/03-flashattention.md))
- **FlashInfer.** A library of kernels made for serving. ([3.9](../part-3-frameworks/layers/3.09-kernels.md))
- **Flex tier.** Cheaper service that may be slow or refused. ([4.5.1](../part-4-companies/comparisons/01-baseten-fireworks-together.md))
- **Floating point.** Numbers with a movable point, for very large and very small values. ([2.6](../part-2-techniques/cards/2.06-quantization.md))
- **FLOP.** One calculation with numbers that have a movable point. ([1.2](../part-1-foundations/1.2-memory-bandwidth-roofline.md))
- **Fork.** A private or separate copy of a program that goes its own way. ([3.0](../part-3-frameworks/3.00-history.md))
- **Foundry (chips).** A factory that makes chips for others. ([6.1](../part-6-synthesis/6.1-value-capture.md))
- **Foundry (Microsoft).** Microsoft's service for models of many makers. ([4.4.2](../part-4-companies/profiles/02-clouds.md))
- **FP16, BF16.** The two usual 16-bit formats. The second covers a wider range and is less exact. ([2.6](../part-2-techniques/cards/2.06-quantization.md))
- **FP4, NVFP4.** Floating point in 4 bits, with shared scales for small groups of numbers. NVFP4 is NVIDIA's. ([2.6](../part-2-techniques/cards/2.06-quantization.md))
- **FP8.** Floating point in 8 bits. The usual format of open models on newer chips. ([2.6](../part-2-techniques/cards/2.06-quantization.md))
- **Fragmentation.** Memory that is free but cut into useless gaps. ([2.18.4](../part-2-techniques/breakthroughs/04-pagedattention.md))
- **Frontier model.** One of the most capable models of its day, usually from a few large labs. ([4.7](../part-4-companies/4.07-in-house-teams.md))
- **Fusion.** Joining several steps into one, so that data need not go back to memory. ([2.1](../part-2-techniques/cards/2.01-kernels-compilers-graph.md))

### G

- **Gateway.** One address in front of many sellers, with one bill and one set of rules. ([4.1](../part-4-companies/4.01-market-map.md))
- **Generation.** The making of an answer. Another word for writing or decoding. ([1.1](../part-1-foundations/1.1-prefill-and-decode.md))
- **GGUF.** The file format of llama.cpp for shrunken models. ([3.7](../part-3-frameworks/deep-dives/3.07-llama-cpp-local.md))
- **Goodput.** Work that meets the promised speed. Late answers do not count. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **Goodwill.** The part of a purchase price that no single item explains. ([4.8](../part-4-companies/4.08-deals.md))
- **GPT-Ada.** An OpenAI model that writes kernels. Its results of December 2026 cannot be repeated by outsiders yet. ([2.16](../part-2-techniques/cards/2.16-ai-written-inference.md))
- **GPTQ.** A method of 2022 that rounds weights to 4 bits in one pass. ([2.6](../part-2-techniques/cards/2.06-quantization.md))
- **GPU.** A chip with thousands of small calculators that work at the same time. The usual machine for AI. ([1.2](../part-1-foundations/1.2-memory-bandwidth-roofline.md))
- **Grammar.** The rules of a required form. The engine blocks every token that would break them. ([2.15](../part-2-techniques/cards/2.15-structured-output-agents.md))
- **Graph.** A model written as a net of calculation steps. ([2.1](../part-2-techniques/cards/2.01-kernels-compilers-graph.md))
- **Greedy decoding.** Always taking the most likely next token. ([2.7](../part-2-techniques/cards/2.07-speculative-decoding.md))
- **Gross and net revenue.** Sales through a cloud can be counted in full or only one's own share. ([5.3](../part-5-economics/5.3-margins.md))
- **Gross margin.** What is left of sales after the direct costs. For a host mainly the rent of chips. ([5.3](../part-5-economics/5.3-margins.md))
- **Grouped-query attention.** Groups of heads share one set of keys and values. The usual form in open models of 2023 and 2024, today mostly one part of a mix. ([2.2](../part-2-techniques/cards/2.02-efficient-attention.md))
- **Guessing ahead.** Our word for speculative decoding. ([2.7](../part-2-techniques/cards/2.07-speculative-decoding.md))

### H

- **Harness.** The program around a model that runs an agent's loop. ([2.19.6](../part-2-techniques/case-studies/06-coding-agent-traffic.md))
- **HBM.** High-bandwidth memory: stacks of memory right beside the chip. Its speed sets how fast a model can write. ([1.2](../part-1-foundations/1.2-memory-bandwidth-roofline.md))
- **Hot kernel.** A kernel in which much of the time is spent. ([3.9](../part-3-frameworks/layers/3.09-kernels.md))
- **Hugging Face.** The library in which most open models lie. ([4.4.3](../part-4-companies/profiles/03-platforms.md))
- **Hybrid model.** A model that mixes full attention with cheaper layers. ([2.2](../part-2-techniques/cards/2.02-efficient-attention.md))

### I

- **Implicit caching.** The seller finds repeated beginnings by itself. ([2.3](../part-2-techniques/cards/2.03-prefix-caching.md))
- **Inference.** Running a finished model to get an answer. Training makes the model, inference uses it. ([0.1](../part-0-start-here/0.1-one-page-map.md))
- **Inference engine.** The program that runs a model for many users at once. vLLM and SGLang are the best-known open ones. ([3.1](../part-3-frameworks/deep-dives/3.01-vllm.md))
- **InferenceX.** A public site that tests chips and engines all the time. Once called InferenceMAX. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **InfiniBand.** A fast network between servers, often used for AI. ([2.10](../part-2-techniques/cards/2.10-parallelism-rack-scale.md))
- **INT8, INT4.** Whole numbers in 8 or 4 bits. ([2.6](../part-2-techniques/cards/2.06-quantization.md))
- **Interactivity.** Another word for the speed at which text runs for one reader. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **Inter-token latency.** The pause between two words of an answer. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))

### J

- **JAX.** Google's library for building and training models. ([3.14](../part-3-frameworks/layers/3.14-one-framework-many-chips.md))
- **Jevons paradox.** Cheaper use of a resource can raise its total use. Named after the economist W. Stanley Jevons, who wrote on coal in 1865. ([5.5](../part-5-economics/5.5-demand.md))
- **JSON.** A simple text form for data that programs can read. ([2.15](../part-2-techniques/cards/2.15-structured-output-agents.md))

### K

- **Kernel.** A small program for one calculation on one kind of chip. The word has another meaning in operating systems. ([3.9](../part-3-frameworks/layers/3.09-kernels.md))
- **KernelBench.** A test for how well models write kernels. ([2.16](../part-2-techniques/cards/2.16-ai-written-inference.md))
- **Kernel launch.** Each start of a small program on the chip. Many starts cost time. ([2.1](../part-2-techniques/cards/2.01-kernels-compilers-graph.md))
- **Knowledge transfer.** What a small model, the student, takes over from a large one, the teacher. ([2.13](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md))
- **Kubernetes.** The usual open program for running containers on many machines. ([3.11](../part-3-frameworks/layers/3.11-orchestration-routing.md))
- **KV cache.** The notes that a model keeps about every token it has read. Without them it would read all text again for each new word. ([1.3](../part-1-foundations/1.3-kv-cache.md))
- **KV cache hit.** A request whose beginning is already in the notes. ([2.3](../part-2-techniques/cards/2.03-prefix-caching.md))
- **KV compression.** Making the notes smaller after they were written, by fewer bits or fewer tokens. ([2.4](../part-2-techniques/cards/2.04-kv-cache-compression.md))
- **KV offloading.** Moving notes out of the chip's memory to the processor, to a drive or to another machine. ([2.5](../part-2-techniques/cards/2.05-kv-cache-offloading.md))
- **KV transfer.** Sending the notes from the reading to the writing machines. ([2.8](../part-2-techniques/cards/2.08-prefill-decode-split.md))

### L

- **Large language model.** A model that predicts the next token of a text and can therefore answer, translate and write code. ([0.1](../part-0-start-here/0.1-one-page-map.md))
- **Latency.** How long one has to wait. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **Layer.** One of many equal floors in a model. The text passes through all of them, 30 to 100 in large models. ([1.1](../part-1-foundations/1.1-prefill-and-decode.md))
- **License.** The rules under which a program or a model may be used. ([4.6.2](../part-4-companies/case-studies/02-open-source-to-company.md))
- **License and hire.** A buyer pays for the right to a technology and hires its people. The firm stays behind. ([4.8](../part-4-companies/4.08-deals.md))
- **Linear attention.** Attention that keeps a fixed state instead of notes that grow. ([2.2](../part-2-techniques/cards/2.02-efficient-attention.md))
- **List price.** The public price. Large customers often pay less. ([5.2](../part-5-economics/5.2-prices.md))
- **LiteLLM.** A free gateway that firms run themselves. ([4.4.4](../part-4-companies/profiles/04-agents-gateways-local.md))
- **llama.cpp.** The open engine for private computers. ([3.7](../part-3-frameworks/deep-dives/3.07-llama-cpp-local.md))
- **LLM.** Short for large language model. ([0.1](../part-0-start-here/0.1-one-page-map.md))
- **llm-d.** An open layer above vLLM for Kubernetes, by Red Hat, Google, IBM and others. ([3.5](../part-3-frameworks/deep-dives/3.05-llm-d.md))
- **LMCache.** An open program that moves notes between chip, server, drive and network. ([3.6](../part-3-frameworks/deep-dives/3.06-cache-layer.md))
- **LM Studio.** A desktop program for local models. ([4.4.4](../part-4-companies/profiles/04-agents-gateways-local.md))
- **Load balancer.** The program that spreads requests over servers. ([2.11](../part-2-techniques/cards/2.11-scheduling-routing.md))
- **Load imbalance.** Some experts or servers have much more to do than others. ([2.9](../part-2-techniques/cards/2.09-moe-serving.md))
- **Lock-in.** A high switching cost, made on purpose or not. ([6.1](../part-6-synthesis/6.1-value-capture.md))
- **Logits.** The model's raw scores for all possible next tokens. ([2.15](../part-2-techniques/cards/2.15-structured-output-agents.md))
- **LoRA.** A small add-on that changes a model's behavior without changing its weights. Many can share one model. ([4.1](../part-4-companies/4.01-market-map.md))
- **LPU.** Groq's chip. All its memory sits on the chip itself, so it is very fast and holds little. ([3.18](../part-3-frameworks/3.18-hardware.md))

### M

- **Maintainer.** A person who may accept changes. ([3.0](../part-3-frameworks/3.00-history.md))
- **Mantle.** Amazon's engine under its service Bedrock. ([4.7](../part-4-companies/4.07-in-house-teams.md))
- **Marketplace.** A shop in which many sellers offer the same models. ([4.3.16](../part-4-companies/deep-dives/openrouter.md))
- **Matrix multiplication.** Multiplying two tables of numbers. Most of a model's arithmetic. ([1.2](../part-1-foundations/1.2-memory-bandwidth-roofline.md))
- **MAX.** Modular's engine. ([4.3.10](../part-4-companies/deep-dives/modular.md))
- **MCP.** An open standard for offering tools to models, begun by Anthropic. ([2.15](../part-2-techniques/cards/2.15-structured-output-agents.md))
- **Megawatt.** The unit in which data centers are rented and built. One feeds about six racks of 72 chips of the GB300 kind, cooling included. ([5.1](../part-5-economics/5.1-cost-per-token.md))
- **Memory-bound.** Moving data is the limit. True for writing answers. ([1.2](../part-1-foundations/1.2-memory-bandwidth-roofline.md))
- **Micro virtual machine.** A very small computer inside a computer with an operating system of its own. A strong wall. ([3.12](../part-3-frameworks/layers/3.12-structured-output-runtimes.md))
- **MindIE.** Huawei's engine for its Ascend chips. ([4.4.1](../part-4-companies/profiles/01-chip-makers.md))
- **Mixed pair.** Two kinds of chips that share one answer. ([3.18](../part-3-frameworks/3.18-hardware.md))
- **Mixed precision.** Different formats for different parts of one model. ([2.6](../part-2-techniques/cards/2.06-quantization.md))
- **Mixture of experts.** A model made of many small experts, of which each token uses a few. Short: MoE. ([2.9](../part-2-techniques/cards/2.09-moe-serving.md))
- **MLIR.** A kit for building compilers. ([3.8](../part-3-frameworks/layers/3.08-compilers.md))
- **MLPerf.** The audited contest of the industry. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **MLX.** Apple's library for models on its own chips. ([3.7](../part-3-frameworks/deep-dives/3.07-llama-cpp-local.md))
- **Moat.** What keeps rivals from copying a business. ([6.1](../part-6-synthesis/6.1-value-capture.md))
- **Model.** A very large table of numbers and the recipe for calculating with them. ([0.1](../part-0-start-here/0.1-one-page-map.md))
- **Model router.** A program that chooses a model for each question. ([2.12](../part-2-techniques/cards/2.12-model-routing-cascades.md))
- **Mojo.** Modular's programming language for kernels. ([4.3.10](../part-4-companies/deep-dives/modular.md))
- **Mooncake.** Moonshot's shared store for notes. Its transfer software is open since November 2024, the store since March 2025. ([2.18.9](../part-2-techniques/breakthroughs/09-mooncake.md))
- **Multi-head latent attention.** DeepSeek's form: the notes are stored compressed. Short: MLA. ([2.2](../part-2-techniques/cards/2.02-efficient-attention.md))
- **Multimodal.** Takes in more than text, for example pictures and sound. ([2.14](../part-2-techniques/cards/2.14-multimodal-media.md))
- **Multiple.** Value divided by yearly sales. ([4.6.1](../part-4-companies/case-studies/01-valuations.md))
- **Multi-query attention.** All heads share one set of keys and values. Smaller notes than with groups, with some loss. ([2.2](../part-2-techniques/cards/2.02-efficient-attention.md))
- **Multi-token prediction.** A guesser that is trained as a part of the model. Short: MTP. ([2.7](../part-2-techniques/cards/2.07-speculative-decoding.md))
- **MXFP4.** An open 4-bit format of several chip makers. ([2.6](../part-2-techniques/cards/2.06-quantization.md))

### N

- **Neocloud.** A young cloud that lives mainly from renting out AI chips. ([4.1](../part-4-companies/4.01-market-map.md))
- **N-gram lookup.** Guessing by copying from earlier text. Free, and good for editing code. ([2.7](../part-2-techniques/cards/2.07-speculative-decoding.md))
- **Nightly build.** The newest state of a program, built every night and not yet tested. ([3.19.5](../part-3-frameworks/case-studies/05-day-zero-support.md))
- **NIM.** NVIDIA's packages of a model with an engine. Free of charge since about August 2026. Support costs money. ([4.3.14](../part-4-companies/deep-dives/nvidia.md))
- **NIXL.** NVIDIA's open library for moving notes and weights between machines and shelves. ([3.6](../part-3-frameworks/deep-dives/3.06-cache-layer.md))
- **Notes.** Our word for the KV cache: what a model keeps on text that it has read. ([1.3](../part-1-foundations/1.3-kv-cache.md))
- **NVIDIA Dynamo.** NVIDIA's open layer above the engines: routing, split, planning. ([3.4](../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md))
- **NVLink.** NVIDIA's fast link between chips of one machine or rack. ([2.10](../part-2-techniques/cards/2.10-parallelism-rack-scale.md))

### O

- **Ollama.** The easiest door to local models. Runs mostly on llama.cpp. ([4.4.4](../part-4-companies/profiles/04-agents-gateways-local.md))
- **On demand.** Chips rented by the hour or second, dearer and without a promise. ([5.6](../part-5-economics/5.6-build-rent-buy.md))
- **ONNX.** An open file format for moving models between tools. ([3.8](../part-3-frameworks/layers/3.08-compilers.md))
- **OpenAI-compatible.** Speaks the same interface as OpenAI's service, so a customer can change the seller by changing one address. ([4.1](../part-4-companies/4.01-market-map.md))
- **OpenAI Triton.** The kernel language, to tell it from NVIDIA's server of the same name. ([3.9](../part-3-frameworks/layers/3.09-kernels.md))
- **Open core.** The basis is free, extras cost money. ([4.6.2](../part-4-companies/case-studies/02-open-source-to-company.md))
- **OpenRouter.** The largest marketplace for tokens that we know. ([4.3.16](../part-4-companies/deep-dives/openrouter.md))
- **Open source.** Program code that anybody may read, use and change under a license. ([3.0](../part-3-frameworks/3.00-history.md))
- **Open-weight model.** A model whose weights anybody can download. Its training data often stay secret. ([4.1](../part-4-companies/4.01-market-map.md))
- **Operating margin.** What is left of sales after direct costs, staff, research and selling. ([5.3](../part-5-economics/5.3-margins.md))
- **Operating point.** The point on its speed-against-work curve at which a service runs. ([1.4](../part-1-foundations/1.4-batching-speed-cost.md))
- **Operator.** One step in a model, such as multiplying two tables. ([2.1](../part-2-techniques/cards/2.01-kernels-compilers-graph.md))
- **Outlier.** A rare, very large value that spoils rounding for its neighbors. ([2.6](../part-2-techniques/cards/2.06-quantization.md))
- **Output token.** A token that the model writes. Several times as dear as one that it reads. ([1.1](../part-1-foundations/1.1-prefill-and-decode.md))
- **Overlap scheduling.** Planning the next step on the processor while the chip still works on this one. ([3.2](../part-3-frameworks/deep-dives/3.02-sglang.md))

### P

- **Packaging.** Joining chips and memory into one part. ([3.18](../part-3-frameworks/3.18-hardware.md))
- **Page.** A small block of notes, in vLLM for 64 tokens (16 until November 2026). ([2.18.4](../part-2-techniques/breakthroughs/04-pagedattention.md))
- **PagedAttention.** vLLM's idea of 2023: store the notes in small pages, wherever there is room. ([2.18.4](../part-2-techniques/breakthroughs/04-pagedattention.md))
- **Parameters.** Another word for weights. "70B" means 70 billion of them. ([1.2](../part-1-foundations/1.2-memory-bandwidth-roofline.md))
- **Pareto front.** The best points of a speed-against-work curve. No other point is better in both. ([1.4](../part-1-foundations/1.4-batching-speed-cost.md))
- **Percentile.** P90 means: nine of ten requests are at least this good. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **Pipeline parallelism.** Giving each chip some of the layers, like stations on a line. ([2.10](../part-2-techniques/cards/2.10-parallelism-rack-scale.md))
- **Plug-in.** A piece that adds something to a program without changing it. ([3.14](../part-3-frameworks/layers/3.14-one-framework-many-chips.md))
- **Position encoding.** What tells the model where in the text a token stands. It makes reuse in the middle of a text hard. ([2.3](../part-2-techniques/cards/2.03-prefix-caching.md))
- **Post-money.** The value of a firm including the new money. Pre-money is without it. ([4.6.1](../part-4-companies/case-studies/01-valuations.md))
- **Precision.** How many bits each number has. ([2.6](../part-2-techniques/cards/2.06-quantization.md))
- **Preemption.** Stopping a request to make room, and continuing it later. ([2.11](../part-2-techniques/cards/2.11-scheduling-routing.md))
- **Prefill.** Reading the prompt. All of it at once, so arithmetic is the limit. ([1.1](../part-1-foundations/1.1-prefill-and-decode.md))
- **Prefill/decode split.** Reading on one group of machines, writing on another. Also called disaggregation. ([2.8](../part-2-techniques/cards/2.08-prefill-decode-split.md))
- **Prefix.** The beginning of a prompt. If two prompts begin alike, the notes for that part can be shared. ([2.3](../part-2-techniques/cards/2.03-prefix-caching.md))
- **Prefix caching.** Keeping the notes of common beginnings for the next request. ([2.3](../part-2-techniques/cards/2.03-prefix-caching.md))
- **Prepaid credit.** Money paid before use. ([4.3.16](../part-4-companies/deep-dives/openrouter.md))
- **Priority tier.** Faster service for a higher price. ([4.5.1](../part-4-companies/comparisons/01-baseten-fireworks-together.md))
- **Process node.** A generation of chip making, such as 3 nanometers. ([3.18](../part-3-frameworks/3.18-hardware.md))
- **Prompt.** Everything that is sent to the model: the question, its instructions, and all earlier text. ([0.2](../part-0-start-here/0.2-life-of-one-request.md))
- **Prospectus.** The document that a firm must publish before it lists its shares. The best public source on young firms. ([4.6.5](../part-4-companies/case-studies/05-price-war.md))
- **Pruning.** Cutting out weights, layers or experts that matter little. ([2.13](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md))
- **PUE.** Power of the whole hall divided by the power of the machines. 1.2 means 20% for cooling and losses. ([5.1](../part-5-economics/5.1-cost-per-token.md))
- **Pull request.** A proposed change to a program that others check. ([3.0](../part-3-frameworks/3.00-history.md))
- **PyTorch.** The most used open library for building and training models. ([3.8](../part-3-frameworks/layers/3.08-compilers.md))

### Q

- **Quantization.** Storing numbers with fewer bits, so that the model is smaller and faster. ([2.6](../part-2-techniques/cards/2.06-quantization.md))
- **Quantization-aware training.** Training a model with the rounding of its numbers already in place. ([2.6](../part-2-techniques/cards/2.06-quantization.md))
- **Query, key, value.** The three roles in attention: what a token seeks, what it offers as a label, and what it gives. ([2.2](../part-2-techniques/cards/2.02-efficient-attention.md))
- **Queue.** The waiting line in front of the engine. ([2.11](../part-2-techniques/cards/2.11-scheduling-routing.md))

### R

- **Rack-scale system.** A whole rack that works as one machine, such as NVIDIA's NVL72 with 72 chips. ([2.10](../part-2-techniques/cards/2.10-parallelism-rack-scale.md))
- **RadixAttention.** SGLang's way of finding shared beginnings by itself, with a tree of all texts in the cache. ([2.18.7](../part-2-techniques/breakthroughs/07-radixattention.md))
- **Radix tree.** A tree in which texts with the same beginning share a branch. SGLang keeps its notes in one. ([2.18.7](../part-2-techniques/breakthroughs/07-radixattention.md))
- **Rate limit.** How many requests or tokens a customer may send in a minute. ([4.1](../part-4-companies/4.01-market-map.md))
- **Ray.** A program for spreading work over many machines, led by Anyscale. ([4.3.12](../part-4-companies/deep-dives/anyscale.md))
- **RDMA.** Reading another machine's memory without bothering its processor. ([2.5](../part-2-techniques/cards/2.05-kv-cache-offloading.md))
- **Reading and writing apart.** Our word for disaggregation, also "a split": two groups of machines, one for prefill and one for decode. ([2.8](../part-2-techniques/cards/2.08-prefill-decode-split.md))
- **Real-time video.** Video that is made as fast as it is watched. ([2.14](../part-2-techniques/cards/2.14-multimodal-media.md))
- **Reasoning effort.** A setting for how long a model may think. ([1.5](../part-1-foundations/1.5-workloads.md))
- **Reasoning model.** A model that writes its thoughts before the answer. Better answers, many more tokens. ([1.5](../part-1-foundations/1.5-workloads.md))
- **Recognized revenue.** Sales that were earned in the period, by the rules of accounting. ([4.6.1](../part-4-companies/case-studies/01-valuations.md))
- **Recorded launch.** The commands for one step of a model are recorded once and replayed, so that the processor does not hold up the chip. ([2.1](../part-2-techniques/cards/2.01-kernels-compilers-graph.md))
- **Red Hat AI Inference Server.** A paid and long-supported edition of vLLM. ([4.3.13](../part-4-companies/deep-dives/red-hat.md))
- **Redundant experts.** Spare copies of busy experts. ([2.9](../part-2-techniques/cards/2.09-moe-serving.md))
- **Reference design.** A finished example that a chip maker gives away. ([6.1](../part-6-synthesis/6.1-value-capture.md))
- **Reinforcement learning.** Training by reward: good answers are strengthened. It needs a great deal of inference. ([1.5](../part-1-foundations/1.5-workloads.md))
- **Reproducible.** Others can run the same test and get the same result. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **Reranker.** A small model that sorts search results by how well they fit.
- **Reserved capacity.** Chips rented for months or years, cheaper and paid also when idle. ([5.6](../part-5-economics/5.6-build-rent-buy.md))
- **Retrieval.** Fetching fitting documents and putting them into the prompt. Often called RAG. ([2.3](../part-2-techniques/cards/2.03-prefix-caching.md))
- **Reward hacking.** A model finds a way to pass the test without doing the job. ([2.16](../part-2-techniques/cards/2.16-ai-written-inference.md))
- **ROCm.** AMD's counterpart to NVIDIA's CUDA. ([3.19.6](../part-3-frameworks/case-studies/06-rocm-amd.md))
- **Rollout.** One tried answer or task in training by reward. ([1.5](../part-1-foundations/1.5-workloads.md))
- **Roofline.** A chart that shows whether arithmetic or memory limits a job. ([1.2](../part-1-foundations/1.2-memory-bandwidth-roofline.md))
- **Router (in a model).** The small part that picks the experts for each token. Not the router in front of the servers. ([2.9](../part-2-techniques/cards/2.09-moe-serving.md))
- **RTP-LLM.** Alibaba's own engine. ([4.7](../part-4-companies/4.07-in-house-teams.md))
- **Run rate.** One month or quarter projected to a year. Not a year's sales. ([4.6.1](../part-4-companies/case-studies/01-valuations.md))

### S

- **Sampling.** Choosing the next token from the model's list of chances. Not always the most likely one. ([2.7](../part-2-techniques/cards/2.07-speculative-decoding.md))
- **Sandbox.** A closed computer in which an agent may run code without doing harm outside. Also called a room. ([3.12](../part-3-frameworks/layers/3.12-structured-output-runtimes.md))
- **Scale-out.** Joining many machines over a network. ([2.10](../part-2-techniques/cards/2.10-parallelism-rack-scale.md))
- **Scale to zero.** Switching the last server off when nobody calls. ([4.5.2](../part-4-companies/comparisons/02-serverless-platforms.md))
- **Scale-up.** Joining chips so tightly that they act as one large chip. ([2.10](../part-2-techniques/cards/2.10-parallelism-rack-scale.md))
- **Scheduler.** The part of an engine that decides who is served in the next step. ([2.11](../part-2-techniques/cards/2.11-scheduling-routing.md))
- **Search loop.** Write, measure, keep the best, try again. The core of every system in which AI writes kernels. ([2.16](../part-2-techniques/cards/2.16-ai-written-inference.md))
- **Seat, slot.** The place of one request in a running batch. ([1.4](../part-1-foundations/1.4-batching-speed-cost.md))
- **Second source.** A second maker of the same part. For tokens there are dozens. ([6.1](../part-6-synthesis/6.1-value-capture.md))
- **Seed round.** The first money from professional investors. ([4.6.1](../part-4-companies/case-studies/01-valuations.md))
- **SemiAnalysis.** A research firm on chips and AI. It runs the public benchmark InferenceX. ([3.16](../part-3-frameworks/3.16-measuring-performance.md))
- **Service level objective.** The speed that a service promises itself. Short: SLO. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **Serving.** Running a model as a service for many users. ([1.4](../part-1-foundations/1.4-batching-speed-cost.md))
- **Session.** One user's or agent's whole conversation, with many requests that build on each other. ([1.5](../part-1-foundations/1.5-workloads.md))
- **Session affinity.** Keeping a conversation on the same server. ([2.11](../part-2-techniques/cards/2.11-scheduling-routing.md))
- **SGLang.** vLLM's closest open rival, strong with shared text and new models. ([3.2](../part-3-frameworks/deep-dives/3.02-sglang.md))
- **Sliding window.** Looking only at the last few thousand tokens in some layers. ([2.2](../part-2-techniques/cards/2.02-efficient-attention.md))
- **Smaller numbers.** Our word for quantization. ([2.6](../part-2-techniques/cards/2.06-quantization.md))
- **Small language model.** A model of a few billion weights that can run on one chip or a phone. ([2.12](../part-2-techniques/cards/2.12-model-routing-cascades.md))
- **SmoothQuant.** A method that moves extreme values from activations into weights. ([2.6](../part-2-techniques/cards/2.06-quantization.md))
- **Snapshot.** A frozen copy of a running program that can be woken quickly. ([3.11](../part-3-frameworks/layers/3.11-orchestration-routing.md))
- **Sparse attention.** Looking at a chosen part of the text instead of all of it. ([2.2](../part-2-techniques/cards/2.02-efficient-attention.md))
- **Sparsity.** The share of zeros in a model. ([2.13](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md))
- **Speculative decoding.** A small helper guesses several words, the large model checks them in one step. ([2.7](../part-2-techniques/cards/2.07-speculative-decoding.md))
- **Speculative edits.** Guessing that most of a file stays the same when an agent edits it. ([2.19.4](../part-2-techniques/case-studies/04-cursor-fireworks-speculative-edits.md))
- **Speech to text.** Turning a voice into text. ([2.14](../part-2-techniques/cards/2.14-multimodal-media.md))
- **Speed-against-work curve.** All points that a machine can reach, from fast for few to cheap for many. ([1.4](../part-1-foundations/1.4-batching-speed-cost.md))
- **Spot.** Spare chips at a low price that can be taken back at any time. ([5.6](../part-5-economics/5.6-build-rent-buy.md))
- **Spread experts, wide layout.** Our words for wide expert parallelism: the parts of one expert model lie on many chips. ([2.9](../part-2-techniques/cards/2.09-moe-serving.md))
- **SRAM.** Very fast memory on the chip itself. Little room, high cost. ([3.18](../part-3-frameworks/3.18-hardware.md))
- **Stable release.** A version that is meant for real use. ([3.19.5](../part-3-frameworks/case-studies/05-day-zero-support.md))
- **State-space model.** A model that carries a fixed-size state from token to token. Mamba is one. ([2.2](../part-2-techniques/cards/2.02-efficient-attention.md))
- **Static batching.** All requests of a batch start and end together. Short ones wait for long ones. ([1.4](../part-1-foundations/1.4-batching-speed-cost.md))
- **Step caching.** Reusing the result of one pass of a picture model for the next. ([2.14](../part-2-techniques/cards/2.14-multimodal-media.md))
- **Stored text.** Our word for text whose notes are kept, so that it need not be read again. Trade word: cached tokens. ([2.3](../part-2-techniques/cards/2.03-prefix-caching.md))
- **Strategic investor.** A firm that invests also for its own business, such as a chip maker. ([4.3.14](../part-4-companies/deep-dives/nvidia.md))
- **Streaming.** Sending each token as soon as it is ready, so that the user can read along. ([0.2](../part-0-start-here/0.2-life-of-one-request.md))
- **Structured output.** Forcing the answer into a fixed form, such as a table or JSON. ([2.15](../part-2-techniques/cards/2.15-structured-output-agents.md))
- **Subagent.** A helper that an agent starts for a part of its work. ([2.19.6](../part-2-techniques/case-studies/06-coding-agent-traffic.md))
- **Subprocessor.** A supplier that may see a customer's data. Many firms publish a list. ([4.5.1](../part-4-companies/comparisons/01-baseten-fireworks-together.md))
- **Superoptimizer.** A program that searches for the shortest program with the same result. An idea of 1987. ([2.16](../part-2-techniques/cards/2.16-ai-written-inference.md))
- **Support contract.** Money for repairs, answers and long-lived versions of a free program. ([4.3.13](../part-4-companies/deep-dives/red-hat.md))
- **Switching cost.** What it costs a customer to leave. ([6.1](../part-6-synthesis/6.1-value-capture.md))
- **Synthetic workload.** Invented or random text. It hides effects of caching and guessing. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **System prompt.** Standing instructions that a program puts in front of every question. The same for all users, so it can be stored. ([2.3](../part-2-techniques/cards/2.03-prefix-caching.md))

### T

- **Tail latency.** The wait of the unluckiest few. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **Take rate.** The share of the money that a marketplace keeps. ([4.3.16](../part-4-companies/deep-dives/openrouter.md))
- **Tape-out.** The day on which a chip design goes to the factory. A useful picture for a model release that cannot be changed. ([6.1](../part-6-synthesis/6.1-value-capture.md))
- **Teacher, student.** The large and the small model in distillation. ([2.13](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md))
- **Temperature.** A setting for how daring the choice of the next token is. At zero the most likely one is always taken. ([2.7](../part-2-techniques/cards/2.07-speculative-decoding.md))
- **Tensor parallelism.** Cutting each layer into slices, one for each chip. ([2.10](../part-2-techniques/cards/2.10-parallelism-rack-scale.md))
- **TensorRT.** NVIDIA's compiler for finished models, strong with pictures. ([3.8](../part-3-frameworks/layers/3.08-compilers.md))
- **TensorRT-LLM.** NVIDIA's own open engine. ([3.3](../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md))
- **Text to speech.** Turning text into a voice. ([2.14](../part-2-techniques/cards/2.14-multimodal-media.md))
- **TFLOP/s.** A trillion calculations in a second. The number on the box, seldom reached. ([1.2](../part-1-foundations/1.2-memory-bandwidth-roofline.md))
- **TGI.** Hugging Face's engine, in maintenance since December 2025. ([3.19.3](../part-3-frameworks/case-studies/03-tgi-maintenance.md))
- **Thinking tokens.** The tokens that a reasoning model writes before its answer. The customer pays for them, often without seeing them. ([1.5](../part-1-foundations/1.5-workloads.md))
- **Throughput.** The work of a whole machine in a second. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **TileRT.** A closed engine by the team Tile-AI. In one neutral test it was level with SGLang at normal speeds and ahead at high ones, with the free vLLM on its reading chips. ([4.5.4](../part-4-companies/comparisons/04-private-vs-open-engines.md))
- **Time to first token.** How long until the first word appears. Short: TTFT. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **Time to live.** How long stored notes are kept, for example five minutes or an hour. ([2.3](../part-2-techniques/cards/2.03-prefix-caching.md))
- **Token.** A piece of a word, about four letters in English. The unit in which text is counted and billed. ([1.1](../part-1-foundations/1.1-prefill-and-decode.md))
- **Tokenizer.** The program that cuts text into tokens and puts it together again. ([0.2](../part-0-start-here/0.2-life-of-one-request.md))
- **Token mask.** The list of allowed and forbidden tokens for the next step, used to force a form. ([2.15](../part-2-techniques/cards/2.15-structured-output-agents.md))
- **Token price.** What a seller asks for a million tokens, apart for new, cached and written ones. ([5.2](../part-5-economics/5.2-prices.md))
- **Tokens per second per user.** How fast the text runs for one reader. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))
- **Tool.** A program that an agent may call: search, a calculator, a terminal. ([2.15](../part-2-techniques/cards/2.15-structured-output-agents.md))
- **Tool call.** An answer in a fixed form that asks a program to do something, for example to search. ([2.15](../part-2-techniques/cards/2.15-structured-output-agents.md))
- **Tool-call parser.** The piece of an engine that turns the model's words into a proper order to a tool. A frequent source of errors. ([2.15](../part-2-techniques/cards/2.15-structured-output-agents.md))
- **torch.compile.** The compiler inside PyTorch. ([3.8](../part-3-frameworks/layers/3.08-compilers.md))
- **Total cost of ownership.** All costs of a machine over its life: price, power, space, staff, interest. Short: TCO. ([5.1](../part-5-economics/5.1-cost-per-token.md))
- **TPU.** Google's own chip for AI. ([3.18](../part-3-frameworks/3.18-hardware.md))
- **Trace.** A record of real requests that can be played back in a test. ([2.19.6](../part-2-techniques/case-studies/06-coding-agent-traffic.md))
- **Training.** Making a model by showing it huge amounts of text or pictures and adjusting its weights. ([0.1](../part-0-start-here/0.1-one-page-map.md))
- **Training by trial.** Our word for reinforcement learning: the model answers, a score comes back, the model is adjusted. ([3.15](../part-3-frameworks/3.15-comparison-guide.md))
- **Trainium.** Amazon's own chip for AI. ([3.18](../part-3-frameworks/3.18-hardware.md))
- **Transformer.** The design behind nearly all large language models since 2017. ([1.1](../part-1-foundations/1.1-prefill-and-decode.md))
- **Triton.** OpenAI's language for writing kernels in Python. NVIDIA also has a server with this name. ([3.9](../part-3-frameworks/layers/3.09-kernels.md))
- **Turn.** One request of a person to an agent, with all the calls that follow. Some papers call each single call a turn. ([2.19.6](../part-2-techniques/case-studies/06-coding-agent-traffic.md))
- **TVM.** An open compiler of 2018 for many chips. OctoML was built on it. ([3.8](../part-3-frameworks/layers/3.08-compilers.md))

### U

- **Unit economics.** What one unit of the product earns and costs. ([5.4](../part-5-economics/5.4-business-models.md))
- **Unit test.** A small automatic check of one piece of code. ([2.16](../part-2-techniques/cards/2.16-ai-written-inference.md))
- **Upstream.** The main public version of a project, as against private copies. ([3.14](../part-3-frameworks/layers/3.14-one-framework-many-chips.md))
- **Useful life.** How many years a firm counts for a chip, usually four to six. ([5.1](../part-5-economics/5.1-cost-per-token.md))

### S

- **µSmith.** A system in which agents write a whole engine. Built with Claude. ([2.16](../part-2-techniques/cards/2.16-ai-written-inference.md))

### U

- **Utilization.** How busy a chip is. The word has several meanings, so ask which. ([5.1](../part-5-economics/5.1-cost-per-token.md))

### V

- **VAE.** The part that turns the small inner picture into a real one, and back. ([2.14](../part-2-techniques/cards/2.14-multimodal-media.md))
- **Valuation.** What investors say a firm is worth, by the price of the last shares. ([4.6.1](../part-4-companies/case-studies/01-valuations.md))
- **Verifier.** The program that checks whether a kernel is right. ([2.16](../part-2-techniques/cards/2.16-ai-written-inference.md))
- **Vertical integration.** One firm owning several steps of the chain. ([6.1](../part-6-synthesis/6.1-value-capture.md))
- **vLLM.** The most used open engine, begun at Berkeley in 2023. A foundation holds its name. ([3.1](../part-3-frameworks/deep-dives/3.01-vllm.md))
- **Vocabulary.** The list of all tokens that a model knows, often 100,000 to 200,000. ([2.15](../part-2-techniques/cards/2.15-structured-output-agents.md))
- **Voice agent.** A program that listens, thinks and speaks on the phone. ([1.5](../part-1-foundations/1.5-workloads.md))

### W

- **Wafer-scale chip.** A chip as large as a whole wafer. Cerebras makes one. ([3.18](../part-3-frameworks/3.18-hardware.md))
- **Warm pool.** Servers that stand ready and cost money while they wait. ([3.11](../part-3-frameworks/layers/3.11-orchestration-routing.md))
- **Warm-up.** The first runs, which are slower and should not be counted. ([3.16](../part-3-frameworks/3.16-measuring-performance.md))
- **Weights.** The numbers that make up a model. A large model has hundreds of billions of them. Also called parameters. ([1.2](../part-1-foundations/1.2-memory-bandwidth-roofline.md))
- **Word error rate.** The share of wrong words in a transcript. ([4.4.5](../part-4-companies/profiles/05-media-and-voice.md))
- **Workload.** The kind of traffic: how long the prompts and answers are, how many come at once, and how much repeats. ([1.5](../part-1-foundations/1.5-workloads.md))

### X

- **XGrammar.** The library that forces answers into a required form in most engines. ([3.12](../part-3-frameworks/layers/3.12-structured-output-runtimes.md))
- **XLA.** Google's compiler, used for its TPU. ([3.8](../part-3-frameworks/layers/3.08-compilers.md))

### Y

- **Yield.** The share of good chips. The nearest thing for a host is the share of paid hours. ([5.1](../part-5-economics/5.1-cost-per-token.md))

### Z

- **Zero data retention.** The promise that texts are not stored. ([4.1](../part-4-companies/4.01-market-map.md))

## Related pages

- [The one-page map](../part-0-start-here/0.1-one-page-map.md) · [The life of one request](../part-0-start-here/0.2-life-of-one-request.md) · [How to read a performance claim](../part-0-start-here/0.3-reading-performance-claims.md) · [flashcards](flashcards.md)
