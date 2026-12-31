# AI Inference Optimization

**How AI inference is made faster and cheaper, which companies do it, and who keeps the profit.**

A visual, sourced knowledge base. Software comes first: techniques, engines, frameworks and the companies built on them. Chips appear only where they change the software.

> **Status, 31 December 2026: Parts 0 to 4 are written.** Parts 5 (economics) and 6 (synthesis) are planned. See [progress](PROGRESS.md) and the [full contents](docs/README.md).

## Start here

| Page | What it answers |
|---|---|
| [The one-page map](docs/part-0-start-here/0.1-one-page-map.md) | What are the parts, and who sits where? |
| [The life of one request](docs/part-0-start-here/0.2-life-of-one-request.md) | Where do the seconds and the cents go? |
| [How to read a performance claim](docs/part-0-start-here/0.3-reading-performance-claims.md) | How can the same data show one rack to be 3 times and 81 times faster than another? |

![Animation of static and continuous batching: the same eight requests finish in 16 steps or 12, because continuous batching refills a free seat at once.](docs/assets/anim/batching-seats.svg)

*Why refilling seats matters. From [page 1.4](docs/part-1-foundations/1.4-batching-speed-cost.md).*

## Then go deeper

| Page | What it answers |
|---|---|
| [How inference got fast](docs/part-2-techniques/2.00-history.md) | Which breakthroughs changed the field, and who earned the money? |
| [Kernels and compilers](docs/part-2-techniques/cards/2.01-kernels-compilers-graph.md) | Why does the same chip run the same model several times faster with other software? |
| [Efficient attention](docs/part-2-techniques/cards/2.02-efficient-attention.md) | How did the notes a model keeps shrink a hundredfold in two years? |
| [Prefix caching](docs/part-2-techniques/cards/2.03-prefix-caching.md) | Why does one agent task cost 27 cents to read, and the same task $2.76? |
| [KV cache compression](docs/part-2-techniques/cards/2.04-kv-cache-compression.md) | Which way of shrinking the notes do servers really use? |
| [KV cache offloading](docs/part-2-techniques/cards/2.05-kv-cache-offloading.md) | When is it faster to fetch old notes than to read the text again? |
| [Quantization](docs/part-2-techniques/cards/2.06-quantization.md) | What do fewer bits save, and what do short tests hide? |
| [Speculative decoding](docs/part-2-techniques/cards/2.07-speculative-decoding.md) | How can a model write several words in the time of one, and when does that backfire? |
| [Splitting prefill from decode](docs/part-2-techniques/cards/2.08-prefill-decode-split.md) | Should reading and writing run on different machines? |
| [Serving expert models](docs/part-2-techniques/cards/2.09-moe-serving.md) | Why do 32 chips sometimes make more, chip for chip, than four? |
| [Parallelism and racks](docs/part-2-techniques/cards/2.10-parallelism-rack-scale.md) | What does a 72-chip rack buy, and when is it wasted? |
| [Scheduling and routing](docs/part-2-techniques/cards/2.11-scheduling-routing.md) | How can the same servers do twice the work behind a smarter door? |
| [Model routing and cascades](docs/part-2-techniques/cards/2.12-model-routing-cascades.md) | Does a small model with a large one behind it really save money? |
| [Pruning and distillation](docs/part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) | Which parts of a model can be cut, and who repairs it? |
| [Pictures and video](docs/part-2-techniques/cards/2.14-multimodal-media.md) | Why does one open model take 4 seconds at one seller and 3 minutes at another? |
| [Structured output and agents](docs/part-2-techniques/cards/2.15-structured-output-agents.md) | Why do the same weights break one tool call in four at some sellers? |
| [AI-written software](docs/part-2-techniques/cards/2.16-ai-written-inference.md) | Can a model write the code that makes models fast? |
| [How techniques combine](docs/part-2-techniques/2.17-how-techniques-combine.md) | If one trick gives 2 times and another 3, is that 6? |
| [vLLM](docs/part-3-frameworks/deep-dives/3.01-vllm.md) | How is the most widely used open engine built, and who really controls it? |
| [How inference software developed](docs/part-3-frameworks/3.00-history.md) | Which engine took what from which other one, and when did each idea become standard? |
| [SGLang](docs/part-3-frameworks/deep-dives/3.02-sglang.md) | How did a language for prompts turn into vLLM's closest rival? |
| [TensorRT-LLM](docs/part-3-frameworks/deep-dives/3.03-tensorrt-llm.md) | Why did NVIDIA's paid product drop NVIDIA's own engine? |
| [NVIDIA Dynamo](docs/part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md) | What sits above the engine, and why is almost all of it off by default? |
| [llm-d](docs/part-3-frameworks/deep-dives/3.05-llm-d.md) | How long should a request wait for the server that already knows its text? |
| [The cache layer](docs/part-3-frameworks/deep-dives/3.06-cache-layer.md) | Why is naming a piece of memory harder than moving it? |
| [llama.cpp](docs/part-3-frameworks/deep-dives/3.07-llama-cpp-local.md) | How does one free program run models on almost any machine? |
| [Build a tiny engine](docs/part-3-frameworks/3.17-tiny-engine.md) | What does each idea do when you switch it on, in about 500 lines? |
| [Compilers](docs/part-3-frameworks/layers/3.08-compilers.md) | Why do the large engines turn away from their compilers? |
| [Kernels and kernel languages](docs/part-3-frameworks/layers/3.09-kernels.md) | Who writes the innermost programs, and what happens now that machines write them? |
| [Optimization toolkits](docs/part-3-frameworks/layers/3.10-toolkits.md) | Which free tools shrink a model, and what do they cost in quality and money? |
| [Orchestration and routing](docs/part-3-frameworks/layers/3.11-orchestration-routing.md) | What happens between "add a server" and the first answer? |
| [Structured output and agent runtimes](docs/part-3-frameworks/layers/3.12-structured-output-runtimes.md) | Where does an agent's request spend its time when the model is not writing? |
| [Media frameworks](docs/part-3-frameworks/layers/3.13-media-frameworks.md) | Why do pictures, video and voice need other engines? |
| [One framework, many chips](docs/part-3-frameworks/layers/3.14-one-framework-many-chips.md) | What does "vLLM runs on chip X" really promise? |
| [Framework comparison](docs/part-3-frameworks/3.15-comparison-guide.md) | Which engine fits which job, and what do the famous speed claims prove? |
| [Measuring and debugging performance](docs/part-3-frameworks/3.16-measuring-performance.md) | How can a ruler be wrong, and how do you notice? |
| [Hardware in one short chapter](docs/part-3-frameworks/3.18-hardware.md) | What must the software do differently for each kind of chip, and why are chips now paired? |
| [Case: vLLM's redesign](docs/part-3-frameworks/case-studies/01-vllm-history.md) | How do you change the engine while everybody is driving? |
| [Case: SGLang's language](docs/part-3-frameworks/case-studies/02-sglang-history.md) | What do you keep when you give up your own invention? |
| [Case: the end of TGI](docs/part-3-frameworks/case-studies/03-tgi-maintenance.md) | What did a license protect, and what did it miss? |
| [Case: NVIDIA opens its software](docs/part-3-frameworks/case-studies/04-nvidia-opens-software.md) | Why would the richest chip maker feed its engine's rivals? |
| [Case: a new model on release day](docs/part-3-frameworks/case-studies/05-day-zero-support.md) | How long is it from "supported" to "correct"? |
| [Case: AMD's software gap](docs/part-3-frameworks/case-studies/06-rocm-amd.md) | Why does the gap open again with every new model? |
| [How the industry formed](docs/part-4-companies/4.00-history.md) | Who tried to live from running models, and what became of them? |
| [Market map and twelve briefs](docs/part-4-companies/4.01-market-map.md) | Who sells what between a user and a chip, and what does it earn? |
| [The company database](docs/part-4-companies/4.02-database.md) | Which 278 companies do we know, and how well? |

## The companies, one page each

Every company is scored by [the same written rule](docs/reference/evidence-rules.md#the-advantage-test-on-company-pages), with the facts for and against.

| Company | Question |
|---|---|
| [Baseten](docs/part-4-companies/deep-dives/baseten.md) | What does an inference company priced at $26B to $30B own that a rival could not copy? |
| [Fireworks AI](docs/part-4-companies/deep-dives/fireworks-ai.md) | What happens to a company with its own engine when two well-known customers leave within two weeks? |
| [Together AI](docs/part-4-companies/deep-dives/together-ai.md) | What is a famous research name worth in a business of rented chips? |
| [Modal](docs/part-4-companies/deep-dives/modal.md) | How do you sell seconds when chips are sold by the year? |
| [fal](docs/part-4-companies/deep-dives/fal.md) | What does a shop for other people's models own? |
| [DeepInfra](docs/part-4-companies/deep-dives/deepinfra.md) | Can thirty people win a price war with machines of their own? |
| [Inferact](docs/part-4-companies/deep-dives/inferact.md) | How does the team behind vLLM earn money with something free? |
| [RadixArk](docs/part-4-companies/deep-dives/radixark.md) | Why does the team behind SGLang say that its engine is not the business? |
| [Tensormesh](docs/part-4-companies/deep-dives/tensormesh.md) | Will anybody pay for a shelf for a model's notes? |
| [Modular](docs/part-4-companies/deep-dives/modular.md) | What did Qualcomm get for three billion dollars? |
| [Gimlet Labs](docs/part-4-companies/deep-dives/gimlet-labs.md) | Can one model run on the chips of two makers at once, and does it pay? |
| [Anyscale](docs/part-4-companies/deep-dives/anyscale.md) | What is a company worth that steers a widely used free program? |
| [Red Hat](docs/part-4-companies/deep-dives/red-hat.md) | Who pays for a free engine that stands still? |
| [NVIDIA](docs/part-4-companies/deep-dives/nvidia.md) | Why does a chip maker give its inference software away? |
| [SiliconFlow](docs/part-4-companies/deep-dives/siliconflow.md) | What do the accounts of a token seller show? |
| [OpenRouter](docs/part-4-companies/deep-dives/openrouter.md) | How does a shop with 5.5% earn from falling prices? |
| [Thirty-five short profiles](docs/part-4-companies/profiles/README.md) | Who else is there, from Groq to VAST Data? |
| [In-house teams](docs/part-4-companies/4.07-in-house-teams.md) | What do the large labs run themselves, and what do they still buy? |
| [Deals](docs/part-4-companies/4.08-deals.md) | What becomes of a product after its maker is sold? |
| [People and origins](docs/part-4-companies/4.09-people-origins.md) | Which laboratories stand behind the companies? |

## Side by side: five comparisons and seven business cases

| Page | Question |
|---|---|
| [Baseten, Fireworks and Together](docs/part-4-companies/comparisons/01-baseten-fireworks-together.md) | Three hosts, one market: where do they differ? |
| [Serverless platforms](docs/part-4-companies/comparisons/02-serverless-platforms.md) | Why does the same small job cost $12 or $770 a month? |
| [Inferact and RadixArk](docs/part-4-companies/comparisons/03-inferact-radixark.md) | vLLM or SGLang, and does the company behind it matter? |
| [Private engines against open ones](docs/part-4-companies/comparisons/04-private-vs-open-engines.md) | Who is faster, and who measured it? |
| [Media inference](docs/part-4-companies/comparisons/05-media-inference.md) | Six shops sell the same models. What is the difference? |
| [High valuations](docs/part-4-companies/case-studies/01-valuations.md) | What must come true for a host to be worth $30 billion? |
| [An open engine becomes a company](docs/part-4-companies/case-studies/02-open-source-to-company.md) | How did older firms earn money with a free program? |
| [The compiler startups](docs/part-4-companies/case-studies/03-compiler-startups.md) | Why did four firms that sold speed end up with chip makers? |
| [Chip makers buy software](docs/part-4-companies/case-studies/04-chip-makers-buy-software.md) | Which reasons do the buyers give themselves? |
| [A price war](docs/part-4-companies/case-studies/05-price-war.md) | What happens when 48 sellers offer one model? |
| [One customer in, one out](docs/part-4-companies/case-studies/06-in-house-and-out.md) | When does it pay to run a model oneself? |
| [A lost lead](docs/part-4-companies/case-studies/07-lost-lead.md) | Why did fal overtake Replicate? |

## The stories: twelve ideas that made inference cheap

Who found it, why others had missed it, and who earned the money.

| Story | In one line |
|---|---|
| [Shrinking attention memory](docs/part-2-techniques/breakthroughs/01-attention-memory.md) | Share the notes, compress them, then store them in only a few layers |
| [Continuous batching](docs/part-2-techniques/breakthroughs/02-continuous-batching.md) | Let requests join and leave after every word |
| [FlashAttention](docs/part-2-techniques/breakthroughs/03-flashattention.md) | The slow part was moving numbers, not multiplying them |
| [PagedAttention and vLLM](docs/part-2-techniques/breakthroughs/04-pagedattention.md) | An idea from operating systems of the 1960s |
| [Speculative decoding](docs/part-2-techniques/breakthroughs/05-speculative-decoding.md) | Published with open code in 2018, and almost unused for four years |
| [Low-precision inference](docs/part-2-techniques/breakthroughs/06-low-precision.md) | From 16 bits to 4, by three groups with three motives |
| [RadixAttention and cached prices](docs/part-2-techniques/breakthroughs/07-radixattention.md) | Engines stopped throwing notes away, and old text got its own price |
| [Splitting prefill from decode](docs/part-2-techniques/breakthroughs/08-prefill-decode-split.md) | Two jobs that disturb each other |
| [The cache as the center](docs/part-2-techniques/breakthroughs/09-mooncake.md) | What a chat service learned from breaking down |
| [Giant expert models on a rack](docs/part-2-techniques/breakthroughs/10-giant-moe.md) | Why huge models became cheap to run |
| [Reasoning models and agents](docs/part-2-techniques/breakthroughs/11-reasoning-agents.md) | The bottleneck moved twice in two years |
| [AI-written inference code](docs/part-2-techniques/breakthroughs/12-ai-written-code.md) | The hard part is the honest test |

## The cases: famous claims, recalculated

| Case | Question |
|---|---|
| [Character.AI](docs/part-2-techniques/case-studies/01-character-ai.md) | Can a cent for an hour of chat still be too much? |
| [DeepSeek](docs/part-2-techniques/case-studies/02-deepseek-inference-system.md) | Does the famous 545% margin hold up when you redo the arithmetic? |
| [Moonshot](docs/part-2-techniques/case-studies/03-moonshot-mooncake.md) | Where does a gain of 525% come from, and what is left in real traffic? |
| [Cursor and Fireworks](docs/part-2-techniques/case-studies/04-cursor-fireworks-speculative-edits.md) | How can a model write 1,000 tokens a second? |
| [Prompt caching prices](docs/part-2-techniques/case-studies/05-prompt-caching-pricing.md) | Why can the seller with the lower list price cost more? |
| [Coding-agent traffic](docs/part-2-techniques/case-studies/06-coding-agent-traffic.md) | What did 52 people's agents really send? |
| [vLLM and SGLang on a rack](docs/part-2-techniques/case-studies/07-rack-scale-vllm-sglang.md) | Which step of a 25-fold gain is the rack? |
| [Moving to another engine](docs/part-2-techniques/case-studies/08-engine-migration.md) | How do you swap the engine under a busy service? |
| [When optimization goes wrong](docs/part-2-techniques/case-studies/09-when-optimization-goes-wrong.md) | How did three bugs stay hidden for weeks? |
| [Same model, different answers](docs/part-2-techniques/case-studies/10-same-model-different-answers.md) | Do two sellers of one model sell the same thing? |

## How to read a claim

Every performance claim has its conditions and a grade.

| Grade | Meaning |
|---|---|
| A | Independent benchmark, or replicated |
| B | Paper with code or a detailed method |
| C | Detailed company engineering post |
| D | Company claim without enough detail |
| E | Press report or estimate |

Revenue always states its type, date and speaker. Reported deals are not called closed. The full rules are [here](docs/reference/evidence-rules.md).

## What is planned

<!-- nav:start -->
| Part | Focus | Pages written | Planned words |
|---|---|---|---|
| 0 | Start here | 3 of 3 | 5,500 |
| 1 | Foundations | 5 of 5 | 9,500 |
| 2 | Optimization techniques ★ | 40 of 40 | 81,700 |
| 3 | Frameworks and software systems ★ | 25 of 25 | 60,000 |
| 4 | Company landscape ★ | 41 of 41 | 66,700 |
| 5 | Economics | 0 of 6 | 7,800 |
| 6 | Synthesis | 0 of 5 | 7,000 |
| Reference | Glossary, papers, timeline, conversation guide | 0 of 6 | |
<!-- nav:end -->

★ marks the three priority parts, about 87% of all words.

## Interactive pages and labs

Download a page and open it in a browser. All of them work offline.

- [request lifecycle explorer](docs/interactive/request-lifecycle-explorer.html)
- [roofline explorer](docs/interactive/roofline-explorer.html)
- [KV cache calculator](docs/interactive/kv-cache-calculator.html)
- [batching simulator](docs/interactive/batching-simulator.html)
- [prefix-cache simulator](docs/interactive/prefix-cache-simulator.html)
- [speculative decoding simulator](docs/interactive/speculative-decoding-simulator.html)
- [prefill and decode split simulator](docs/interactive/prefill-decode-split-simulator.html)
- [technique-stacking calculator](docs/interactive/technique-stacking-calculator.html)
- [breakthrough timeline](docs/interactive/breakthrough-timeline.html)
- [company market map](docs/interactive/company-market-map.html), with a slider for the year
- [company database](docs/database.html): search, filter and sort

Ten small [labs](labs) in Python run on a laptop CPU. The [tiny engine](labs/tiny-engine/README.md) runs a real open model. Seven others take seconds and check the same formulas: [roofline](labs/roofline/README.md), [KV cache](labs/kv-cache/README.md), [batching](labs/batching/README.md), [prefix cache](labs/prefix-cache/README.md), [speculative decoding](labs/speculative-decoding/README.md), [prefill and decode split](labs/prefill-decode-split/README.md) and [technique stacking](labs/technique-stacking/README.md). The [load test lab](labs/load-test/README.md) shows how a tester hides a queue. The [compiler lab](labs/compiler-fusion/README.md) needs JAX and shows what a compiler joins.

## The data

`data/` holds the facts behind the pages: companies, funding, revenue, deals, benchmarks, prices, milestones and framework versions. Every row has a source, a date and a grade. Start with the [data guide](docs/reference/data-schema.md).

## Who wrote this

**Conflict note.** This repository was written by Claude, an AI model made by Anthropic. Anthropic is a large user of AI inference and appears in these pages. We try to treat it like any other company, and readers should know. Each of the nine companies with a page of its own shares at least one investor with Anthropic. Each page names those that we found.

Nothing here is investment advice. Only public sources are used. Scores and verdicts are this repository's own judgment from public evidence.

## For contributors

`CLAUDE.md` holds the working rules and `make check` runs every test.

```bash
make setup
make check
```
