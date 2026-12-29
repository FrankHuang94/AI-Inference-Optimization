# BUILD SPEC: AI-Inference-Optimization (for Claude Code)

**A software-first knowledge base on inference techniques, frameworks and the companies built on them**

> **Operator notes (for the human; Claude Code can skip this box)**
>
> 1. On GitHub, create a new **private** repository named `AI-Inference-Optimization` and upload this file.
> 2. Open Claude Code in the cloud, choose the repository, and use an environment with **Network access set to Full**.
> 3. Paste the **Session 1** prompt from Appendix A. It builds the foundation and four sample pages, then stops for your review.
> 4. Build the rest **one session at a time, in order**. Start a new session for each row of the session table in section 8.
> 5. Before starting the next session, merge any open pull request, so the new session starts from the finished work.

---

## 0. Settings

```yaml
repo: FrankHuang94/AI-Inference-Optimization
focus: software_and_frameworks  # hardware appears only as far as it explains software
visibility: private              # company judgments; change to public only after the owner reviews it
prose_words_target: 230000       # range 200,000 to 250,000; a ceiling, not a goal
priority_parts: [2, 3, 4]        # about 87% of all words, and the strictest review
fast_path_words: 25000           # a marked route through the most important pages
company_database_target: 150     # structured records, not 150 essays
pilot_stop: true                 # stop once after the four sample pages
gpu_required: false              # every lab runs on a laptop CPU
chinese_edition: false           # translate only after the English edition passes final QA
```

---

## 1. Mission

Build a visual, well-sourced database that explains **how AI inference is made faster and cheaper, which companies do it, and who keeps the profit.**

**Software first.** The main subject is software: techniques, engines, serving frameworks, compilers, kernels and the companies built on them. Explain a chip only when it changes how the software is written or which framework wins. At least 90% of the words in Parts 2 to 4 should be about software. If a page starts to read like a chip review, shorten it and return to the software question.

Act as a senior inference engineer who has run large-scale model serving, working with an industry analyst who knows infrastructure and semiconductor markets.

### The nine questions the finished repo must answer
1. Where do the time and money go when a model answers a request?
2. What are the main optimization techniques, how does each work, and how much does each really save?
3. Which techniques combine well, and which cancel each other out?
4. Which layer matters most: model design, kernel, engine, cluster software or chip?
5. Who are the companies, what does each really do, and what is its advantage?
6. Why have token prices fallen so fast, and which businesses can still earn good margins?
7. How did inference get here: which breakthroughs changed the field, who made them, and who earned the money?
8. How are the main frameworks built inside, how do they really differ, and which one fits which job?
9. If AI systems can now write fast inference code themselves, what happens to companies whose product is optimization?

### Reader
A finance and strategy professional with deep semiconductor-industry experience. Understands chips, memory, foundries and valuation. Not a software engineer, but wants to understand how the software is built. Explain code in plain English first, then show short, annotated excerpts. Wants pictures, plain English, worked numbers and honest skepticism. Use semiconductor analogies where they fit, and say where they fail.

**Privacy and sourcing:** never write the reader's name, employer or career plans in the repo. **Use public sources only.** Treat any company the same way, including large chip companies: no insider framing, no speculation about undisclosed plans, and no recommendations written for a particular corporate buyer.

---

## 2. Build on the existing repositories

Clone these read-only, outside this repository, and read them before writing. **Never modify them.** Link with `https://github.com/FrankHuang94/<repo>/blob/HEAD/<path>`, because some default branches are not `main`.

| Repository | What it has | Gap this repo must fill |
|---|---|---|
| `ai_inference_claude` | 103 files, about 115,000 words on fundamentals, KV cache, batching, quantization, speculative decoding, serving and a few companies | Written in June 2026. No source links, diagrams or charts. Only seven company pages |
| `vllm_sglang_claude` | 20 chapters, about 154,000 words on the two main open-source engines | Same date and same gaps. One chapter on the market |
| `model_quantization_claude` | Quantization, edge chips and vendors, with charts and data files; updated December 2026 | Strong already. Link to it for edge AI and number formats |
| `ML_AI_Algorithm_Calude_Sonet_5` | Short chapters on inference techniques | Link for basics |
| `datacenter_networking_claude`, `nvidia_deep_dive_claude`, `custom_asic_claude_opus` | Networking, NVIDIA's stack, custom chips | Check the contents, then link instead of repeating |

