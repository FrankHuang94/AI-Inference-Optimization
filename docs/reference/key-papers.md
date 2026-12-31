# Sixty key papers

**Type:** reference · **Checked:** 2026-12-31 · **Question:** which papers made the field, what did each show, and which are worth your evening? · **Reading time:** 16 minutes

## The short version

- **Sixty papers in eleven groups.** For each: what it showed, why to read it, how hard it is, and the page here that uses it.
- **Short of time?** Start with the 15 marked "easy". They need no background in programming.
- **The choice is ours:** first of its kind, or in use today, or a needed doubt. It is no ranking. Titles, first authors and dates come from the publishers' own records.
- A paper's headline number holds for its own test. The pages here give the conditions.

(Conflict note: Anthropic made the author of this page. Its tool Claude Code is in papers 56 and 60, and one author of papers 27 and 31 is [on leave there](https://daslab.ista.ac.at/).)

## When they appeared

![Timeline of the sixty papers by year and group. 1 in 2008, 1 in 2015, 6 from 2017 to 2019, and 37 from 2022 to 2024, when batching, paging, guessing ahead and the split of reading and writing were all published.](../assets/charts/key-papers-timeline.svg)

**Figure 1. Most of today's engine was published within three years.** Source: arXiv, USENIX and ACM records, `data/key_papers.csv`, December 2026.

## Foundations and attention

| | Paper | What it showed | Why read it | Level | Here |
|---|---|---|---|---|---|
| 1 | [Attention Is All You Need](https://arxiv.org/abs/1706.03762)<br>Ashish Vaswani and others, Google, June 2017 | The Transformer: a model built only from attention. Trained in 3.5 days on eight chips, it beat the best translation models of its day. | Sections 3.1 and 3.2. Everything after it changes a part of this machine. | medium | [1.1](../part-1-foundations/1.1-prefill-and-decode.md) |
| 2 | [Roofline: An Insightful Visual Performance Model for Floating-Point Programs and Multicore Architectures](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-134.pdf)<br>Samuel Williams and others, UC Berkeley, October 2008 | A chip is limited by arithmetic or by its road to memory. One chart shows which, for any job. | The chart. Writing text sits on the slope. | easy | [1.2](../part-1-foundations/1.2-memory-bandwidth-roofline.md) |
| 3 | [Efficiently Scaling Transformer Inference](https://arxiv.org/abs/2211.05102)<br>Reiner Pope and others, Google, November 2022 | How to split a model with 540 billion weights over 64 TPU chips and write a word every 29 milliseconds. | The clearest cost model for serving by a large lab. | hard | [2.10](../part-2-techniques/cards/2.10-parallelism-rack-scale.md) |
| 4 | [Fast Transformer Decoding: One Write-Head is All You Need](https://arxiv.org/abs/1911.02150)<br>Noam Shazeer, Google, November 2019 | Many readers of the text can share one set of notes. That cuts the notes that a server must keep. | Two pages of code by one author. Little used for two years. | medium | [2.2](../part-2-techniques/cards/2.02-efficient-attention.md) |
| 5 | [GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](https://arxiv.org/abs/2305.13245)<br>Joshua Ainslie and others, Google, May 2023 | A middle way: small groups of readers share notes. Nearly the quality of the full form at nearly the speed of one set. | The usual form in open models of 2023 and 2024. | medium | [2.2](../part-2-techniques/cards/2.02-efficient-attention.md) |
| 6 | [DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model](https://arxiv.org/abs/2405.04434)<br>DeepSeek-AI, DeepSeek, May 2024 | DeepSeek-V2 stores the notes in a compressed form that is part of the model. | Section 2.1. It made storing prompts on disk cheap. | hard | [2.18.1](../part-2-techniques/breakthroughs/01-attention-memory.md) |
| 7 | [Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/abs/2312.00752)<br>Albert Gu and others, Carnegie Mellon University; Princeton University, December 2023 | A model that carries a fixed state and does not look back over the whole text. Its time grows only with length. | The return of an old idea. Parts of it sit in today's mixed models. | hard | [2.2](../part-2-techniques/cards/2.02-efficient-attention.md) |
| 8 | [Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention](https://arxiv.org/abs/2502.11089)<br>Jingyang Yuan and others, DeepSeek; Peking University; University of Washington, February 2025 | A model can learn during training which parts of a long text to look at, in blocks that suit a chip. | Never shipped in this form, but the way there. | hard | [2.2](../part-2-techniques/cards/2.02-efficient-attention.md) |
| 9 | [Kimi Linear: An Expressive, Efficient Attention Architecture](https://arxiv.org/abs/2510.26692)<br>Kimi Team, Moonshot AI, October 2025 | Three of four layers without growing notes, and still better than full attention in a matched test at 48 billion weights. | The strongest case for mixed attention, by its maker. | hard | [2.2](../part-2-techniques/cards/2.02-efficient-attention.md) |

## Kernels and compilers

| | Paper | What it showed | Why read it | Level | Here |
|---|---|---|---|---|---|
| 10 | [FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](https://arxiv.org/abs/2205.14135)<br>Tri Dao and others, Stanford University, May 2022 | The same result with far fewer trips to slow memory. Its famous gains (15% to 3 times) are for training. | Why moving data, not arithmetic, is the limit. | medium | [2.18.3](../part-2-techniques/breakthroughs/03-flashattention.md) |
| 11 | [TVM: An Automated End-to-End Optimizing Compiler for Deep Learning](https://arxiv.org/abs/1802.04799)<br>Tianqi Chen and others, University of Washington and others, February 2018 | A compiler that takes a model from any tool and searches for fast code for many chips. | The start of the compiler wave, and of OctoML. | medium | [3.8](../part-3-frameworks/layers/3.08-compilers.md) |

## Batching and engines

| | Paper | What it showed | Why read it | Level | Here |
|---|---|---|---|---|---|
| 12 | [Low Latency RNN Inference with Cellular Batching](https://par.nsf.gov/servlets/purl/10311675)<br>Pin Gao and others, Tsinghua University; New York University, April 2018 | Requests may join and leave a running batch at every step. Shown for older networks, four years before Orca. | The forgotten first. | medium | [2.18.2](../part-2-techniques/breakthroughs/02-continuous-batching.md) |
| 13 | [Orca: A Distributed Serving System for Transformer-Based Generative Models](https://www.usenix.org/conference/osdi22/presentation/yu)<br>Gyeong-In Yu and others, Seoul National University; FriendliAI, July 2022 | The same idea for Transformers: 36.9 times the throughput of an older system at equal delay, with a GPT-3-size model. | Section 3. The turning point of serving. | medium | [2.18.2](../part-2-techniques/breakthroughs/02-continuous-batching.md) |
| 14 | [Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180)<br>Woosuk Kwon and others, UC Berkeley; Stanford; UC San Diego, September 2023 | Notes in small pages, as in an operating system. 2 to 4 times the throughput of the systems of 2022. | The paper behind vLLM. Reads well without a background in code. | easy | [2.18.4](../part-2-techniques/breakthroughs/04-pagedattention.md) |
| 15 | [SARATHI: Efficient LLM Inference by Piggybacking Decodes with Chunked Prefills](https://arxiv.org/abs/2308.16369)<br>Amey Agrawal and others, Microsoft Research India; Georgia Tech, August 2023 | Cut a long prompt into pieces and slip them between the words that others are waiting for. | On by default in vLLM and llama.cpp, a switch in SGLang and TensorRT-LLM. | medium | [2.11](../part-2-techniques/cards/2.11-scheduling-routing.md) |
| 16 | [SGLang: Efficient Execution of Structured Language Model Programs](https://arxiv.org/abs/2312.07104)<br>Lianmin Zheng and others, UC Berkeley; Stanford University (LMSYS), December 2023 | SGLang: the engine finds shared beginnings of prompts by itself and reads them once. | Section 3. Why agents became affordable. | medium | [2.18.7](../part-2-techniques/breakthroughs/07-radixattention.md) |
| 17 | [On Evaluating Performance of LLM Inference Serving Systems](https://arxiv.org/abs/2507.09019)<br>Amey Agrawal and others, Georgia Institute of Technology; Microsoft Research; Intel Labs, July 2025 | Twelve well-known papers, eight recurring mistakes in how they measured speed, and a checklist. | Read it before you believe any other paper here. | easy | [3.16](../part-3-frameworks/3.16-measuring-performance.md) |
| 18 | [FlexGen: High-Throughput Generative Inference of Large Language Models with a Single GPU](https://arxiv.org/abs/2303.06865)<br>Ying Sheng and others, Stanford University; UC Berkeley; ETH Zurich and others, March 2023 | A model of 175 billion weights on one 16 GB server chip, with memory and disk as overflow: about one token a second for 144 texts together. | Speed and cost pull apart when nobody waits. | medium | [2.5](../part-2-techniques/cards/2.05-kv-cache-offloading.md) |

## The cache

| | Paper | What it showed | Why read it | Level | Here |
|---|---|---|---|---|---|
| 19 | [CacheGen: KV Cache Compression and Streaming for Fast Large Language Model Serving](https://arxiv.org/abs/2310.07240)<br>Yuhan Liu and others, University of Chicago; Microsoft and others, October 2023 | Treat a model's notes as a file: shrink them, store them, send them over the network. | The root of LMCache and Tensormesh. | medium | [2.5](../part-2-techniques/cards/2.05-kv-cache-offloading.md) |
| 20 | [CacheBlend: Fast Large Language Model Serving for RAG with Cached Knowledge Fusion](https://arxiv.org/abs/2405.16444)<br>Jiayi Yao and others, University of Chicago; Stanford University; Microsoft, May 2024 | Reuse notes from the middle of a prompt as well, and repair the few words where that hurts. | Still the best-known attempt. | medium | [2.3](../part-2-techniques/cards/2.03-prefix-caching.md) |
| 21 | [Mooncake: A KVCache-centric Disaggregated Architecture for LLM Serving](https://arxiv.org/abs/2407.00079)<br>Ruoyu Qin and others, Moonshot AI; Tsinghua University, June 2024 | Kimi's service: reading and writing on separate machines around one shared store of notes. | The first paper that we found on a large live service with the two jobs split. | medium | [2.19.3](../part-2-techniques/case-studies/03-moonshot-mooncake.md) |
| 22 | [Auditing Prompt Caching in Language Model APIs](https://arxiv.org/abs/2502.07776)<br>Chenchen Gu and others, Stanford University, February 2025 | Seven of 17 sellers shared stored text between customers. The time to the first word gave it away. | Why a cache is a security question. | easy | [2.3](../part-2-techniques/cards/2.03-prefix-caching.md) |
| 23 | [KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache](https://arxiv.org/abs/2402.02750)<br>Zirui Liu and others, Rice University and others, February 2024 | Notes in 2 bits without training. Most services stopped at 8. | What works in a paper and stays there. | medium | [2.4](../part-2-techniques/cards/2.04-kv-cache-compression.md) |
| 24 | [H2O: Heavy-Hitter Oracle for Efficient Generative Inference of Large Language Models](https://arxiv.org/abs/2306.14048)<br>Zhenyu Zhang and others, UT Austin; Stanford; Meta AI and others, June 2023 | Keep the recent words and the few that matter most, drop the rest. | Read the baseline: 29 times against a slow system, 3 against a good one. | medium | [2.4](../part-2-techniques/cards/2.04-kv-cache-compression.md) |
| 25 | [Efficient Streaming Language Models with Attention Sinks](https://arxiv.org/abs/2309.17453)<br>Guangxuan Xiao and others, MIT; Meta AI; CMU; NVIDIA, September 2023 | A model needs its first few words as an anchor. With them it can run on without end. | A small finding that changed model design. | medium | [2.4](../part-2-techniques/cards/2.04-kv-cache-compression.md) |

## Number formats

| | Paper | What it showed | Why read it | Level | Here |
|---|---|---|---|---|---|
| 26 | [LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale](https://arxiv.org/abs/2208.07339)<br>Tim Dettmers and others, University of Washington; Meta, August 2022 | Large models in 8 bits without losing accuracy, if a few extreme values are kept apart. It saved memory, not time. | It made 8 bits safe for the largest models. ZeroQuant had tried ten weeks earlier. | medium | [2.18.6](../part-2-techniques/breakthroughs/06-low-precision.md) |
| 27 | [GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers](https://arxiv.org/abs/2210.17323)<br>Elias Frantar and others, IST Austria; ETH Zurich, October 2022 | Weights in 4 bits, in one pass, with a few hours of computing. | It put large models on private machines. | hard | [2.18.6](../part-2-techniques/breakthroughs/06-low-precision.md) |
| 28 | [SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models](https://arxiv.org/abs/2211.10438)<br>Guangxuan Xiao and others, MIT; NVIDIA, November 2022 | Move the extreme values from the activations into the weights. Then 8 bits are fast as well as small. | The step from smaller to faster. | medium | [2.6](../part-2-techniques/cards/2.06-quantization.md) |
| 29 | [AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration](https://arxiv.org/abs/2306.00978)<br>Ji Lin and others, MIT, June 2023 | Protect the 1% of weights that matter most, round the rest to 4 bits. | Simple, and in most engines. | medium | [2.6](../part-2-techniques/cards/2.06-quantization.md) |
| 30 | [With Shared Microexponents, A Little Shifting Goes a Long Way](https://arxiv.org/abs/2302.08007)<br>Bita Rouhani and others, Microsoft; Meta, February 2023 | One shared scale for each small block of numbers, in the chip itself. | The idea behind today's 4-bit chip formats. | hard | [2.18.6](../part-2-techniques/breakthroughs/06-low-precision.md) |
| 31 | [Disaggregated Quantization: Specializing LLM Prefill and Decode](https://arxiv.org/abs/2609.26333)<br>Andrei Panferov and others, NVIDIA; ISTA, September 2026 | One number format for reading, another for writing. On tasks with much writing that wins back 1.9 points of accuracy with Qwen 3 and 3.1 with Gemma 3. | Why the split of the two jobs reaches into the formats. | medium | [2.6](../part-2-techniques/cards/2.06-quantization.md) |
| 32 | [Model Equality Testing: Which Model Is This API Serving?](https://arxiv.org/abs/2410.20247)<br>Irena Gao and others, Stanford University, October 2024 | A test for less than a dollar that shows whether a seller serves the model it names. 11 of 31 differed. | A tool for buyers. | medium | [2.19.10](../part-2-techniques/case-studies/10-same-model-different-answers.md) |

## Guessing ahead

| | Paper | What it showed | Why read it | Level | Here |
|---|---|---|---|---|---|
| 33 | [Blockwise Parallel Decoding for Deep Autoregressive Models](https://arxiv.org/abs/1811.03115)<br>Mitchell Stern and others, UC Berkeley (intern at Google Brain); Google Brain, November 2018 | Guess several words at once, check them in one pass, keep the right ones. Up to 3.3 times as fast in translation, with slightly worse text. | The first full form, four years before the famous papers. | medium | [2.18.5](../part-2-techniques/breakthroughs/05-speculative-decoding.md) |
| 34 | [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192)<br>Yaniv Leviathan and others, Google Research, November 2022 | A small model guesses, the large one checks, and the result is exactly that of the large one. 1.4 to 3.4 times. | The formula for the gain is worth learning. | medium | [2.7](../part-2-techniques/cards/2.07-speculative-decoding.md) |
| 35 | [Accelerating Large Language Model Decoding with Speculative Sampling](https://arxiv.org/abs/2302.01318)<br>Charlie Chen and others, DeepMind, February 2023 | The same rule, found independently at DeepMind, on a model of 70 billion weights. | Two teams, nine weeks apart. | medium | [2.18.5](../part-2-techniques/breakthroughs/05-speculative-decoding.md) |
| 36 | [EAGLE: Speculative Sampling Requires Rethinking Feature Uncertainty](https://arxiv.org/abs/2401.15077)<br>Yuhui Li and others, Peking University; Microsoft Research; University of Waterloo; Vector Institute, January 2024 | Guess from the large model's inner state and not from the words. | The usual baseline since then. | hard | [2.7](../part-2-techniques/cards/2.07-speculative-decoding.md) |
| 37 | [Speculative Decoding: Performance or Illusion?](https://arxiv.org/abs/2601.11580)<br>Xiaoxuan Liu and others, UC Berkeley, December 2025 | The methods inside real engines: 1.2 to 2 times, and less with every added user. | The sober view after the headlines. | easy | [2.7](../part-2-techniques/cards/2.07-speculative-decoding.md) |
| 38 | [Better & Faster Large Language Models via Multi-token Prediction](https://arxiv.org/abs/2404.19737)<br>Fabian Gloeckle and others, Meta, April 2024 | A model trained to predict several words at once writes better code, and it can guess ahead without a second model. | The root of the guesser that many new open models bring along. | hard | [2.18.5](../part-2-techniques/breakthroughs/05-speculative-decoding.md) |

## Splitting reading from writing

| | Paper | What it showed | Why read it | Level | Here |
|---|---|---|---|---|---|
| 39 | [Splitwise: Efficient generative LLM inference using phase splitting](https://arxiv.org/abs/2311.18677)<br>Pratyush Patel and others, University of Washington; Microsoft, November 2023 | Read prompts on one kind of machine, write answers on another. 1.4 times the work at 20% lower cost, in a simulation. | The first full paper on the split. | easy | [2.18.8](../part-2-techniques/breakthroughs/08-prefill-decode-split.md) |
| 40 | [DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving](https://arxiv.org/abs/2401.09670)<br>Yinmin Zhong and others, Peking University; StepFun; UC San Diego, January 2024 | The split judged by requests that meet their deadline, not by raw work. | The first use of the word goodput here that we found. | medium | [2.8](../part-2-techniques/cards/2.08-prefill-decode-split.md) |
| 41 | [Beyond the Buzz: A Pragmatic Take on Inference Disaggregation](https://arxiv.org/abs/2506.05508)<br>Tiyasa Mitra and others, NVIDIA, June 2025 | NVIDIA's own warning: the split "is not a universal solution". It needs long prompts, large models and middle speeds. | A seller names the limits. | easy | [2.8](../part-2-techniques/cards/2.08-prefill-decode-split.md) |
| 42 | [Prefill-as-a-Service: KVCache of Next-Generation Models Could Go Cross-Datacenter](https://arxiv.org/abs/2604.15039)<br>Ruoyu Qin and others, Moonshot AI; Tsinghua University, April 2026 | With small notes the reading can even happen in another data center. 1.15 times the work at equal cost. | Where the split may go next. | medium | [2.8](../part-2-techniques/cards/2.08-prefill-decode-split.md) |

## Expert models and racks

| | Paper | What it showed | Why read it | Level | Here |
|---|---|---|---|---|---|
| 43 | [Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer](https://arxiv.org/abs/1701.06538)<br>Noam Shazeer and others, Google, January 2017 | A model with thousands of small experts, of which each word uses a few. It also names the trouble: each gets too little work. | Section 3.1, the shrinking batch problem. | medium | [2.18.10](../part-2-techniques/breakthroughs/10-giant-moe.md) |
| 44 | [DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](https://arxiv.org/abs/2401.06066)<br>Damai Dai and others, DeepSeek, January 2024 | Many small experts and some shared ones give better quality for each active weight. | Why most large open models look like this today. | medium | [2.9](../part-2-techniques/cards/2.09-moe-serving.md) |
| 45 | [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437)<br>DeepSeek-AI, DeepSeek, December 2024 | A large open model and the machine under it, told together: experts, small notes, 8 bits, a built-in guesser. | The best example of design across layers. | medium | [2.19.2](../part-2-techniques/case-studies/02-deepseek-inference-system.md) |
| 46 | [Serving Large Language Models on Huawei CloudMatrix384](https://arxiv.org/abs/2506.12708)<br>Pengfei Zuo and others, Huawei; SiliconFlow, June 2025 | DeepSeek-R1 on 384 linked Huawei chips, one expert on each of 320 dies. | A rack as one computer, without NVIDIA. | hard | [2.10](../part-2-techniques/cards/2.10-parallelism-rack-scale.md) |

## Choosing and shrinking models

| | Paper | What it showed | Why read it | Level | Here |
|---|---|---|---|---|---|
| 47 | [FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance](https://arxiv.org/abs/2305.05176)<br>Lingjiao Chen and others, Stanford University, May 2023 | Ask the cheap model first and pay for the dear one only if needed. Up to 98% lower cost on one data set. | Read which data set. The others saved less. | easy | [2.12](../part-2-techniques/cards/2.12-model-routing-cascades.md) |
| 48 | [RouteLLM: Learning to Route LLMs with Preference Data](https://arxiv.org/abs/2406.18665)<br>Isaac Ong and others, UC Berkeley; Anyscale; Canva, June 2024 | Routers trained on 65,000 human votes, with open code. | What made model routing popular. | easy | [2.12](../part-2-techniques/cards/2.12-model-routing-cascades.md) |
| 49 | [Distilling the Knowledge in a Neural Network](https://arxiv.org/abs/1503.02531)<br>Geoffrey Hinton and others, Google, March 2015 | A small model learns more from a large one's doubts than from right answers alone. | Nine easy pages that the whole field of small models stands on. | easy | [2.13](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) |
| 50 | [Compact Language Models via Pruning and Knowledge Distillation](https://arxiv.org/abs/2407.14679)<br>Saurav Muralidharan and others, NVIDIA, July 2024 | Cut a model, then let the original teach what is left, with under 3% of the training text. | The recipe that lasted. | medium | [2.13](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) |
| 51 | [REAP the Experts: Why Pruning Prevails for One-Shot MoE compression](https://arxiv.org/abs/2510.13999)<br>Mike Lasby and others, Cerebras; University of Calgary, October 2025 | Remove half of the experts of very large models with little loss on code. | Check the tests that are not code. | medium | [2.13](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) |

## Pictures, formats and agents

| | Paper | What it showed | Why read it | Level | Here |
|---|---|---|---|---|---|
| 52 | [One-step Diffusion with Distribution Matching Distillation](https://arxiv.org/abs/2311.18828)<br>Tianwei Yin and others, MIT; Adobe Research, November 2023 | A picture model that needed many steps learns to do it in one. | Why fast pictures come from training, not from engines. | hard | [2.14](../part-2-techniques/cards/2.14-multimodal-media.md) |
| 53 | [Efficient Guided Generation for Large Language Models](https://arxiv.org/abs/2307.09702)<br>Brandon T. Willard and others, Normal Computing, July 2023 | Answers in a fixed form: look up the allowed words instead of testing each one. | The trick that made a forced form cheap. The idea is from 2016. | medium | [2.15](../part-2-techniques/cards/2.15-structured-output-agents.md) |
| 54 | [XGrammar: Flexible and Efficient Structured Generation Engine for Large Language Models](https://arxiv.org/abs/2411.15100)<br>Yixin Dong and others, MLC community; Carnegie Mellon and others, November 2024 | Prepare the answer to "which words are allowed?" in advance. The cost of the check nearly vanishes. | The library inside the large engines. | hard | [3.12](../part-3-frameworks/layers/3.12-structured-output-runtimes.md) |
| 55 | [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903)<br>Jason Wei and others, Google Research, Brain Team, January 2022 | Show a model a few worked examples and it writes its steps first. Answers get longer and better. | The change that made writing the main cost. | easy | [2.18.11](../part-2-techniques/breakthroughs/11-reasoning-agents.md) |
| 56 | [TraceLab: Characterizing Coding Agent Workloads for LLM Serving](https://arxiv.org/abs/2606.30560)<br>Kan Zhu and others, University of Washington, June 2026 | A public record of daily work with Claude Code and Codex. Nearly all text that they send has been sent before. | The best data on agents that anybody can recount. | easy | [2.19.6](../part-2-techniques/case-studies/06-coding-agent-traffic.md) |
| 57 | [State of AI: An Empirical 100 Trillion Token Study with OpenRouter](https://arxiv.org/abs/2601.10088)<br>Malika Aubakirova and others, a16z; OpenRouter, December 2025 | What 100 trillion tokens on one marketplace were used for. Not neutral: an investor of the marketplace is co-author. | Real demand, seen through one door. | easy | [1.5](../part-1-foundations/1.5-workloads.md) |
| 58 | [Measuring the environmental impact of delivering AI at Google Scale](https://arxiv.org/abs/2508.15734)<br>Cooper Elsworth and others, Google, August 2025 | What a question to Gemini costs in electricity, and the list of tricks behind it. 33 times less in a year, by Google's count. | The rare look into a closed service. | easy | [4.7](../part-4-companies/4.07-in-house-teams.md) |

## Code written by machines

| | Paper | What it showed | Why read it | Level | Here |
|---|---|---|---|---|---|
| 59 | [KernelBench: Can LLMs Write Efficient GPU Kernels?](https://arxiv.org/abs/2502.10517)<br>Anne Ouyang and others, Stanford University, February 2025 | 250 tasks of writing fast chip code, with an automatic judge. In one try models beat the standard on under a fifth. | The starting line of early 2025. | easy | [2.16](../part-2-techniques/cards/2.16-ai-written-inference.md) |
| 60 | [µSmith: An Agentic Factory for the Fastest Specialized LLM Serving Engines](https://arxiv.org/abs/2612.02898)<br>Yaoyao Ding and others, NVIDIA; University of Toronto, December 2026 | Agents write a whole engine for one model and one chip, and beat the public ones of that day. No code is public. (The agents were Claude.) | Where the line stood at the end of 2026. | medium | [2.18.12](../part-2-techniques/breakthroughs/12-ai-written-code.md) |

## Related pages

- [How inference got fast: a history](../part-2-techniques/2.00-history.md) · [How inference software developed](../part-3-frameworks/3.00-history.md) · [Master timeline](master-timeline.md) · [Fast path](fast-path.md)
