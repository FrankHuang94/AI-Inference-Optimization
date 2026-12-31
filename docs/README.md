# All pages by question

Every page with the question that it answers and its reading time. New here? The [fast path](reference/fast-path.md) has three routes, and the [glossary](reference/glossary.md) explains the words. Built from `data/outline.yml` and the heads of the pages by `make nav`.

**Pages to play with** (download, then open in a browser): [batching simulator](interactive/batching-simulator.html) · [breakthrough timeline](interactive/breakthrough-timeline.html) · [build-against-buy calculator](interactive/build-against-buy-calculator.html) · [company market map](interactive/company-market-map.html) · [cost-per-token model](interactive/cost-per-token-model.html) · [framework comparison explorer](interactive/framework-comparison-explorer.html) · [KV cache calculator](interactive/kv-cache-calculator.html) · [prefill and decode split simulator](interactive/prefill-decode-split-simulator.html) · [prefix-cache simulator](interactive/prefix-cache-simulator.html) · [price-history explorer](interactive/price-history-explorer.html) · [request lifecycle explorer](interactive/request-lifecycle-explorer.html) · [roofline explorer](interactive/roofline-explorer.html) · [speculative decoding simulator](interactive/speculative-decoding-simulator.html) · [technique-stacking calculator](interactive/technique-stacking-calculator.html) · [company database](database.html)

**How this repo works:** [evidence rules](reference/evidence-rules.md) · [visual style](reference/visual-style.md) · [data guide](reference/data-schema.md) · [verification log](reference/verify-log.md) · [audit of the earlier repositories](reference/audit-of-earlier-repos.md) · [progress](../PROGRESS.md)

<!-- nav:start -->
### Part 0. Start here

| Page | Title | What it answers | Minutes |
|---|---|---|---|
| 0.1 | [The one-page map](../docs/part-0-start-here/0.1-one-page-map.md) | What are the parts, and who sits where? | 9 |
| 0.2 | [The life of one request](../docs/part-0-start-here/0.2-life-of-one-request.md) | Where do the seconds and the cents go? | 10 |
| 0.3 | [How to read a performance claim](../docs/part-0-start-here/0.3-reading-performance-claims.md) | How can the same data show one rack to be 3 times and 81 times faster than another? | 11 |

### Part 1. Foundations

| Page | Title | What it answers | Minutes |
|---|---|---|---|
| 1.1 | [Prefill and decode](../docs/part-1-foundations/1.1-prefill-and-decode.md) | Why does one model behave like two different programs? | 11 |
| 1.2 | [Memory, bandwidth and the roofline](../docs/part-1-foundations/1.2-memory-bandwidth-roofline.md) | Why can a chip with more compute be no faster? | 10 |
| 1.3 | [The KV cache](../docs/part-1-foundations/1.3-kv-cache.md) | What is the cache, how big does it get, and why does it shape the whole industry? | 11 |
| 1.4 | [Batching and the speed-against-cost curve](../docs/part-1-foundations/1.4-batching-speed-cost.md) | Why can the same machine have a cost per token that differs by twenty times? | 10 |
| 1.5 | [Workloads](../docs/part-1-foundations/1.5-workloads.md) | How does the kind of traffic change what should be optimized? | 10 |

### Part 2. Optimization techniques