**Rules**
- This repo explains each technique in a short, visual, current form and adds evidence, economics and companies. It does not rewrite the older deep dives.
- **Audit before linking.** The two June repos have no citations. For each page you link, check its key claims. Record errors and outdated statements in `docs/reference/audit-of-earlier-repos.md` with a source for each correction. Do not repeat an unverified number from them.
- Reuse the best conventions from `quant_trading_claude` and `data_tech_db_claude`: evidence tags, data files as the single source of truth, generated charts, and automatic checks.

---

## 3. Content

Store the page list in `data/outline.yml` and generate the navigation from it.

| Part | Focus | Approximate words |
|---|---|---|
| 0 and 1 | Start here and foundations | 15,000 |
| **2** | **Optimization techniques, history, breakthroughs, case studies** ★ | **80,000** |
| **3** | **Frameworks and software systems, history, case studies** ★ | **60,000** |
| **4** | **Companies, strategy, business case studies** ★ | **60,000** |
| 5 and 6 | Economics and synthesis | 15,000 |

**Three reusable formats carry Parts 2 to 4.**

**Breakthrough story** (about 1,200 words): the problem before · who solved it and where they worked · the insight in plain English, with a before-and-after picture · why others had missed it · the original result, with conditions · how it spread, from paper to open source to product · what it made obsolete · who made money from it · what has replaced or improved it · the closest semiconductor comparison.

**Case study** (about 1,500 words): the organization and workload · the constraint they faced · what they changed, step by step, with an architecture picture · which technique cards it uses · results with full conditions and an evidence grade · an independent check of the arithmetic · what was not disclosed · what others could and could not copy · the lesson. Use only cases with a primary source. Say clearly when the only source is the vendor.

**Development history:** a dated timeline, a family tree showing what led to what, the three turning points, and the dead ends. Every date needs a primary source.

### Part 0. Start here (3 pages)
- **0.1 The one-page map.** Every layer from application to chip, with techniques and companies placed on it.
- **0.2 The life of one request.** Follow a single question from typing to the last word, with time and cost at each step.
- **0.3 How to read a performance claim.** Latency, throughput, interactivity, cost per token, goodput, and the ten most common ways benchmarks mislead.

### Part 1. Foundations (5 pages)
- **1.1 Prefill and decode.** Two different jobs with two different bottlenecks.
- **1.2 Memory, bandwidth and the roofline.** Why a chip with more compute may not be faster.
- **1.3 The KV cache.** What it is, how large it gets, and why it shapes the whole industry. One full calculation for a current model.
- **1.4 Batching and the speed-against-cost curve.** Why the same hardware can have very different costs per token.
- **1.5 Workloads.** Chat, coding agents, reasoning, long documents, voice, images and video, and overnight batch work. How each changes what should be optimized.

### Part 2. Optimization techniques ★

**2.0 How inference got fast: a history.** From early Transformer serving to today. Divide it into eras, and for each era name the main bottleneck, the winning idea and the companies it created. Include a large family tree of techniques and one chart that separates gains from hardware, software and model design.

**The 16 technique cards** (about 2,800 words each)

2.1 Kernels, compilers and graph optimization · 2.2 Efficient attention designs · 2.3 Prefix caching and cache reuse · 2.4 KV cache compression · 2.5 KV cache offloading and storage tiers · 2.6 Quantization and number formats · 2.7 Speculative decoding and multi-token prediction · 2.8 Splitting prefill from decode · 2.9 Serving mixture-of-experts models · 2.10 Parallelism and rack-scale serving · 2.11 Scheduling and cache-aware routing · 2.12 Model routing, cascades and smaller models · 2.13 Pruning, sparsity and distillation · 2.14 Multimodal and media generation · 2.15 Structured output, tool calls and agent-specific optimization · 2.16 AI-written inference software

**Every technique card uses this template:**
1. The idea in 30 seconds, and an everyday comparison
2. Picture: before and after, plus an animation of the mechanism
3. **Development history:** first paper, key improvements, current best version, and dead ends, shown as a timeline
4. **The breakthrough:** the one insight that made it work, and what changed because of it
5. How it works, step by step, with simple pseudocode
6. **Main variants compared** in a table: how each differs, best use and maturity
7. Which bottleneck it removes: compute, memory size, memory bandwidth, network or idle time
8. Worked example with real numbers
9. Evidence table: source, model, hardware, precision, input and output length, speed per user, baseline, gain, evidence grade
10. **Mini case study:** one named production use, about 300 words
11. When it helps, when it fails, and the cost in quality, memory, complexity or reliability
12. **Framework support:** which engines have it, since which version, how it is switched on, and known limits. Then who invented it and which companies sell it
13. Commodity test: how long did it take to go from paper to open source to standard feature?
14. What changed in the last six months, and the open problems

