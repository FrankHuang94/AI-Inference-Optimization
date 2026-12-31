# Contents

All planned pages, with status. Built from `data/outline.yml` by `make nav`.

**Interactive pages** (download, then open in a browser): [batching simulator](interactive/batching-simulator.html) · [breakthrough timeline](interactive/breakthrough-timeline.html) · [company market map](interactive/company-market-map.html) · [KV cache calculator](interactive/kv-cache-calculator.html) · [prefill decode split simulator](interactive/prefill-decode-split-simulator.html) · [prefix cache simulator](interactive/prefix-cache-simulator.html) · [request lifecycle explorer](interactive/request-lifecycle-explorer.html) · [roofline explorer](interactive/roofline-explorer.html) · [speculative decoding simulator](interactive/speculative-decoding-simulator.html) · [technique stacking calculator](interactive/technique-stacking-calculator.html) · [company database](database.html).

**Working references:** [evidence rules](reference/evidence-rules.md) · [visual style](reference/visual-style.md) · [data guide](reference/data-schema.md) · [audit of the earlier repositories](reference/audit-of-earlier-repos.md) · [verification log](reference/verify-log.md)

<!-- nav:start -->
### Part 0. Start here

3 of 3 pages written.

| Page | Title | Status | Session |
|---|---|---|---|
| 0.1 | [The one-page map](../docs/part-0-start-here/0.1-one-page-map.md) | finished | 2 |
| 0.2 | [The life of one request](../docs/part-0-start-here/0.2-life-of-one-request.md) | finished | 2 |
| 0.3 | [How to read a performance claim](../docs/part-0-start-here/0.3-reading-performance-claims.md) | finished | 2 |

### Part 1. Foundations

5 of 5 pages written.

| Page | Title | Status | Session |
|---|---|---|---|
| 1.1 | [Prefill and decode](../docs/part-1-foundations/1.1-prefill-and-decode.md) | finished | 2 |
| 1.2 | [Memory, bandwidth and the roofline](../docs/part-1-foundations/1.2-memory-bandwidth-roofline.md) | finished | 2 |
| 1.3 | [The KV cache](../docs/part-1-foundations/1.3-kv-cache.md) | finished | 2 |
| 1.4 | [Batching and the speed-against-cost curve](../docs/part-1-foundations/1.4-batching-speed-cost.md) | finished | 2 |
| 1.5 | [Workloads](../docs/part-1-foundations/1.5-workloads.md) | finished | 2 |

### Part 2. Optimization techniques

40 of 40 pages written.

