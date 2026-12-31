# Master timeline

**Type:** reference · **Checked:** 2026-12-31 · **Question:** what happened when, across techniques, engines, models, prices, companies and chips? · **Reading time:** 11 minutes

## The short version

- **94 events** from 1987 to December 2026, chosen from the 1,478 in `data/milestones.csv`.
- **★ marks 18 turning points.** The choice is ours.
- Each date is that of the first public source that we found, and each row links to it. A date with only a year or month means that the source gives no day.
- To search and filter 1,310 of them, open the offline [breakthrough timeline](../interactive/breakthrough-timeline.html). Events of one company without a technique are on the company pages.

(Conflict note: Anthropic made the author of this page. It or its tool Claude Code is in five rows: cached text of August 2024, Claude Code of February 2025, the prices of Claude Fable 5.1, its listing in November 2026, and µSmith.)

## The shape of it

![Timeline of six lanes, techniques, engines, models, prices, companies and chips, from 2015 to 2026. The turning points are named. Before 2022 the lanes are thin; from 2023 on most are crowded.](../assets/charts/master-timeline.svg)

**Figure 1. Ideas first, engines next, then prices and purchases.** Source: `data/master_timeline.csv`, December 2026.

## Before 2016

| Date | What happened | Kind | Why it counts | Here |
|---|---|---|---|---|
| October 1987 | [A machine searches for the shortest program that does a job](https://bibtex.github.io/ASPLOS-1987-Massalin.html) | Technique | The idea behind today's AI-written kernels is almost forty years old | [2.16](../part-2-techniques/cards/2.16-ai-written-inference.md) |
| December 1997 | [ATLAS tunes matrix code by timing it on the machine](https://www.netlib.org/lapack/lawnspdf/lawn131.pdf) | Technique | Tuning by trial instead of by hand | [2.16](../part-2-techniques/cards/2.16-ai-written-inference.md) |
| 9 March 2015 | [Distillation gets its name](https://arxiv.org/abs/1503.02531) | Technique | A small model learns from a large one | [2.13](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) |
| 9 April 2015 | [Amazon sells predictions at $0.10 per 1,000](https://aws.amazon.com/blogs/aws/amazon-machine-learning-make-data-driven-decisions-at-scale/) | Price | The first simple price for inference that we found | [4.1](../part-4-companies/4.01-market-map.md) |

## 2016

| Date | What happened | Kind | Why it counts | Here |
|---|---|---|---|---|
| 16 February | [Google opens TensorFlow Serving](https://research.google/blog/running-your-models-in-production-with-tensorflow-serving/) | Engine | The first widely used server for finished models | [3.0](../part-3-frameworks/3.00-history.md) |
| 19 June | [NVIDIA announces its GPU Inference Engine, later TensorRT](https://developer.nvidia.com/blog/production-deep-learning-nvidia-gpu-inference-engine/) | Engine | The chip maker enters inference software | [3.0](../part-3-frameworks/3.00-history.md) |

## 2017

| Date | What happened | Kind | Why it counts | Here |
|---|---|---|---|---|
| 23 January | [Google builds a layer of many small experts](https://arxiv.org/abs/1701.06538) | Technique | The root of today's large open models | [2.9](../part-2-techniques/cards/2.09-moe-serving.md) |
| 29 November | [Amazon opens SageMaker](https://aws.amazon.com/blogs/aws/sagemaker/) | Company | Train a model, then rent an address for it | [4.0](../part-4-companies/4.00-history.md) |

## 2018

| Date | What happened | Kind | Why it counts | Here |
|---|---|---|---|---|
| 12 February | [TVM: a compiler searches for fast code for many chips](https://arxiv.org/abs/1802.04799) | Technique | Started the compiler wave | [3.8](../part-3-frameworks/layers/3.08-compilers.md) |
| 23 April | [BatchMaker lets requests join and leave a running batch](https://par.nsf.gov/servlets/purl/10311675) | Technique | Continuous batching, four years early and for other networks | [2.18.2](../part-2-techniques/breakthroughs/02-continuous-batching.md) |
| 7 November | [Google researchers guess several words and check them at once](https://arxiv.org/abs/1811.03115) | Technique | The first full form of guessing ahead | [2.18.5](../part-2-techniques/breakthroughs/05-speculative-decoding.md) |

## 2019

| Date | What happened | Kind | Why it counts | Here |
|---|---|---|---|---|
| 23 October | [OctoML raises its first $3.9 million](https://siliconangle.com/2019/10/23/octoml-bags-3-9m-optimize-ai-models-multi-platform-world/) | Company | A firm built on the free compiler TVM | [4.6.3](../part-4-companies/case-studies/03-compiler-startups.md) |
| 6 November | [One set of notes for all readers in a layer](https://arxiv.org/abs/1911.02150) | Technique | Smaller notes, little used for two years | [2.18.1](../part-2-techniques/breakthroughs/01-attention-memory.md) |
| 6 November | [MLPerf Inference, the shared test of the industry](https://arxiv.org/abs/1911.02549) | Technique | Claims can be compared | [2.0](../part-2-techniques/2.00-history.md) |

## 2020

| Date | What happened | Kind | Why it counts | Here |
|---|---|---|---|---|
| 11 June | ★ [OpenAI opens an API to GPT-3 in a closed test](https://openai.com/index/openai-api/) | Model | From October it is sold by the token | [2.0](../part-2-techniques/2.00-history.md) |

## 2021

| Date | What happened | Kind | Why it counts | Here |
|---|---|---|---|---|
| 28 July | [OpenAI releases Triton 1.0](https://openai.com/index/triton/) | Engine | Kernels in a language close to Python | [3.9](../part-3-frameworks/layers/3.09-kernels.md) |

## 2022

| Date | What happened | Kind | Why it counts | Here |
|---|---|---|---|---|
| 22 March | [NVIDIA announces the H100](https://nvidianews.nvidia.com/news/nvidia-announces-hopper-architecture-the-next-generation-of-accelerated-computing) | Chip | The first NVIDIA chip with 8-bit floating point | [2.18.6](../part-2-techniques/breakthroughs/06-low-precision.md) |
| 27 May | ★ [FlashAttention avoids trips to slow memory](https://arxiv.org/abs/2205.14135) | Technique | Showed that moving data is the limit | [2.18.3](../part-2-techniques/breakthroughs/03-flashattention.md) |
| 11 July | ★ [Orca plans one word at a time](https://www.usenix.org/conference/osdi22/presentation/yu) | Technique | Continuous batching for Transformers | [2.18.2](../part-2-techniques/breakthroughs/02-continuous-batching.md) |
| 15 August | [Large models in 8 bits](https://arxiv.org/abs/2208.07339) | Technique | Half the memory, not yet faster | [2.18.6](../part-2-techniques/breakthroughs/06-low-precision.md) |
| 22 August | [Stable Diffusion opens its weights](https://stability.ai/news-updates/stable-diffusion-public-release) | Model | Starts the market for picture serving | [4.0](../part-4-companies/4.00-history.md) |
| 31 October | [GPTQ rounds weights to 4 bits in one pass](https://arxiv.org/abs/2210.17323) | Technique | Large models on private machines | [2.18.6](../part-2-techniques/breakthroughs/06-low-precision.md) |
| 30 November | ★ [Google's rule for guessing ahead without changing the answer](https://arxiv.org/abs/2211.17192) | Technique | The form that engines use | [2.18.5](../part-2-techniques/breakthroughs/05-speculative-decoding.md) |
| 30 November | ★ [OpenAI opens ChatGPT](https://openai.com/index/chatgpt/) | Model | The great demand starts here | [2.0](../part-2-techniques/2.00-history.md) |

## 2023

| Date | What happened | Kind | Why it counts | Here |
|---|---|---|---|---|
| 3 February | [Hugging Face tags its engine, Text Generation Inference](https://github.com/huggingface/text-generation-inference/tree/v0.2.0) | Engine | The first popular open engine | [3.19.3](../part-3-frameworks/case-studies/03-tgi-maintenance.md) |
| 1 March | [GPT-3.5 Turbo costs a tenth of the model before](https://openai.com/index/introducing-chatgpt-and-whisper-apis/) | Price | Three months after ChatGPT | [2.0](../part-2-techniques/2.00-history.md) |
| 10 March | [llama.cpp runs Llama on a laptop](https://github.com/ggml-org/llama.cpp) | Engine | Starts local use as a mass hobby | [3.7](../part-3-frameworks/deep-dives/3.07-llama-cpp-local.md) |
| 14 March | [OpenAI releases GPT-4](https://openai.com/index/gpt-4-research/) | Model | The yardstick for later and cheaper models | [5.2](../part-5-economics/5.2-prices.md) |
| 22 May | [Groups of readers share notes](https://arxiv.org/abs/2305.13245) | Technique | The usual form in open models of 2023 and 2024 | [2.2](../part-2-techniques/cards/2.02-efficient-attention.md) |
| 20 June | ★ [vLLM comes out](https://vllm.ai/blog/2023-06-20-vllm) | Engine | Notes in small pages, open to all | [3.1](../part-3-frameworks/deep-dives/3.01-vllm.md) |
| 14 July | [Together opens its API](https://www.together.ai/blog/api-announcement) | Company | Tokens of open models become a product | [4.3.3](../part-4-companies/deep-dives/together-ai.md) |
| 18 July | [Llama 2 comes with open weights](https://arxiv.org/abs/2307.09288) | Model | Gives hosts something to sell | [4.0](../part-4-companies/4.00-history.md) |
| 11 August | [First simple token prices for open models: $3.00 per million](https://www.together.ai/blog/august-2023-pricing-update) | Price | The start of the price curve | [4.0](../part-4-companies/4.00-history.md) |
| 31 August | [Long prompts are read in pieces](https://arxiv.org/abs/2308.16369) | Technique | No more waiting behind a long text | [2.11](../part-2-techniques/cards/2.11-scheduling-routing.md) |
| 9 September | [NVIDIA announces TensorRT-LLM](https://developer.nvidia.com/blog/nvidia-tensorrt-llm-supercharges-large-language-model-inference-on-nvidia-h100-gpus/) | Engine | Its own answer to the open engines | [3.3](../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md) |
| 12 September | ★ [The PagedAttention paper](https://arxiv.org/abs/2309.06180) | Technique | 2 to 4 times the throughput of the systems of 2022 | [2.18.4](../part-2-techniques/breakthroughs/04-pagedattention.md) |
| 30 November | ★ [Reading and writing on separate machines](https://arxiv.org/abs/2311.18677) | Technique | The first full paper on the split | [2.18.8](../part-2-techniques/breakthroughs/08-prefill-decode-split.md) |
| 11 December | [Mixtral 8x7B, the first popular open expert model](https://mistral.ai/news/mixtral-of-experts/) | Model | Sets off the first price war over one model | [2.18.10](../part-2-techniques/breakthroughs/10-giant-moe.md) |
| 12 December | ★ [SGLang finds shared beginnings by itself](https://arxiv.org/abs/2312.07104) | Technique | Made long, repeated prompts cheap | [2.18.7](../part-2-techniques/breakthroughs/07-radixattention.md) |

## 2024

| Date | What happened | Kind | Why it counts | Here |
|---|---|---|---|---|
| 16 January | [SGLang can be installed](https://pypi.org/project/sglang/0.1.3/) | Engine | vLLM gets its closest rival | [3.2](../part-3-frameworks/deep-dives/3.02-sglang.md) |
| 18 March | [NVIDIA announces GB200 NVL72](https://developer.nvidia.com/blog/nvidia-gb200-nvl72-delivers-trillion-parameter-llm-training-and-real-time-inference/) | Chip | 72 chips that act as one | [2.10](../part-2-techniques/cards/2.10-parallelism-rack-scale.md) |
| 6 May | ★ [DeepSeek-V2 for 1 yuan in and 2 yuan out, a million tokens](https://kr-asia.com/llm-prices-hit-rock-bottom-in-china-as-alibaba-cloud-enters-the-fray) | Price | Sets off China's price war | [4.6.5](../part-4-companies/case-studies/05-price-war.md) |
| 7 May | ★ [DeepSeek-V2 stores its notes compressed](https://arxiv.org/abs/2405.04434) | Technique | The model itself does the work of cache software | [2.18.1](../part-2-techniques/breakthroughs/01-attention-memory.md) |
| 14 May | [Google prices stored text](https://simonwillison.net/2024/May/14/context-caching-for-google-gemini/) | Price | The first price for cached tokens | [2.19.5](../part-2-techniques/case-studies/05-prompt-caching-pricing.md) |
| 20 June | [Character.AI tells how it serves 20,000 questions a second](https://blog.character.ai/optimizing-ai-inference-at-character-ai/) | Model | Model, engine and product designed together | [2.19.1](../part-2-techniques/case-studies/01-character-ai.md) |
| 24 June | ★ [Kimi's service around one shared store of notes](https://arxiv.org/abs/2407.00079) | Technique | The split proves itself in live use | [2.18.9](../part-2-techniques/breakthroughs/09-mooncake.md) |
| August `[VERIFY]` | [Anyscale stops selling tokens](https://www.anyscale.com/press/anyscale-launches-new-service-anyscale-endpoints-10x-more-cost-effective-for-most-popular-open-source-llms) | Company | The first host that we found to give up the token business. The linked note of June 2024 only folds it into the platform; the day, 1 August, we saw in search results only. It came back in December 2026 | [4.3.12](../part-4-companies/deep-dives/anyscale.md) |
| 2 August | [DeepSeek stores prompts on disk, 90% off](https://api-docs.deepseek.com/news/news0802/) | Price | Caching becomes automatic | [2.19.5](../part-2-techniques/case-studies/05-prompt-caching-pricing.md) |
| 14 August | [Anthropic sells cached text at a tenth of the price](https://platform.claude.com/docs/en/release-notes/overview) | Price | The discount that agents live on | [2.19.5](../part-2-techniques/case-studies/05-prompt-caching-pricing.md) |
| 12 September | ★ [OpenAI releases o1-preview, a model that thinks first](https://openai.com/index/learning-to-reason-with-llms/) | Model | Writing becomes the main cost | [2.18.11](../part-2-techniques/breakthroughs/11-reasoning-agents.md) |
| 25 September | [NVIDIA buys OctoAI](https://www.geekwire.com/2024/chip-giant-nvidia-acquires-octoai-a-seattle-startup-that-helps-companies-run-ai-models/) | Company | The second optimization firm that NVIDIA buys within five months, after Deci | [4.6.3](../part-4-companies/case-studies/03-compiler-startups.md) |
| 12 November | [Red Hat agrees to buy Neural Magic](https://www.redhat.com/en/about/press-releases/red-hat-acquire-neural-magic) | Company | Red Hat gets a team that writes vLLM | [4.3.13](../part-4-companies/deep-dives/red-hat.md) |
| 26 December | [DeepSeek-V3 brings its own guesser](https://api-docs.deepseek.com/news/news1226/) | Model | Design across model, engine and chip | [2.19.2](../part-2-techniques/case-studies/02-deepseek-inference-system.md) |

## 2025

| Date | What happened | Kind | Why it counts | Here |
|---|---|---|---|---|
| 20 January | ★ [DeepSeek releases R1 with open weights](https://api-docs.deepseek.com/news/news250120/) | Model | Anybody can now sell a reasoning model | [4.0](../part-4-companies/4.00-history.md) |
| 24 February | [Anthropic shows Claude Code](https://www.anthropic.com/news/claude-3-7-sonnet) | Model | Coding agents become a main load | [2.19.6](../part-2-techniques/case-studies/06-coding-agent-traffic.md) |
| 1 March | ★ [DeepSeek publishes its serving design and a theoretical margin](https://raw.githubusercontent.com/deepseek-ai/open-infra-index/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md) | Technique | The most detailed account of a live service | [2.19.2](../part-2-techniques/case-studies/02-deepseek-inference-system.md) |
| 18 March | [NVIDIA launches Dynamo](https://nvidianews.nvidia.com/news/nvidia-dynamo-open-source-library-accelerates-and-scales-ai-reasoning-models) | Engine | An open layer above all engines | [3.4](../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md) |
| 27 March | [On NVIDIA chips SGLang no longer needs vLLM](https://raw.githubusercontent.com/sgl-project/sglang/v0.4.4.post2/python/pyproject.toml) | Engine | After fourteen months on the shoulders of its rival | [3.19.2](../part-3-frameworks/case-studies/02-sglang-history.md) |
| 5 May | [SGLang's team repeats DeepSeek's design in the open](https://www.lmsys.org/blog/2025-05-05-large-scale-ep/) | Engine | Expert models become normal for hosts | [2.19.7](../part-2-techniques/case-studies/07-rack-scale-vllm-sglang.md) |
| 7 May | [The PyTorch Foundation takes vLLM](https://pytorch.org/blog/press-release-pytorch-foundation-expands-welcomes-projects-vllm-deepspeed/) | Engine | Its name belongs to no company | [3.1](../part-3-frameworks/deep-dives/3.01-vllm.md) |
| 14 May | [Google shows AlphaEvolve](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) | Technique | A model improves the software that it runs on | [2.16](../part-2-techniques/cards/2.16-ai-written-inference.md) |
| 20 May | [Red Hat, Google and others launch llm-d](https://www.redhat.com/en/about/press-releases/red-hat-launches-llm-d-community-powering-distributed-gen-ai-inference-scale) | Engine | Routing and the split for Kubernetes | [3.5](../part-3-frameworks/deep-dives/3.05-llm-d.md) |
| 10 June | [OpenAI cuts the price of o3 by 80%](https://community.openai.com/t/o3-is-80-cheaper-and-introducing-o3-pro/1284925) | Price | The same model for a fifth of the price, overnight | [5.2](../part-5-economics/5.2-prices.md) |
| 16 June | [SGLang's team shows DeepSeek on a rack of 72 chips](https://www.lmsys.org/blog/2025-06-16-gb200-part-1/) | Engine | 2.7 times the output of an H100 for each chip, by its makers | [2.19.7](../part-2-techniques/case-studies/07-rack-scale-vllm-sglang.md) |
| 24 June | [NVIDIA describes its 4-bit format NVFP4](https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/) | Chip | Half the bits again, with scales in the chip | [2.6](../part-2-techniques/cards/2.06-quantization.md) |
| 5 August | [OpenAI releases gpt-oss in 4 bits](https://openai.com/index/introducing-gpt-oss/) | Model | An American open model from a large lab | [2.0](../part-2-techniques/2.00-history.md) |
| 29 September | [DeepSeek adds sparse attention and halves its prices the same day](https://api-docs.deepseek.com/news/news250929/) | Price | A new model design is passed on as a price | [2.2](../part-2-techniques/cards/2.02-efficient-attention.md) |
| 9 October | [InferenceMAX, later InferenceX, goes online](https://newsletter.semianalysis.com/p/inferencemax-open-source-inference) | Technique | Public tests that never stop | [3.16](../part-3-frameworks/3.16-measuring-performance.md) |
| 11 December | [Hugging Face stops developing its engine](https://raw.githubusercontent.com/huggingface/text-generation-inference/main/README.md) | Engine | It sends its users to vLLM and SGLang | [3.19.3](../part-3-frameworks/case-studies/03-tgi-maintenance.md) |
| 24 December | ★ [NVIDIA licenses Groq's technology and hires its founder](https://groq.com/newsroom/groq-and-nvidia-enter-non-exclusive-inference-technology-licensing-agreement-to-accelerate-ai-inference-at-global-scale) | Company | Not a purchase: a license with people | [4.8](../part-4-companies/4.08-deals.md) |

## 2026

| Date | What happened | Kind | Why it counts | Here |
|---|---|---|---|---|
| 8 January | [Zhipu lists in Hong Kong](https://www.caixinglobal.com/2026-01-08/chinas-zhipu-ai-jumps-in-hong-kong-debut-102401610.html) | Company | The first firm that lives mainly from language models to open its books, that we found | [4.6.5](../part-4-companies/case-studies/05-price-war.md) |
| 21 January | [AMD chips become a standard target of vLLM](https://rocm.blogs.amd.com/software-tools-optimization/vllm-omni/README.html) | Chip | 93% of the test groups pass | [3.19.6](../part-3-frameworks/case-studies/06-rocm-amd.md) |
| 22 January | [Inferact starts with $150 million](https://inferact.ai/news/introducing-inferact-building-the-future-of-ai-inference) | Company | The makers of vLLM found a firm | [4.3.7](../part-4-companies/deep-dives/inferact.md) |
| 6 February | ★ [Agents send more tokens than people on OpenRouter](https://openrouter.ai/state-of-ai/2026) | Model | On this marketplace the main customer is a program | [1.5](../part-1-foundations/1.5-workloads.md) |
| 5 March | [FlashAttention-4 for Blackwell chips](https://arxiv.org/abs/2603.05451) | Technique | Kernels are written anew for each chip | [3.9](../part-3-frameworks/layers/3.09-kernels.md) |
| 16 March | [NVIDIA announces racks with Groq's chips](https://developer.nvidia.com/blog/inside-nvidia-groq-3-lpx-the-low-latency-inference-accelerator-for-the-nvidia-vera-rubin-platform/) | Chip | Two kinds of chip share one answer | [3.18](../part-3-frameworks/3.18-hardware.md) |
| 5 May | [RadixArk starts with $100 million](https://www.radixark.com/blog/radixark-launches-100m-seed) | Company | The makers of SGLang found a firm | [4.3.8](../part-4-companies/deep-dives/radixark.md) |
| 14 May | [Cerebras lists on Nasdaq](https://www.sec.gov/Archives/edgar/data/0002021728/000162828026056357/cbrs-20260630.htm) | Company | A chip maker with an inference cloud shows its accounts | [4.4.1](../part-4-companies/profiles/01-chip-makers.md) |
| 27 July | [Kimi K3 with 2.8 trillion weights](https://arxiv.org/abs/2607.24653) | Model | Most layers without growing notes | [2.2](../part-2-techniques/cards/2.02-efficient-attention.md) |
| 28 July | [Qualcomm completes the purchase of Modular](https://www.sec.gov/Archives/edgar/data/0000804328/000080432826000086/qcom-20260628.htm) | Company | $3.1 billion in shares for a compiler and engine | [4.3.10](../part-4-companies/deep-dives/modular.md) |
| 14 August | [SpaceX completes the purchase of Cursor's maker](https://www.sec.gov/Archives/edgar/data/1181412/000162828026056945/spcx-20260814.htm) | Company | A large customer of hosts joins a lab | [2.19.4](../part-2-techniques/case-studies/04-cursor-fireworks-speculative-edits.md) |
| 1 September | [GPU-hours get 11% to 30% dearer at Fireworks](https://www.usagepricing.com/blueprint/activity/fireworks-ai-2026-08-12-gpu-price-increase) | Price | Chips are scarce again | [4.3.2](../part-4-companies/deep-dives/fireworks-ai.md) |
| 1 September | [Anthropic prices cached text at 2.5% of input on Claude Fable 5.1](https://platform.claude.com/docs/en/release-notes/overview) | Price | Reading the same text again is almost free | [2.3](../part-2-techniques/cards/2.03-prefix-caching.md) |
| 2 September | ★ [NVIDIA agrees to buy Hugging Face](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000078/nvda-20260902.htm) | Company | $11.9 billion by the filing, $12.9 billion by its own post; not closed at the end of the year | [4.8](../part-4-companies/4.08-deals.md) |
| 10 September | [DeepSeek V4.1 Flash needs a quarter of the fast memory for notes that its forerunner needed](https://api-docs.deepseek.com/news/news260910/) | Model | Small notes, low price | [2.2](../part-2-techniques/cards/2.02-efficient-attention.md) |
| 20 October | [DeepSeek opens the core of its engine](https://github.com/deepseek-ai/DeepInfer/blob/cdd32f0ce5827ccdb817745d961d27c5353ec61e/doc/inference_deployment_qa.md) | Engine | And names vLLM as its origin | [4.7](../part-4-companies/4.07-in-house-teams.md) |
| 10 November | [Stripe completes the purchase of OpenRouter](https://stripe.com/blog/analyzing-quadrillions-of-tokens-processed-on-openrouter-2026) | Company | The cash desk of the token trade changes hands | [4.3.16](../part-4-companies/deep-dives/openrouter.md) |
| 19 November | [Anthropic lists on Nasdaq](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm) | Company | A lab shows its costs by the quarter | [5.3](../part-5-economics/5.3-margins.md) |
| 20 November | [TensorRT-LLM drops the TensorRT compiler](https://nvidia.github.io/TensorRT-LLM/release-notes.html) | Engine | NVIDIA's engine for text loses the compiler that gave it its name | [3.3](../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md) |
| 25 November | [First public results for Amazon's Trainium3](https://inferencex.semianalysis.com/news#2026-11-25-trainium3-results) | Chip | Another chip can be compared | [3.18](../part-3-frameworks/3.18-hardware.md) |
| 1 December | [µSmith: agents write whole engines](https://arxiv.org/abs/2612.02898) | Technique | Built with Claude; no code is public | [2.18.12](../part-2-techniques/breakthroughs/12-ai-written-code.md) |
| 1 December | [Some sellers raise the price of an old open model](https://github.com/sst/models.dev) | Price | Token prices do not only fall | [5.2](../part-5-economics/5.2-prices.md) |
| 3 December | [Together renews 3,072 H100 chips at a price 72% higher](https://www.sec.gov/Archives/edgar/data/1549084/000149315226055766/ex99-1.htm) | Price | Chips of 2022 gain value as they age | [4.3.3](../part-4-companies/deep-dives/together-ai.md) |
| 21 December | [Kernels written by OpenAI's GPT-Ada lead a public test](https://inferencex.semianalysis.com/news/2026-12-21-kimi-k31-pro-gb300-gpt-ada) | Technique | Outsiders cannot repeat them yet | [2.18.12](../part-2-techniques/breakthroughs/12-ai-written-code.md) |

## Related pages

- [How inference got fast: a history](../part-2-techniques/2.00-history.md) · [How inference software developed](../part-3-frameworks/3.00-history.md) · [How the industry formed](../part-4-companies/4.00-history.md) · [Deals](../part-4-companies/4.08-deals.md) · [Sixty key papers](key-papers.md)