**2.17 How techniques combine.** An interaction matrix, a worked path from a plain setup to a fully optimized one, and a decision guide by workload.

**2.18 Twelve breakthrough stories**
1. Shrinking attention memory: multi-query, then grouped-query, then latent attention
2. Continuous batching (Orca)
3. FlashAttention
4. PagedAttention and the birth of vLLM
5. Speculative decoding, from the first papers to multi-token prediction
6. Low-precision inference, from 8-bit to today's 4-bit formats
7. RadixAttention, and how cached tokens became a price on every API menu
8. Splitting prefill from decode (Splitwise, DistServe)
9. The cache as the center of the system (Mooncake)
10. Serving giant mixture-of-experts models across many machines
11. Reasoning models and agents, and how they changed what must be optimized
12. AI systems that write inference code

**2.19 Ten engineering case studies**
1. Character.AI: redesigning the model and cache to cut serving cost
2. DeepSeek: the published V3/R1 inference system, with a full rebuild of its cost and revenue arithmetic
3. Moonshot (Kimi): Mooncake
4. Cursor and Fireworks: speculative edits for code
5. Prompt caching at major API providers: how a systems feature changed pricing
6. Coding-agent traffic: what measured workloads show about caching and cost
7. vLLM and SGLang on rack-scale systems: what each reported step contributed
8. A production team that moved from one engine to another: why, how, and what it gained
9. **When optimization goes wrong:** Anthropic's September 2025 public review of three infrastructure bugs that reduced answer quality
10. **Same model, different answers:** evidence that providers serving the same open model can differ in quality, and how to test for it

Replace any case that lacks a strong primary source, and record why.

### Part 3. Frameworks and software systems ★

**3.0 How inference software developed.** From early model servers to today's engines and cluster control systems. Include a family tree showing which project borrowed which idea from another, and mark when each idea became a standard feature everywhere.

**Seven framework deep dives** (about 3,000 words each)
- **3.1 vLLM**
- **3.2 SGLang**
- **3.3 TensorRT-LLM**
- **3.4 NVIDIA Dynamo**
- **3.5 llm-d and Kubernetes-based serving**
- **3.6 The cache layer:** LMCache, Mooncake and similar systems
- **3.7 llama.cpp, ggml and the local stack:** Ollama, MLX and others. Link to `model_quantization_claude` for edge depth

**Every framework deep dive uses this template:**
1. What it is, in 30 seconds, and the problem it was created to solve
2. **Development history:** founders, first release, turning points, rewrites, and mistakes that were later corrected
3. **Architecture picture:** every major component, and what each one does
4. **Follow one request through the code:** from the API call to the last token, with links to the real source files at one fixed commit
5. **The core idea:** the design choice that made it different, with a short annotated code excerpt
6. Scheduler, memory manager, model runner and kernel layer, each explained with a picture
7. How it runs on several machines
8. **Support table:** which of the 16 techniques it has, since which version, and how mature each is
9. Chips supported, and how much work a new chip requires
10. **Setup guide:** a sensible starting configuration, the ten settings that matter most, and what each one trades off
11. Independent performance evidence, with full conditions
12. Community health: who contributes, who decides, licence, release pace, and dependence on one company
13. Strengths, weaknesses, common production problems, and when not to use it
14. The companies built on it or competing with it

**Seven software-layer chapters** (about 2,000 words each)
- **3.8 Compilers and graph optimization.** torch.compile, XLA, MLIR, TVM, ONNX Runtime and others. Why many production engines still rely on handwritten kernels.
- **3.9 Kernels and kernel languages.** CUDA, ROCm, Triton, Mojo and newer options. What the "software moat" is made of.
- **3.10 Optimization toolkits.** Tools for quantization, pruning, speculative-decoding training and automatic tuning.
- **3.11 Orchestration and routing.** Ray Serve, KServe, gateways, autoscaling, cold starts and cache-aware routing.
- **3.12 Structured output and agent runtimes.** Grammar engines, tool-call parsers, long sessions and code sandboxes.
- **3.13 Media and multimodal frameworks.** Engines for images, video and speech.
- **3.14 One framework, many chips.** How engines support NVIDIA, AMD, Google TPU, AWS and others, and where support is only partial.