| Page | Title | What it answers | Minutes |
|---|---|---|---|
| 2.0 | [How inference got fast: a history](../docs/part-2-techniques/2.00-history.md) | Which breakthroughs changed the field, and who earned the money? | 26 |
| 2.1 | [Kernels, compilers and graph optimization](../docs/part-2-techniques/cards/2.01-kernels-compilers-graph.md) | Why does the same chip run the same model several times faster with other software? | 19 |
| 2.2 | [Efficient attention designs](../docs/part-2-techniques/cards/2.02-efficient-attention.md) | How did the notes a model keeps shrink a hundredfold in two years? | 18 |
| 2.3 | [Prefix caching and cache reuse](../docs/part-2-techniques/cards/2.03-prefix-caching.md) | Why does one agent task cost 27 cents to read, and the same task $2.76? | 18 |
| 2.4 | [KV cache compression](../docs/part-2-techniques/cards/2.04-kv-cache-compression.md) | Which way of shrinking the notes do servers really use? | 19 |
| 2.5 | [KV cache offloading and storage tiers](../docs/part-2-techniques/cards/2.05-kv-cache-offloading.md) | When is it faster to fetch old notes than to read the text again? | 18 |
| 2.6 | [Quantization and number formats](../docs/part-2-techniques/cards/2.06-quantization.md) | What do fewer bits save, and what do short tests hide? | 19 |
| 2.7 | [Speculative decoding and multi-token prediction](../docs/part-2-techniques/cards/2.07-speculative-decoding.md) | How can a model write several words in the time of one, and when does that backfire? | 20 |
| 2.8 | [Splitting prefill from decode](../docs/part-2-techniques/cards/2.08-prefill-decode-split.md) | Should reading and writing run on different machines? | 20 |
| 2.9 | [Serving mixture-of-experts models](../docs/part-2-techniques/cards/2.09-moe-serving.md) | Why do 32 chips sometimes make more, chip for chip, than four? | 19 |
| 2.10 | [Parallelism and rack-scale serving](../docs/part-2-techniques/cards/2.10-parallelism-rack-scale.md) | What does a 72-chip rack buy, and when is it wasted? | 20 |
| 2.11 | [Scheduling and cache-aware routing](../docs/part-2-techniques/cards/2.11-scheduling-routing.md) | How can the same servers do twice the work behind a smarter door? | 19 |
| 2.12 | [Model routing, cascades and smaller models](../docs/part-2-techniques/cards/2.12-model-routing-cascades.md) | Does a small model with a large one behind it really save money? | 19 |
| 2.13 | [Pruning, sparsity and distillation](../docs/part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) | Which parts of a model can be cut, and who repairs it? | 20 |
| 2.14 | [Multimodal and media generation](../docs/part-2-techniques/cards/2.14-multimodal-media.md) | Why does one open model take 4 seconds at one seller and 3 minutes at another? | 20 |
| 2.15 | [Structured output, tool calls and agent-specific optimization](../docs/part-2-techniques/cards/2.15-structured-output-agents.md) | Why do the same weights break one tool call in four at some sellers? | 19 |
| 2.16 | [AI-written inference software](../docs/part-2-techniques/cards/2.16-ai-written-inference.md) | Can a model write the code that makes models fast? | 21 |
| 2.17 | [How techniques combine](../docs/part-2-techniques/2.17-how-techniques-combine.md) | If one trick gives 2 times and another 3, is that 6? | 18 |
| 2.18.1 | [Shrinking attention memory](../docs/part-2-techniques/breakthroughs/01-attention-memory.md) | Share the notes, compress them, then store them in only a few layers | 8 |
| 2.18.2 | [Continuous batching (Orca)](../docs/part-2-techniques/breakthroughs/02-continuous-batching.md) | Let requests join and leave after every word | 8 |
| 2.18.3 | [FlashAttention](../docs/part-2-techniques/breakthroughs/03-flashattention.md) | The slow part was moving numbers, not multiplying them | 9 |
| 2.18.4 | [PagedAttention and the birth of vLLM](../docs/part-2-techniques/breakthroughs/04-pagedattention.md) | An idea from operating systems of the 1960s | 8 |
| 2.18.5 | [Speculative decoding, from first papers to multi-token prediction](../docs/part-2-techniques/breakthroughs/05-speculative-decoding.md) | Published with open code in 2018, and almost unused for four years | 8 |
| 2.18.6 | [Low-precision inference, from 8-bit to 4-bit](../docs/part-2-techniques/breakthroughs/06-low-precision.md) | From 16 bits to 4, by three groups with three motives | 8 |
| 2.18.7 | [RadixAttention and the price of a cached token](../docs/part-2-techniques/breakthroughs/07-radixattention.md) | Engines stopped throwing notes away, and old text got its own price | 8 |
| 2.18.8 | [Splitting prefill from decode (Splitwise, DistServe)](../docs/part-2-techniques/breakthroughs/08-prefill-decode-split.md) | Two jobs that disturb each other | 8 |
| 2.18.9 | [The cache as the center of the system (Mooncake)](../docs/part-2-techniques/breakthroughs/09-mooncake.md) | What a chat service learned from breaking down | 8 |
| 2.18.10 | [Serving giant mixture-of-experts models](../docs/part-2-techniques/breakthroughs/10-giant-moe.md) | Why huge models became cheap to run | 9 |
| 2.18.11 | [Reasoning models and agents](../docs/part-2-techniques/breakthroughs/11-reasoning-agents.md) | The bottleneck moved twice in two years | 9 |
| 2.18.12 | [AI systems that write inference code](../docs/part-2-techniques/breakthroughs/12-ai-written-code.md) | The hard part is the honest test | 9 |
| 2.19.1 | [Character.AI: redesigning the model and cache](../docs/part-2-techniques/case-studies/01-character-ai.md) | Can a cent for an hour of chat still be too much? | 9 |
| 2.19.2 | [DeepSeek: the V3/R1 inference system](../docs/part-2-techniques/case-studies/02-deepseek-inference-system.md) | Does the famous 545% margin hold up when you redo the arithmetic? | 12 |
| 2.19.3 | [Moonshot (Kimi): Mooncake](../docs/part-2-techniques/case-studies/03-moonshot-mooncake.md) | Where does a gain of 525% come from, and what is left in real traffic? | 11 |
| 2.19.4 | [Cursor and Fireworks: speculative edits](../docs/part-2-techniques/case-studies/04-cursor-fireworks-speculative-edits.md) | How can a model write 1,000 tokens a second? | 9 |
| 2.19.5 | [Prompt caching at API providers](../docs/part-2-techniques/case-studies/05-prompt-caching-pricing.md) | Why can the seller with the lower list price cost more? | 9 |
| 2.19.6 | [Coding-agent traffic](../docs/part-2-techniques/case-studies/06-coding-agent-traffic.md) | What did 52 people's agents really send? | 10 |
| 2.19.7 | [vLLM and SGLang on rack-scale systems](../docs/part-2-techniques/case-studies/07-rack-scale-vllm-sglang.md) | Which step of a 25-fold gain is the rack? | 11 |
| 2.19.8 | [A production engine migration](../docs/part-2-techniques/case-studies/08-engine-migration.md) | How do you swap the engine under a busy service? | 10 |
| 2.19.9 | [When optimization goes wrong: three infrastructure bugs](../docs/part-2-techniques/case-studies/09-when-optimization-goes-wrong.md) | How did three bugs stay hidden for weeks? | 11 |
| 2.19.10 | [Same model, different answers](../docs/part-2-techniques/case-studies/10-same-model-different-answers.md) | Do two sellers of one model sell the same thing? | 10 |