| Page | Title | Status | Session |
|---|---|---|---|
| 2.0 | [How inference got fast: a history](../docs/part-2-techniques/2.00-history.md) | finished | 2 |
| 2.1 | [Kernels, compilers and graph optimization](../docs/part-2-techniques/cards/2.01-kernels-compilers-graph.md) | finished | 3 |
| 2.2 | [Efficient attention designs](../docs/part-2-techniques/cards/2.02-efficient-attention.md) | finished | 3 |
| 2.3 | [Prefix caching and cache reuse](../docs/part-2-techniques/cards/2.03-prefix-caching.md) | finished | 3 |
| 2.4 | [KV cache compression](../docs/part-2-techniques/cards/2.04-kv-cache-compression.md) | finished | 3 |
| 2.5 | [KV cache offloading and storage tiers](../docs/part-2-techniques/cards/2.05-kv-cache-offloading.md) | finished | 3 |
| 2.6 | [Quantization and number formats](../docs/part-2-techniques/cards/2.06-quantization.md) | finished | 3 |
| 2.7 | [Speculative decoding and multi-token prediction](../docs/part-2-techniques/cards/2.07-speculative-decoding.md) | finished | 1 |
| 2.8 | [Splitting prefill from decode](../docs/part-2-techniques/cards/2.08-prefill-decode-split.md) | finished | 3 |
| 2.9 | [Serving mixture-of-experts models](../docs/part-2-techniques/cards/2.09-moe-serving.md) | finished | 4 |
| 2.10 | [Parallelism and rack-scale serving](../docs/part-2-techniques/cards/2.10-parallelism-rack-scale.md) | finished | 4 |
| 2.11 | [Scheduling and cache-aware routing](../docs/part-2-techniques/cards/2.11-scheduling-routing.md) | finished | 4 |
| 2.12 | [Model routing, cascades and smaller models](../docs/part-2-techniques/cards/2.12-model-routing-cascades.md) | finished | 4 |
| 2.13 | [Pruning, sparsity and distillation](../docs/part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) | finished | 4 |
| 2.14 | [Multimodal and media generation](../docs/part-2-techniques/cards/2.14-multimodal-media.md) | finished | 4 |
| 2.15 | [Structured output, tool calls and agent-specific optimization](../docs/part-2-techniques/cards/2.15-structured-output-agents.md) | finished | 4 |
| 2.16 | [AI-written inference software](../docs/part-2-techniques/cards/2.16-ai-written-inference.md) | finished | 4 |
| 2.17 | [How techniques combine](../docs/part-2-techniques/2.17-how-techniques-combine.md) | finished | 4 |
| 2.18.1 | [Shrinking attention memory](../docs/part-2-techniques/breakthroughs/01-attention-memory.md) | finished | 5 |
| 2.18.2 | [Continuous batching (Orca)](../docs/part-2-techniques/breakthroughs/02-continuous-batching.md) | finished | 5 |
| 2.18.3 | [FlashAttention](../docs/part-2-techniques/breakthroughs/03-flashattention.md) | finished | 5 |
| 2.18.4 | [PagedAttention and the birth of vLLM](../docs/part-2-techniques/breakthroughs/04-pagedattention.md) | finished | 5 |
| 2.18.5 | [Speculative decoding, from first papers to multi-token prediction](../docs/part-2-techniques/breakthroughs/05-speculative-decoding.md) | finished | 5 |
| 2.18.6 | [Low-precision inference, from 8-bit to 4-bit](../docs/part-2-techniques/breakthroughs/06-low-precision.md) | finished | 5 |
| 2.18.7 | [RadixAttention and the price of a cached token](../docs/part-2-techniques/breakthroughs/07-radixattention.md) | finished | 5 |
| 2.18.8 | [Splitting prefill from decode (Splitwise, DistServe)](../docs/part-2-techniques/breakthroughs/08-prefill-decode-split.md) | finished | 5 |
| 2.18.9 | [The cache as the center of the system (Mooncake)](../docs/part-2-techniques/breakthroughs/09-mooncake.md) | finished | 5 |
| 2.18.10 | [Serving giant mixture-of-experts models](../docs/part-2-techniques/breakthroughs/10-giant-moe.md) | finished | 5 |
| 2.18.11 | [Reasoning models and agents](../docs/part-2-techniques/breakthroughs/11-reasoning-agents.md) | finished | 5 |
| 2.18.12 | [AI systems that write inference code](../docs/part-2-techniques/breakthroughs/12-ai-written-code.md) | finished | 5 |
| 2.19.1 | [Character.AI: redesigning the model and cache](../docs/part-2-techniques/case-studies/01-character-ai.md) | finished | 5 |
| 2.19.2 | [DeepSeek: the V3/R1 inference system](../docs/part-2-techniques/case-studies/02-deepseek-inference-system.md) | finished | 1 |
| 2.19.3 | [Moonshot (Kimi): Mooncake](../docs/part-2-techniques/case-studies/03-moonshot-mooncake.md) | finished | 5 |
| 2.19.4 | [Cursor and Fireworks: speculative edits](../docs/part-2-techniques/case-studies/04-cursor-fireworks-speculative-edits.md) | finished | 5 |
| 2.19.5 | [Prompt caching at API providers](../docs/part-2-techniques/case-studies/05-prompt-caching-pricing.md) | finished | 5 |
| 2.19.6 | [Coding-agent traffic](../docs/part-2-techniques/case-studies/06-coding-agent-traffic.md) | finished | 5 |
| 2.19.7 | [vLLM and SGLang on rack-scale systems](../docs/part-2-techniques/case-studies/07-rack-scale-vllm-sglang.md) | finished | 5 |
| 2.19.8 | [A production engine migration](../docs/part-2-techniques/case-studies/08-engine-migration.md) | finished | 5 |
| 2.19.9 | [When optimization goes wrong: three infrastructure bugs](../docs/part-2-techniques/case-studies/09-when-optimization-goes-wrong.md) | finished | 5 |
| 2.19.10 | [Same model, different answers](../docs/part-2-techniques/case-studies/10-same-model-different-answers.md) | finished | 5 |