**3.15 Framework comparison and selection guide.** One feature matrix, one decision tree by workload, and a list of comparisons that are unfair or out of date.

**3.16 Measuring and debugging performance.** How to benchmark an engine honestly, read a profile, find the bottleneck and test answer quality after a change.

**3.17 Build a tiny inference engine.** A step-by-step guide to a small Python engine, under 1,000 lines, that runs a small open model on a laptop CPU. Each step adds one idea and measures the effect: basic generation, KV cache, continuous batching, paged memory, prefix caching, speculative decoding, structured output. Compare its design with vLLM and SGLang. This page connects Part 2 to Part 3.

**3.18 Hardware in one short chapter** (about 4,000 words, the only hardware chapter). GPUs, cloud chips and specialized chips, memory and networking, and why vendors now pair one chip for prefill with another for decode. For each, answer only this: **what must the software do differently, and which frameworks support it?** Link to `nvidia_deep_dive_claude` and `custom_asic_claude_opus` for the rest.

**3.19 Six framework case studies**
1. vLLM: from a university project to a widely used serving engine, including its major redesign
2. SGLang: how a programming language for prompts became a serving engine
3. Hugging Face TGI: how an early leader ended in maintenance mode
4. TensorRT-LLM and Dynamo: why NVIDIA opened its software and moved up to the cluster
5. Supporting a new model on release day: what engine teams actually have to change
6. ROCm and AMD: closing the software gap, measured over time

### Part 4. Company landscape ★

Cover companies that **build or sell inference software**. Chip makers appear in the database and in short profiles, judged by their software.

**4.0 How the industry formed.** From model-hosting tools and compiler startups to inference clouds. Show the waves of entry, the shake-outs, and how each technical breakthrough created or removed a business.

**4.1 Market map and 12 category briefs** (about 500 words each). Inference clouds, serverless and developer platforms, media inference, engine companies, cache and memory software, compiler and optimization software, routing and orchestration, model compression, large clouds, AI labs' in-house teams, local and edge software, and chip makers' software. For each: what customers buy, how it developed, leaders, which open-source frameworks it depends on, typical economics, commodity risk and outlook.

**4.2 The database.** `data/companies.csv` with about 150 companies, at least 70% of them software or services (fields in section 4).

**4.3 Sixteen deep dives** of about 1,800 words: Baseten, Fireworks AI, Together AI, Modal, fal, DeepInfra, Inferact (vLLM), RadixArk (SGLang), Tensormesh (LMCache), Modular, Gimlet Labs, Anyscale (Ray), Red Hat's inference business (including Neural Magic and llm-d), NVIDIA's inference software business, one Chinese provider chosen on evidence, and one wild card that you justify.

**4.4 Thirty-five short profiles** of about 300 words. Include Groq, Cerebras, SambaNova, Etched and AMD here, focused on their software and developer experience.

**Deep-dive template:** snapshot · **founding story and what the founders built before** · **timeline of product, pivots and funding** · what customers buy · **software stack picture: open-source parts, private parts and rented parts** · technical approach mapped to the technique cards · **the technical breakthrough or insight behind the company** · contributions to open source · independent performance evidence · **one customer case study** · customers with evidence level · pricing · revenue with its basis · whether it owns or rents GPUs · **main competitors and why customers choose or leave** · **advantage test** · bull case, bear case and the fact that would settle it.

**Advantage test.** Score each from 0 to 5 with evidence: speed or cost lead, workflow and developer lock-in, influence over an open-source project, access to GPUs, customer relationships, proprietary data on workloads, talent, neutrality across chips and models, and cost of capital. Then answer: could a well-funded rival or an AI coding system copy this in 12 months? Verdict: durable, temporary or unproven.

**4.5 Five head-to-head comparisons**
1. Baseten, Fireworks and Together
2. Modal and other serverless platforms
3. vLLM with Inferact, and SGLang with RadixArk
4. Private engines against open-source engines: who is faster, for how long, and how do we know?
5. fal and other media-inference providers

**4.6 Seven business case studies** (about 900 words each)
1. How inference clouds went from commodity hosting to very high valuations: what changed, and what is assumed
2. Turning an open-source engine into a company: vLLM, SGLang and LMCache
3. The compiler startups: OctoAI, Deci, CentML and Modular
4. Why chip makers buy inference software companies
5. A price war: what happened to providers serving the same open models
6. A customer that moved in-house, and one that moved out
7. An engine or company that lost its lead, and why