### Part 3. Frameworks and software systems

| Page | Title | What it answers | Minutes |
|---|---|---|---|
| 3.0 | [How inference software developed](../docs/part-3-frameworks/3.00-history.md) | Which engine took what from which other one, and when did each idea become standard? | 24 |
| 3.1 | [vLLM](../docs/part-3-frameworks/deep-dives/3.01-vllm.md) | How is the most widely used open engine built, and who really controls it? | 22 |
| 3.2 | [SGLang](../docs/part-3-frameworks/deep-dives/3.02-sglang.md) | How did a language for prompts turn into vLLM's closest rival? | 20 |
| 3.3 | [TensorRT-LLM](../docs/part-3-frameworks/deep-dives/3.03-tensorrt-llm.md) | Why did NVIDIA's paid product drop NVIDIA's own engine? | 20 |
| 3.4 | [NVIDIA Dynamo](../docs/part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md) | What sits above the engine, and why is almost all of it off by default? | 20 |
| 3.5 | [llm-d and Kubernetes-based serving](../docs/part-3-frameworks/deep-dives/3.05-llm-d.md) | How long should a request wait for the server that already knows its text? | 19 |
| 3.6 | [The cache layer: LMCache, Mooncake and others](../docs/part-3-frameworks/deep-dives/3.06-cache-layer.md) | Why is naming a piece of memory harder than moving it? | 19 |
| 3.7 | [llama.cpp, ggml and the local stack](../docs/part-3-frameworks/deep-dives/3.07-llama-cpp-local.md) | How does one free program run models on almost any machine? | 19 |
| 3.8 | [Compilers and graph optimization](../docs/part-3-frameworks/layers/3.08-compilers.md) | Why do the large engines turn away from their compilers? | 13 |
| 3.9 | [Kernels and kernel languages](../docs/part-3-frameworks/layers/3.09-kernels.md) | Who writes the innermost programs, and what happens now that machines write them? | 12 |
| 3.10 | [Optimization toolkits](../docs/part-3-frameworks/layers/3.10-toolkits.md) | Which free tools shrink a model, and what do they cost in quality and money? | 13 |
| 3.11 | [Orchestration and routing](../docs/part-3-frameworks/layers/3.11-orchestration-routing.md) | What happens between "add a server" and the first answer? | 12 |
| 3.12 | [Structured output and agent runtimes](../docs/part-3-frameworks/layers/3.12-structured-output-runtimes.md) | Where does an agent's request spend its time when the model is not writing? | 12 |
| 3.13 | [Media and multimodal frameworks](../docs/part-3-frameworks/layers/3.13-media-frameworks.md) | Why do pictures, video and voice need other engines? | 12 |
| 3.14 | [One framework, many chips](../docs/part-3-frameworks/layers/3.14-one-framework-many-chips.md) | What does "vLLM runs on chip X" really promise? | 12 |
| 3.15 | [Framework comparison and selection guide](../docs/part-3-frameworks/3.15-comparison-guide.md) | Which engine fits which job, and what do the famous speed claims prove? | 13 |
| 3.16 | [Measuring and debugging performance](../docs/part-3-frameworks/3.16-measuring-performance.md) | How can a ruler be wrong, and how do you notice? | 12 |
| 3.17 | [Build a tiny inference engine](../docs/part-3-frameworks/3.17-tiny-engine.md) | What does each idea do when you switch it on, in about 500 lines? | 15 |
| 3.18 | [Hardware in one short chapter](../docs/part-3-frameworks/3.18-hardware.md) | What must the software do differently for each kind of chip, and why are chips now paired? | 23 |
| 3.19.1 | [vLLM: from university project to serving engine](../docs/part-3-frameworks/case-studies/01-vllm-history.md) | How do you change the engine while everybody is driving? | 10 |
| 3.19.2 | [SGLang: from prompt language to serving engine](../docs/part-3-frameworks/case-studies/02-sglang-history.md) | What do you keep when you give up your own invention? | 9 |
| 3.19.3 | [Hugging Face TGI: from leader to maintenance mode](../docs/part-3-frameworks/case-studies/03-tgi-maintenance.md) | What did a license protect, and what did it miss? | 9 |
| 3.19.4 | [TensorRT-LLM and Dynamo: why NVIDIA opened up](../docs/part-3-frameworks/case-studies/04-nvidia-opens-software.md) | Why would the richest chip maker feed its engine's rivals? | 10 |
| 3.19.5 | [Supporting a new model on release day](../docs/part-3-frameworks/case-studies/05-day-zero-support.md) | How long is it from "supported" to "correct"? | 9 |
| 3.19.6 | [ROCm and AMD: closing the software gap](../docs/part-3-frameworks/case-studies/06-rocm-amd.md) | Why does the gap open again with every new model? | 12 |