### Part 3. Frameworks and software systems

25 of 25 pages written.

| Page | Title | Status | Session |
|---|---|---|---|
| 3.0 | [How inference software developed](../docs/part-3-frameworks/3.00-history.md) | finished | 6 |
| 3.1 | [vLLM](../docs/part-3-frameworks/deep-dives/3.01-vllm.md) | finished | 1 |
| 3.2 | [SGLang](../docs/part-3-frameworks/deep-dives/3.02-sglang.md) | finished | 6 |
| 3.3 | [TensorRT-LLM](../docs/part-3-frameworks/deep-dives/3.03-tensorrt-llm.md) | finished | 6 |
| 3.4 | [NVIDIA Dynamo](../docs/part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md) | finished | 6 |
| 3.5 | [llm-d and Kubernetes-based serving](../docs/part-3-frameworks/deep-dives/3.05-llm-d.md) | finished | 6 |
| 3.6 | [The cache layer: LMCache, Mooncake and others](../docs/part-3-frameworks/deep-dives/3.06-cache-layer.md) | finished | 6 |
| 3.7 | [llama.cpp, ggml and the local stack](../docs/part-3-frameworks/deep-dives/3.07-llama-cpp-local.md) | finished | 6 |
| 3.8 | [Compilers and graph optimization](../docs/part-3-frameworks/layers/3.08-compilers.md) | finished | 7 |
| 3.9 | [Kernels and kernel languages](../docs/part-3-frameworks/layers/3.09-kernels.md) | finished | 7 |
| 3.10 | [Optimization toolkits](../docs/part-3-frameworks/layers/3.10-toolkits.md) | finished | 7 |
| 3.11 | [Orchestration and routing](../docs/part-3-frameworks/layers/3.11-orchestration-routing.md) | finished | 7 |
| 3.12 | [Structured output and agent runtimes](../docs/part-3-frameworks/layers/3.12-structured-output-runtimes.md) | finished | 7 |
| 3.13 | [Media and multimodal frameworks](../docs/part-3-frameworks/layers/3.13-media-frameworks.md) | finished | 7 |
| 3.14 | [One framework, many chips](../docs/part-3-frameworks/layers/3.14-one-framework-many-chips.md) | finished | 7 |
| 3.15 | [Framework comparison and selection guide](../docs/part-3-frameworks/3.15-comparison-guide.md) | finished | 7 |
| 3.16 | [Measuring and debugging performance](../docs/part-3-frameworks/3.16-measuring-performance.md) | finished | 7 |
| 3.17 | [Build a tiny inference engine](../docs/part-3-frameworks/3.17-tiny-engine.md) | finished | 6 |
| 3.18 | [Hardware in one short chapter](../docs/part-3-frameworks/3.18-hardware.md) | finished | 7 |
| 3.19.1 | [vLLM: from university project to serving engine](../docs/part-3-frameworks/case-studies/01-vllm-history.md) | finished | 7 |
| 3.19.2 | [SGLang: from prompt language to serving engine](../docs/part-3-frameworks/case-studies/02-sglang-history.md) | finished | 7 |
| 3.19.3 | [Hugging Face TGI: from leader to maintenance mode](../docs/part-3-frameworks/case-studies/03-tgi-maintenance.md) | finished | 7 |
| 3.19.4 | [TensorRT-LLM and Dynamo: why NVIDIA opened up](../docs/part-3-frameworks/case-studies/04-nvidia-opens-software.md) | finished | 7 |
| 3.19.5 | [Supporting a new model on release day](../docs/part-3-frameworks/case-studies/05-day-zero-support.md) | finished | 7 |
| 3.19.6 | [ROCm and AMD: closing the software gap](../docs/part-3-frameworks/case-studies/06-rocm-amd.md) | finished | 7 |