**4.7 In-house teams.** What OpenAI, Anthropic, Google, Meta, DeepSeek and others have disclosed about their own inference software, and what that leaves for outside vendors.

**4.8 Deals.** Software acquisitions, licensing deals and team hires since 2023: price, structure, reason and result. Separate completed acquisitions from license-and-hire deals and from press reports.

**4.9 People and origins.** University labs, open-source projects and founder backgrounds, shown as a network picture.

### Part 5. Economics (6 pages)
- **5.1 Cost per token from first principles.** Hardware, power, use rate, software efficiency and staff.
- **5.2 Prices over time.** A consistent price index, separating cheaper computing from smaller models and price cuts.
- **5.3 Where the margin goes.** Chip maker, cloud, inference provider, model owner and application. Reconcile conflicting margin estimates.
- **5.4 Business models.** Per token, per GPU-hour, dedicated deployment, software license and support. Unit economics for each.
- **5.5 Demand.** Agents, reasoning and falling prices: does cheaper inference increase total spending?
- **5.6 Build, rent or buy an API.** A decision model with a break-even chart.

### Part 6. Synthesis (5 pages)
- **6.1 Which layer captures value?** Compare with foundries, chip-design software and IP licensing.
- **6.2 What AI-written optimization changes.** Evidence, limits, winners and losers.
- **6.3 Scenarios to 2030** with signposts and dates.
- **6.4 One hundred diligence questions** by company type, with strong and evasive answers for the 30 most important.
- **6.5 The nine answers on one page.**

Plus reference pages: glossary (300+ terms), 60 key papers, master timeline, conversation guide, fast path, and 200 flashcards.

---

## 4. Data: the single source of truth

Every number in a chart or table comes from a file in `data/`. Every row has `source_url`, `source_type`, `as_of`, `retrieved` and `evidence`.

| File | Minimum rows | Key fields |
|---|---|---|
| `companies.csv` | 140 | name, group, country, founded, product, techniques used, open-source link, business model, owns or rents compute, customers and evidence level, headcount, status |
| `funding.csv` | 200 | company, date, round, amount, valuation, pre or post, lead investors, closed or reported |
| `revenue.csv` | 40 | company, figure, **type** (recognized revenue, run rate, bookings, forecast), period, who said it |
| `deals.csv` | 50 | buyer, target, date, structure, price, status, reason |
| `techniques.csv` | 16 | bottleneck, gain range, quality cost, maturity, open-source availability date |
| `benchmarks.csv` | 200 | date, benchmark and version, model, hardware, engine, precision, input and output length, speed per user, throughput, cost, preview or official |
| `milestones.csv` | 120 | date, event, type (paper, product, chip, company, price), people, significance, what it built on |
| `frameworks.csv` | 40 | name, layer, first release, latest version and date, licence, governance, lead organization, contributors, chips supported, status (active, maintenance, archived) |
| `framework_features.csv` | 250 | framework, technique, supported or not, since version, maturity, documentation link |
| `hardware_generations.csv` | 20 | chip or system, date, memory size, bandwidth, number formats, links, power, status (shipping, announced, shelved) |
| `case_studies.csv` | 38 | organization, period, techniques, claimed result, conditions, evidence grade, primary source |
| `prices.csv` | 200 | provider, model, input price, cached input price, output price, date |

`docs/database.html` is a self-contained page that lets the reader search, filter and sort the company database. It must open directly from a downloaded copy, with no server.

---

## 5. Visuals

The earlier inference repos contain no diagrams or charts. This one should be understandable from its pictures alone.

- At least **480 visuals**: no fewer than 4 on every main page, 8 on every technique card and framework deep dive, 5 in every breakthrough story, case study and company deep dive, and 1 in every short profile.
- **History must be drawn, not only written:** a timeline or family tree in every technique card, framework deep dive and company deep dive.
- **On github.com:** Mermaid, SVG and charts that display without scripts. At least 24 short animations (SVG or GIF): one per technique card, plus eight for Part 3, such as a request moving through the vLLM scheduler.
- **Fourteen interactive HTML pages** that work offline from a downloaded copy: breakthrough timeline and family tree, framework comparison explorer, request-lifecycle explorer, KV cache calculator, roofline explorer, batching simulator, prefix-cache simulator, speculative-decoding simulator, prefill/decode split simulator, cost-per-token model, technique-stacking calculator, price-history explorer, company market map, and build-against-buy calculator.
- One visual language: the same color always means the same thing, such as compute, memory, network, waiting time and cost.
- Every visual has a takeaway caption, a source, a date, alt text and a script that regenerates it.
- **Look at every visual** after rendering, and fix overlap, clipping and wrong labels before committing.