### Part 4. Company landscape

| Page | Title | What it answers | Minutes |
|---|---|---|---|
| 4.0 | [How the industry formed](../docs/part-4-companies/4.00-history.md) | Who tried to live from running models, and what became of them? | 27 |
| 4.1 | [Market map and 12 category briefs](../docs/part-4-companies/4.01-market-map.md) | Who sells what between a user and a chip, and what does it earn? | 41 |
| 4.2 | [The company database](../docs/part-4-companies/4.02-database.md) | Which 278 companies do we know, and how well? | 5 |
| 4.3.1 | [Baseten](../docs/part-4-companies/deep-dives/baseten.md) | What does an inference company priced at $26B to $30B own that a rival could not copy? | 15 |
| 4.3.2 | [Fireworks AI](../docs/part-4-companies/deep-dives/fireworks-ai.md) | What happens to a company with its own engine when two well-known customers leave within two weeks? | 16 |
| 4.3.3 | [Together AI](../docs/part-4-companies/deep-dives/together-ai.md) | What is a famous research name worth in a business of rented chips? | 15 |
| 4.3.4 | [Modal](../docs/part-4-companies/deep-dives/modal.md) | How do you sell seconds when chips are sold by the year? | 15 |
| 4.3.5 | [fal](../docs/part-4-companies/deep-dives/fal.md) | What does a shop for other people's models own? | 15 |
| 4.3.6 | [DeepInfra](../docs/part-4-companies/deep-dives/deepinfra.md) | Can thirty people win a price war with machines of their own? | 16 |
| 4.3.7 | [Inferact (vLLM)](../docs/part-4-companies/deep-dives/inferact.md) | How does the team behind vLLM earn money with something free? | 14 |
| 4.3.8 | [RadixArk (SGLang)](../docs/part-4-companies/deep-dives/radixark.md) | Why does the team behind SGLang say that its engine is not the business? | 13 |
| 4.3.9 | [Tensormesh (LMCache)](../docs/part-4-companies/deep-dives/tensormesh.md) | Will anybody pay for a shelf for a model's notes? | 13 |
| 4.3.10 | [Modular](../docs/part-4-companies/deep-dives/modular.md) | What did Qualcomm get for three billion dollars? | 15 |
| 4.3.11 | [Gimlet Labs](../docs/part-4-companies/deep-dives/gimlet-labs.md) | Can one model run on the chips of two makers at once, and does it pay? | 12 |
| 4.3.12 | [Anyscale (Ray)](../docs/part-4-companies/deep-dives/anyscale.md) | What is a company worth that steers a widely used free program? | 14 |
| 4.3.13 | [Red Hat inference (Neural Magic, llm-d)](../docs/part-4-companies/deep-dives/red-hat.md) | Who pays for a free engine that stands still? | 13 |
| 4.3.14 | [NVIDIA's inference software business](../docs/part-4-companies/deep-dives/nvidia.md) | Why does a chip maker give its inference software away? | 15 |
| 4.3.15 | [SiliconFlow](../docs/part-4-companies/deep-dives/siliconflow.md) | What do the accounts of a token seller show? | 16 |
| 4.3.16 | [OpenRouter (the wild card)](../docs/part-4-companies/deep-dives/openrouter.md) | How does a shop with 5.5% earn from falling prices? | 16 |
| 4.4 | [Thirty-five short profiles](../docs/part-4-companies/profiles/README.md) | Who else is there, from Groq to VAST Data? | 10 |
| 4.4.1 | [Chip makers judged by their software](../docs/part-4-companies/profiles/01-chip-makers.md) | How much of today's models really runs on each chip, and who has to do the work? | 15 |
| 4.4.2 | [Large clouds and GPU clouds](../docs/part-4-companies/profiles/02-clouds.md) | With what software do the clouds run models, and what does a developer get? | 15 |
| 4.4.3 | [Token sellers and platforms](../docs/part-4-companies/profiles/03-platforms.md) | What does a seller still own when engine, router and chips come from others? | 12 |
| 4.4.4 | [Agents, gateways and local programs](../docs/part-4-companies/profiles/04-agents-gateways-local.md) | Who sells the pieces around the model: the room in which an agent works, the door to many models, the program on your own computer? | 11 |
| 4.4.5 | [Pictures, video and voice](../docs/part-4-companies/profiles/05-media-and-voice.md) | Who sells pictures, moving pictures and voices made by models, and with what software? | 10 |
| 4.4.6 | [Smaller models, faster kernels, shelves for notes](../docs/part-4-companies/profiles/06-optimizers-and-stores.md) | Who makes a living from making models smaller, chips faster, or memory larger? | 10 |
| 4.5.1 | [Baseten, Fireworks and Together](../docs/part-4-companies/comparisons/01-baseten-fireworks-together.md) | Three hosts, one market: where do they differ? | 8 |
| 4.5.2 | [Modal and other serverless platforms](../docs/part-4-companies/comparisons/02-serverless-platforms.md) | Why does the same small job cost $12 or $770 a month? | 8 |
| 4.5.3 | [vLLM with Inferact, and SGLang with RadixArk](../docs/part-4-companies/comparisons/03-inferact-radixark.md) | Is it vLLM or SGLang, and does the company behind it matter? | 7 |
| 4.5.4 | [Private engines against open-source engines](../docs/part-4-companies/comparisons/04-private-vs-open-engines.md) | Who is faster, and who measured it? | 8 |
| 4.5.5 | [fal and other media-inference providers](../docs/part-4-companies/comparisons/05-media-inference.md) | Six shops sell the same models. What is the difference? | 8 |
| 4.6.1 | [How inference clouds reached very high valuations](../docs/part-4-companies/case-studies/01-valuations.md) | What must come true for a host to be worth $30 billion? | 9 |
| 4.6.2 | [Turning an open-source engine into a company](../docs/part-4-companies/case-studies/02-open-source-to-company.md) | How did older firms earn money with a free program? | 8 |
| 4.6.3 | [The compiler startups](../docs/part-4-companies/case-studies/03-compiler-startups.md) | Why did four firms that sold speed end up with chip makers? | 9 |
| 4.6.4 | [Why chip makers buy inference software companies](../docs/part-4-companies/case-studies/04-chip-makers-buy-software.md) | Which reasons do the buyers give themselves? | 7 |
| 4.6.5 | [A price war](../docs/part-4-companies/case-studies/05-price-war.md) | What happens when 48 sellers offer one model? | 10 |
| 4.6.6 | [One customer moved in-house, one moved out](../docs/part-4-companies/case-studies/06-in-house-and-out.md) | When does it pay to run a model oneself? | 8 |
| 4.6.7 | [A lost lead](../docs/part-4-companies/case-studies/07-lost-lead.md) | Why did fal overtake Replicate? | 7 |
| 4.7 | [In-house teams](../docs/part-4-companies/4.07-in-house-teams.md) | What do the large labs run themselves, and what do they still buy? | 10 |
| 4.8 | [Deals](../docs/part-4-companies/4.08-deals.md) | What becomes of a product after its maker is sold? | 12 |
| 4.9 | [People and origins](../docs/part-4-companies/4.09-people-origins.md) | Which laboratories stand behind the companies? | 11 |

### Part 5. Economics

| Page | Title | What it answers | Minutes |
|---|---|---|---|
| 5.1 | [Cost per token from first principles](../docs/part-5-economics/5.1-cost-per-token.md) (draft) | What does it cost to make a token, and which of the many inputs matters? | 11 |
| 5.2 | [Prices over time](../docs/part-5-economics/5.2-prices.md) (draft) | How fast do tokens get cheaper, and how much of that is cheaper computing? | 15 |
| 5.3 | [Where the margin goes](../docs/part-5-economics/5.3-margins.md) (draft) | Of a dollar that a customer pays for AI answers, who keeps how much? | 12 |
| 5.4 | [Business models](../docs/part-5-economics/5.4-business-models.md) (draft) | How do firms charge for inference, what does each way earn, and how does it fail? | 9 |
| 5.5 | [Demand](../docs/part-5-economics/5.5-demand.md) (draft) | Agents, long thinking and falling prices: do buyers spend more in the end, or less? | 12 |
| 5.6 | [Build, rent or buy the tokens](../docs/part-5-economics/5.6-build-rent-buy.md) (draft) | When does it pay to run a model yourself instead of buying its tokens? | 13 |

### Part 6. Synthesis

| Page | Title | What it answers | Minutes |
|---|---|---|---|
| 6.1 | [Which layer captures value?](../docs/part-6-synthesis/6.1-value-capture.md) (draft) | Which layer of inference keeps the money, and what does the chip industry teach about it? | 14 |
| 6.2 | [What AI-written optimization changes](../docs/part-6-synthesis/6.2-ai-written-optimization.md) (draft) | If AI can write fast inference code itself, what happens to the firms whose product is optimization? | 15 |
| 6.3 | [Scenarios to 2030](../docs/part-6-synthesis/6.3-scenarios.md) (draft) | How could the business of inference look in 2030, and what would show it early? | 15 |
| 6.4 | [One hundred diligence questions](../docs/part-6-synthesis/6.4-diligence-questions.md) (draft) | What should anybody ask who wants to understand a company in this field? | 15 |
| 6.5 | [The nine answers on one page](../docs/part-6-synthesis/6.5-nine-answers.md) (draft) | What does this whole repo say, in ten minutes, and how sure is it? | 13 |

### Reference

| Page | Title | What it answers | Minutes |
|---|---|---|---|
| R.1 | [Glossary](../docs/reference/glossary.md) (draft) | What does this word mean, in one plain sentence? |  |
| R.2 | [Sixty key papers](../docs/reference/key-papers.md) (draft) | Which papers made the field, what did each show, and which are worth your evening? | 16 |
| R.3 | [Master timeline](../docs/reference/master-timeline.md) (draft) | What happened when, across techniques, engines, models, prices, companies and chips? | 10 |
| R.4 | [Conversation guide](../docs/reference/conversation-guide.md) (draft) | How do I follow, and steer, a talk about AI inference with an engineer, a founder, a cloud seller, a buyer or an investor? | 8 |
| R.5 | [Fast path](../docs/reference/fast-path.md) (draft) | What should I read first if I do not have time for everything? | 4 |
| R.6 | [Flashcards](../docs/reference/flashcards.md) (draft) | Can you explain it without looking? | 90 |
<!-- nav:end -->