### Part 4. Company landscape

41 of 41 pages written.

| Page | Title | Status | Session |
|---|---|---|---|
| 4.0 | [How the industry formed](../docs/part-4-companies/4.00-history.md) | finished | 8 |
| 4.1 | [Market map and 12 category briefs](../docs/part-4-companies/4.01-market-map.md) | finished | 8 |
| 4.2 | [The company database](../docs/part-4-companies/4.02-database.md) | finished | 8 |
| 4.3.1 | [Baseten](../docs/part-4-companies/deep-dives/baseten.md) | finished | 1 |
| 4.3.2 | [Fireworks AI](../docs/part-4-companies/deep-dives/fireworks-ai.md) | finished | 8 |
| 4.3.3 | [Together AI](../docs/part-4-companies/deep-dives/together-ai.md) | finished | 8 |
| 4.3.4 | [Modal](../docs/part-4-companies/deep-dives/modal.md) | finished | 8 |
| 4.3.5 | [fal](../docs/part-4-companies/deep-dives/fal.md) | finished | 8 |
| 4.3.6 | [DeepInfra](../docs/part-4-companies/deep-dives/deepinfra.md) | finished | 8 |
| 4.3.7 | [Inferact (vLLM)](../docs/part-4-companies/deep-dives/inferact.md) | finished | 8 |
| 4.3.8 | [RadixArk (SGLang)](../docs/part-4-companies/deep-dives/radixark.md) | finished | 8 |
| 4.3.9 | [Tensormesh (LMCache)](../docs/part-4-companies/deep-dives/tensormesh.md) | finished | 8 |
| 4.3.10 | [Modular](../docs/part-4-companies/deep-dives/modular.md) | finished | 9 |
| 4.3.11 | [Gimlet Labs](../docs/part-4-companies/deep-dives/gimlet-labs.md) | finished | 9 |
| 4.3.12 | [Anyscale (Ray)](../docs/part-4-companies/deep-dives/anyscale.md) | finished | 9 |
| 4.3.13 | [Red Hat inference (Neural Magic, llm-d)](../docs/part-4-companies/deep-dives/red-hat.md) | finished | 9 |
| 4.3.14 | [NVIDIA's inference software business](../docs/part-4-companies/deep-dives/nvidia.md) | finished | 9 |
| 4.3.15 | [SiliconFlow](../docs/part-4-companies/deep-dives/siliconflow.md) | finished | 9 |
| 4.3.16 | [OpenRouter (the wild card)](../docs/part-4-companies/deep-dives/openrouter.md) | finished | 9 |
| 4.4 | [Thirty-five short profiles](../docs/part-4-companies/profiles/README.md) | finished | 9 |
| 4.4.1 | [Chip makers judged by their software](../docs/part-4-companies/profiles/01-chip-makers.md) | finished | 9 |
| 4.4.2 | [Large clouds and GPU clouds](../docs/part-4-companies/profiles/02-clouds.md) | finished | 9 |
| 4.4.3 | [Token sellers and platforms](../docs/part-4-companies/profiles/03-platforms.md) | finished | 9 |
| 4.4.4 | [Agents, gateways and local programs](../docs/part-4-companies/profiles/04-agents-gateways-local.md) | finished | 9 |
| 4.4.5 | [Pictures, video and voice](../docs/part-4-companies/profiles/05-media-and-voice.md) | finished | 9 |
| 4.4.6 | [Smaller models, faster kernels, shelves for notes](../docs/part-4-companies/profiles/06-optimizers-and-stores.md) | finished | 9 |
| 4.5.1 | [Baseten, Fireworks and Together](../docs/part-4-companies/comparisons/01-baseten-fireworks-together.md) | finished | 9 |
| 4.5.2 | [Modal and other serverless platforms](../docs/part-4-companies/comparisons/02-serverless-platforms.md) | finished | 9 |
| 4.5.3 | [vLLM with Inferact, and SGLang with RadixArk](../docs/part-4-companies/comparisons/03-inferact-radixark.md) | finished | 9 |
| 4.5.4 | [Private engines against open-source engines](../docs/part-4-companies/comparisons/04-private-vs-open-engines.md) | finished | 9 |
| 4.5.5 | [fal and other media-inference providers](../docs/part-4-companies/comparisons/05-media-inference.md) | finished | 9 |
| 4.6.1 | [How inference clouds reached very high valuations](../docs/part-4-companies/case-studies/01-valuations.md) | finished | 9 |
| 4.6.2 | [Turning an open-source engine into a company](../docs/part-4-companies/case-studies/02-open-source-to-company.md) | finished | 9 |
| 4.6.3 | [The compiler startups](../docs/part-4-companies/case-studies/03-compiler-startups.md) | finished | 9 |
| 4.6.4 | [Why chip makers buy inference software companies](../docs/part-4-companies/case-studies/04-chip-makers-buy-software.md) | finished | 9 |
| 4.6.5 | [A price war](../docs/part-4-companies/case-studies/05-price-war.md) | finished | 9 |
| 4.6.6 | [One customer moved in-house, one moved out](../docs/part-4-companies/case-studies/06-in-house-and-out.md) | finished | 9 |
| 4.6.7 | [A lost lead](../docs/part-4-companies/case-studies/07-lost-lead.md) | finished | 9 |
| 4.7 | [In-house teams](../docs/part-4-companies/4.07-in-house-teams.md) | finished | 9 |
| 4.8 | [Deals](../docs/part-4-companies/4.08-deals.md) | finished | 9 |
| 4.9 | [People and origins](../docs/part-4-companies/4.09-people-origins.md) | finished | 9 |

### Part 5. Economics

6 of 6 pages written.

| Page | Title | Status | Session |
|---|---|---|---|
| 5.1 | [Cost per token from first principles](../docs/part-5-economics/5.1-cost-per-token.md) | draft | 10 |
| 5.2 | [Prices over time](../docs/part-5-economics/5.2-prices.md) | draft | 10 |
| 5.3 | [Where the margin goes](../docs/part-5-economics/5.3-margins.md) | draft | 10 |
| 5.4 | [Business models](../docs/part-5-economics/5.4-business-models.md) | draft | 10 |
| 5.5 | [Demand](../docs/part-5-economics/5.5-demand.md) | draft | 10 |
| 5.6 | [Build, rent or buy an API](../docs/part-5-economics/5.6-build-rent-buy.md) | draft | 10 |

### Part 6. Synthesis

5 of 5 pages written.

| Page | Title | Status | Session |
|---|---|---|---|
| 6.1 | [Which layer captures value?](../docs/part-6-synthesis/6.1-value-capture.md) | draft | 10 |
| 6.2 | [What AI-written optimization changes](../docs/part-6-synthesis/6.2-ai-written-optimization.md) | draft | 10 |
| 6.3 | [Scenarios to 2030](../docs/part-6-synthesis/6.3-scenarios.md) | draft | 10 |
| 6.4 | [One hundred diligence questions](../docs/part-6-synthesis/6.4-diligence-questions.md) | draft | 10 |
| 6.5 | [The nine answers on one page](../docs/part-6-synthesis/6.5-nine-answers.md) | draft | 10 |

### Reference

6 of 6 pages written.

| Page | Title | Status | Session |
|---|---|---|---|
| R.1 | [Glossary](../docs/reference/glossary.md) | draft | 10 |
| R.2 | [Sixty key papers](../docs/reference/key-papers.md) | draft | 10 |
| R.3 | [Master timeline](../docs/reference/master-timeline.md) | draft | 10 |
| R.4 | [Conversation guide](../docs/reference/conversation-guide.md) | draft | 10 |
| R.5 | [Fast path](../docs/reference/fast-path.md) | draft | 10 |
| R.6 | [Flashcards](../docs/reference/flashcards.md) | draft | 10 |
<!-- nav:end -->