**Labs:** the tiny inference engine from 3.17, plus eight small Python labs that run on a CPU in under two minutes and match the simulators above. Each states what it simplifies, and its results are checked against a formula or a published result.

---

## 6. Accuracy rules

1. **Search live for every current fact.** This market changes weekly, and important events happened in the last few days. Read official documentation before describing how an engine, kernel or chip works. Do not rely on memory.
2. **A performance claim is meaningless without its conditions.** Record model, hardware, chip count, software version, precision, input and output length, speed per user, baseline and date. Missing conditions lower the evidence grade.
3. **Evidence grades:**
   - **A:** independent benchmark or replicated result
   - **B:** paper with code or detailed method
   - **C:** detailed company engineering post
   - **D:** company claim without enough detail
   - **E:** press report or estimate
4. **Never multiply separate gains together** as though they were independent. Show measured combined results, or label the figure as a model.
5. **Revenue:** always state recognized, run rate, bookings or forecast; the date; and who said it.
6. **Deals:** reported is not closed. A license is not an acquisition.
7. **Show disagreements** instead of choosing the convenient number.
8. **Avoid ranking sites and generated "comparison" pages,** except to find names. Prefer filings, papers, documentation, repositories, engineering posts and top-tier press.
9. Paraphrase. Quotes stay under 15 words, with a link.
10. **History needs primary sources.** Check who published first, the paper date against the product date, and the original result. Popular accounts often credit the wrong team or repeat a number without its conditions.
11. **Case studies must reconcile.** Recalculate every result from its stated inputs. If the arithmetic does not work or inputs are missing, say so.
12. **Framework facts have a version.** Fix one commit or release per framework, record it in `data/frameworks.csv`, and link source files at that commit. Read the actual code and release notes before describing behavior. Never describe a feature from memory, because these projects change every few weeks.
13. **Code excerpts stay short,** under 25 lines, with a link, the licence and plain-English notes. Prefer simplified pseudocode.
14. If something cannot be verified, mark it `[VERIFY]` and log it. Never fill the gap.
15. **Conflict note in the README:** this repo was written by Claude, made by Anthropic, a large inference user that appears in it.

---

## 7. Leads to verify

Found in searches on 29 December 2026. **Verify all of them; several conflict.**

**Companies**
- Baseten: $3B Series G, December 2026, in two tranches at $26B and $30B; says run-rate revenue tripled since June.
- Fireworks AI: $1.5B at $17.5B (July 2026); above $1B annualized revenue and more than 40 trillion tokens a day (company-stated). A new round was reported in December.
- Modal: $750M at about $15.75B (October 2026). Together AI: $800M at about $8.3B (July 2026). fal: $1.3B round reported in November 2026.
- Inferact: $150M seed at $800M (January 2026). RadixArk: $100M seed at a reported $400M (May 2026), with NVIDIA and AMD among the backers.
- Gimlet Labs: $300M Series B (September 2026). Ollama: $65M (July 2026).
- Modular: press reported a purchase by Qualcomm for about $4B. Confirm terms and status from primary sources.
- Groq: NVIDIA deal of about $20B announced December 2025. Sources call it an acquisition, an asset purchase or a non-exclusive license. Establish the real structure and what remains of Groq.
- Cerebras: listed on Nasdaq in 2026. Etched: valued at $21B in a reported 2026 round. AMD: reported agreement to buy Taalas.
- Earlier NVIDIA purchases include Deci, OctoAI, Lepton and CentML.

**Technology**
- 21 December 2026: SemiAnalysis published preview results for inference code written by an OpenAI model called GPT-Ada. It reported up to 4.64 times the throughput per chip of the best public software on the same GB300 hardware at one speed level. Check the conditions, preview status, quality tests and later responses.
- InferenceX (formerly InferenceMAX) and its agent benchmark AgentX now include Google TPU and AWS Trainium. Results change sharply with speed per user, so never quote one point alone.
- Several companies now pair GPUs for prefill with separate chips for decode.
- *How disaggregation can fail:* the vLLM Semantic Router paper (arXiv 2603.21354) notes that splitting prefill and decode is not always beneficial.
- *Disaggregated Quantization* (arXiv 2609.26333): different number formats for prefill and decode.
- *Understanding Bottlenecks for Efficiently Serving LLM Inference With KV Offloading* (arXiv 2601.19910).

**Frameworks**
- NVIDIA Dynamo 1.6.0 was released on 22 October 2026 and bundled SGLang 0.5.21, TensorRT-LLM 1.3.0rc29 and vLLM 0.31.0. Press mentions a later 1.7. Find the newest version of each project.
- Hugging Face documentation says TGI is in maintenance mode. Secondary sources date this to December 2025 and say the repository was archived in March 2026. Confirm the dates and Hugging Face's stated reason.
- Tensormesh, founded by LMCache's creators: $4.5M seed (October 2025), a $20M extension (May 2026, with AMD, CoreWeave and NVIDIA's venture arm among investors), and later money from Samsung's investment arm.

**History and case-study sources**
- Useful overview: *From Inference Engine to Inference Control Plane* (arXiv 2609.23130). It cites Orca (2022) reporting 36.9 times the throughput of an earlier system on a GPT-3-sized model, and vLLM (2023) reporting 2 to 4 times over earlier serving systems. Read the original papers for conditions.
- Character.AI (June 2024 engineering post): over 20,000 queries a second, 95% cache rate, and serving cost down 33 times since late 2022. Company claim.
- DeepSeek (February 2025, `open-infra-index` on GitHub): 24-hour figures of 608 billion input tokens, 56.3% served from cache, and 168 billion output tokens. Cost about $87,072 at an assumed $2 per GPU-hour, against theoretical revenue of $562,027. The famous 545% is profit divided by cost, not a normal margin, and DeepSeek said real revenue was much lower.
- Cursor and Fireworks: about 1,000 tokens a second for the Fast Apply feature, a claimed 13-fold speedup. Find the original posts.
- *TraceLab* (arXiv 2606.30560): measured coding-agent traffic, with prefix-cache hit rates near 96%.
- Meta reportedly cut total cost by 15% to 25% by running prefill and decode on different accelerators. Find the primary source.
- vLLM and SGLang rack-scale posts report large gains that combine several changes. Separate each contribution.

**Split systems**
- Timeline to confirm: NVIDIA licensed Groq technology (December 2025); AWS and Cerebras partnership (March 2026); NVIDIA's Groq 3 LPX unveiled (March) and said to be in production (August); Cerebras with AMD GPUs in production (November); AWS Trainium3SR and an NVIDIA and Cerebras collaboration (both December 1).
- Rubin CPX, a prefill chip using GDDR7, was announced and later described as shelved. Confirm its status.

**Economics**
- Margin estimates conflict widely: some analysts put frontier-model inference above 60% gross margin, while open-model providers are often estimated far lower. Reconcile definitions before comparing.

---

## 8. Execution plan

Write in one consistent voice. Use subagents only for parallel fact-finding and independent review.

**Milestone 0: foundation.** Read the earlier repos. Create `CLAUDE.md` (under 150 lines), `PROGRESS.md`, the data schema, evidence rules, visual style, checks, and five skills: `write-technique-card`, `write-framework-deep-dive`, `write-breakthrough-story`, `write-case-study` and `write-company-profile`. Load at least 15 frameworks and 40 companies into the data files.

**Milestone 1: four sample pages, finished completely.**
- 2.7 Speculative decoding (tests the technique card, development history, animation and simulator)
- Case study: DeepSeek's inference system (tests primary sources and rebuilt arithmetic)
- 3.1 vLLM (tests architecture pictures, reading real code and version tracking)
- Baseten deep dive (tests company history, evidence levels and the advantage test)

Then **stop** and report: links to the four pages, what is strong and weak, sources that could not be opened, words and visuals against target, and up to five questions. Wait for the owner's reply. Later sessions also end with a report, but this is the only one that needs detailed feedback.

### Session table

Build in this order. **One session per row.** Each session does only its own row, then stops with a short report. Later rows depend on earlier ones, so do not run them in parallel.

| Session | Scope | Approximate words |
|---|---|---|
| **1** | Milestones 0 and 1: foundation and four sample pages. **Stop for review** | 10,000 |
| **2** | Apply feedback. Parts 0 and 1, the audit of the earlier repos, and 2.0 history | 18,000 |
| **3** | Technique cards 2.1 to 2.6, and 2.8 | 20,000 |
| **4** | Technique cards 2.9 to 2.16, and 2.17 | 25,000 |
| **5** | 2.18 breakthrough stories and the remaining 2.19 case studies. Review all of Part 2 | 28,000 |
| **6** | 3.0 history, framework deep dives 3.2 to 3.7, and 3.17 the tiny engine | 25,000 |
| **7** | 3.8 to 3.16, 3.18 and 3.19. Review all of Part 3 | 32,000 |
| **8** | Company database, 4.0, 4.1, and the first eight remaining deep dives | 23,000 |
| **9** | Remaining deep dives, 4.4 to 4.9. Review all of Part 4 | 35,000 |
| **10** | Parts 5 and 6, reference pages, fast path, fresh-reader test, refresh of facts older than 30 days, final QA and report | 15,000 |

**At the start of every session:** read `CLAUDE.md`, `PROGRESS.md`, sections 1 and 4 to 6 of this file, the part of section 3 you will build, and one finished page of the same type, so that quality and voice stay the same.

**At the end of every session:** run `make check`, update `PROGRESS.md`, push, and report what was finished, what is weak, what could not be verified, and whether anything must be merged. If the session runs short of room, finish the current page properly and record the next step. A half-finished row is fine; thin pages are not.

**After each page:** run its checks, view its visuals, update `PROGRESS.md` with the exact next step, commit and push. Keep finished work on `main`; if the session can push only to another branch, open one pull request per session and tell the owner to merge it before the next session.

**After each part:** a fresh reviewer who has not seen the drafting notes checks explanations, evidence grades, arithmetic, sources and visuals. Fix material findings before continuing.

**If capacity runs short,** cut in this order: flashcards, glossary size, number of short profiles, Part 6 length. Never cut the technique cards, breakthrough stories, case studies, framework deep dives, the tiny engine, company deep dives, data sources or reviews.

---

## 9. Definition of done

- [ ] All nine questions answered directly, with confidence levels
- [ ] Part 2: history, 16 technique cards, 12 breakthrough stories and 10 case studies complete
- [ ] Part 3: history, 7 framework deep dives, 7 software-layer chapters, comparison and benchmarking guides, the hardware chapter and 6 case studies complete
- [ ] The tiny inference engine runs on a laptop CPU, and its tests pass
- [ ] Every framework page names its version, and every source-code link opens at that version
- [ ] At least 90% of the words in Parts 2 to 4 are about software
- [ ] Part 4: history, 12 category briefs, 16 deep dives, 35 short profiles, 5 comparisons, 7 business case studies and at least 140 company records complete
- [ ] Every historical date and "first" claim traced to a primary source
- [ ] Every case study recalculated, with undisclosed facts listed
- [ ] Every performance claim has its conditions and an evidence grade
- [ ] Every revenue, funding and deal figure has a type, a date and a source
- [ ] At least 480 visuals, 24 animations, 14 interactive pages and 8 labs, all viewed or run
- [ ] `make check` passes: links, data schema, sources, templates, notebooks, diagrams, word counts and offline pages
- [ ] Errors found in the earlier repos are documented with sources
- [ ] No personal information about the reader and no non-public information about any company
- [ ] `PROGRESS.md` ends with an honest report of weak areas and unverified claims

---

## Appendix A. Prompts to paste

**Session 1**

```text
Read BUILD_SPEC_inference.md completely, then build Session 1 (Milestones 0 and 1). Start by cloning and reading the earlier repositories it lists, read-only. This repo is software and framework first. Search live for every current fact, use original papers for history, and read each framework's real source code and documentation before explaining it. Follow the evidence grades and visual rules strictly. Stop after the four sample pages and give me the report the spec asks for.
```

**Session 2** (after you review the samples)

```text
My feedback on the samples: <your comments>. Apply it to the four sample pages and record the lasting points in CLAUDE.md and the skills. Then build Session 2 from the session table in BUILD_SPEC_inference.md, and stop with the end-of-session report.
```

**Sessions 3 to 10** (start a new session each time and change the number)

```text
Build Session 3 from the session table in BUILD_SPEC_inference.md. Follow the start-of-session and end-of-session steps in section 8. Match the quality of the finished pages of the same type. Stop at the end of this session's scope and report.
```

**Resume, if a session ends early**

```text
Read CLAUDE.md and PROGRESS.md. Continue the unfinished session from the exact next step. Do not redo finished work.
```

**Monthly refresh**

```text
Update framework versions and features, funding, revenue, deals, prices and benchmarks since the last refresh date in PROGRESS.md. Recheck every page that depends on them, run make check, and summarize what changed and which conclusions moved.
```
