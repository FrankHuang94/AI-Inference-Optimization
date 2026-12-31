# 4.3.14 NVIDIA's inference software

**Type:** company deep dive 4.3.14 · **Checked:** 2026-12-31 · **Group:** chip maker, its software business · **Sources:** filings, documentation, release notes, price pages, code history, a customer's post, press · **Reading time:** 15 minutes

**What this page covers.** Only the software that runs, packages and spreads models, and only as a business. The engine [TensorRT-LLM](../../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md) and the traffic director [Dynamo](../../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md) have pages of their own. So has the [opening of the closed core](../../part-3-frameworks/case-studies/04-nvidia-opens-software.md).

## Snapshot

| | |
|---|---|
| What it does | Gives most of its software for running models away. Sells support, a steadier edition and some closed parts, by the chip |
| List price | [$4,500](https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html) for each chip and year, or $1 an hour in clouds |
| Last figure for software sales | [$1.5 billion](https://www.fool.com/earnings/call-transcripts/2024/11/20/nvidia-nvda-q3-2025-earnings-call-transcript/) a year, a run rate for all its software, service and support, November 2024 (its chief financial officer, grade C) |
| Newest purchase | Hugging Face. About $11.9 billion by the filing, [$12.9 billion](https://blogs.nvidia.com/blog/nvidia-to-acquire-hugging-face/) with extra pay for staff who stay. Agreed in September 2026, not closed |
| Chips | Makes them |
| Verdict | **Temporary advantage.** Its own container now runs on open engines that others lead, and more of its software is free each year. What lasts lies below: CUDA and the chips |

(Conflict note: Anthropic made the author of this page. NVIDIA committed to [invest up to $10 billion](https://www.anthropic.com/news/microsoft-nvidia-anthropic-announce-strategic-partnerships) in Anthropic and [bought shares](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm) at its listing, for about $10 billion by press reports that an [analyst](https://futurumgroup.com/insights/anthropic-ipo-makes-its-biggest-suppliers-shareholders/) cites (grade E). AMD, the rival on this page, bought shares, too, and is to supply Anthropic from 2027. Anthropic runs models on NVIDIA chips. Claude Code helped to write parts of Dynamo and TensorRT-LLM.)

## Founding story

There is no founder here, but a slow turn. In 2006 NVIDIA gave programmers CUDA, a language for its chips. In 2016 came a compiler for finished models, in 2018 a server program. All of it was meant to sell chips.

Around 2023 software was to become a business of its own. In November of that year the chief financial officer promised [a run rate of $1 billion](https://www.fool.com/investing/2023/11/28/nvda-stock-earnings-call-q3-ai-stocks/) for software and support by January. In March 2024 NVIDIA packed models with their engines into one container, called NIM, and sold it. In August it aimed for nearly $2 billion a year.

**Then the direction changed.** In March 2025 Dynamo appeared, free, and the core of TensorRT-LLM was opened. In March 2026 NIM dropped NVIDIA's own engine for the free vLLM (versions in `data/calc/nim_engine_versions.csv`). Since about August 2026 NIM itself is [free of charge](https://docs.nvidia.com/nim/large-language-models/2.1.8/about-nim-llm/nim-offerings). In October NVIDIA opened [Run:ai](https://developer.nvidia.com/blog/nvidia-runai-is-now-open-source-as-part-of-nvidia-dsx-ai-factory-platform/), the program for sharing chips that it had bought for a reported $700 million. NVIDIA explains single steps: an open Run:ai, it writes, lets partners bring products to market faster. We found no public statement on the turn as a whole.

## Timeline

![Timeline from November 2006 to October 2026: CUDA, TensorRT, Triton, NIM, the last software figure, Run:ai, Dynamo, the opened core, Groq, NIM with vLLM only, NIM free of charge, Hugging Face, Run:ai opened, and the 2,000 dollars for each chip and year that Jensen Huang named as an example.](../../assets/svg/nvidia-timeline.svg)

**Figure 1. For ten years more to sell, for two years more to give.** Source: `data/milestones.csv` and `data/deals.csv`, 2006 to 2026.

## What customers buy

![Four offers: free containers and engines, a yearly subscription at 4,500 dollars for each chip, the same by the hour in clouds for 1 dollar, and supported editions of single tools such as Run:ai at 2,600 dollars.](../../assets/svg/nvidia-doors.svg)

**Figure 2. The newest version is free. A version that stays the same, and somebody to call, cost money.** Source: NVIDIA's price and license pages and AWS Marketplace, December 2026.

NVIDIA sells no tokens. It gives four of its own models away on [OpenRouter](https://openrouter.ai/providers), about 28 trillion tokens in 30 days, and may train on the text that it gets there (grade A).

## Software stack

![Three layers. Closed: CUDA, TensorRT and cuDNN, licensed for NVIDIA chips only, 9,330 compiled kernels, the software for the Groq chips. Open: TensorRT-LLM, Dynamo, NIXL, Run:ai, Model Optimizer, Slurm. From others: vLLM and SGLang inside NIM.](../../assets/svg/nvidia-stack.svg)

**Figure 3. The base is closed, the middle is open, and the engine in the container comes from others.** Source: licenses and release notes, December 2026.

The terms for the closed base are plain. CUDA's tools, TensorRT and the drivers are ["licensed solely to run on systems with NVIDIA Platforms"](https://www.nvidia.com/en-us/agreements/enterprise-software/product-specific-terms-for-ai-products/). The open parts carry a free license. The editions with support exist for NVIDIA chips only.

## Technical approach

| Technique | What it does | Its number and what is missing | Grade |
|---|---|---|---|
| [2.1 Kernels](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | 9,330 compiled programs inside TensorRT-LLM | At equal speed for the user between 0.25 and 1.76 times the best rival, in 16 public pairs ([page 3.3](../../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md)) | A |
| [2.8 Prefill and decode split](../../part-2-techniques/cards/2.08-prefill-decode-split.md) | Dynamo gives reading and writing to different servers | Against the plain engine, in eight public pairs: at the lowest speed for each user ahead in all eight, 1.2 to 2.6 times the work. At a middle speed 0.99 to 1.4 in seven pairs and 2.5 in the one with coding sessions. At the highest speed behind in seven of eight, 0.16 to 0.68. Models, chips and dates in [`dynamo_vs_plain.csv`](../../../data/calc/dynamo_vs_plain.csv) ([page 3.4](../../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md)) | A |
| [2.6 Quantization](../../part-2-techniques/cards/2.06-quantization.md) | NVFP4, a format of 4 bits built into its newer chips | On the card, with the quality tests | |
| [2.13 Smaller models](../../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) | Puzzle, by the team bought with Deci: a model of 51 billion numbers made from one of 70 billion | [2.17 times the work, 98.4% of the test scores](https://arxiv.org/abs/2411.19146) on one H100, its own test | C |

## The insight behind the company

![Bar chart in billions of dollars. License and team of Groq 17, purchase of Hugging Face 11.9, license and team of Poolside 6.6, software sales in a year 1.5.](../../assets/charts/nvidia-money.svg)

**Figure 4. Three deals cost far more than NVIDIA last said it earns with software in a year.** Source: filings of 2026; earnings call of November 2024. The deals are single payments, the sales a yearly rate and two years older. Groq designs chips, and its price is for a license. Hugging Face is not closed.

**The software sells the chip.** That is our reading, and the numbers fit it. In the quarter of the last software figure all sales were $35.1 billion. So software and support were about one dollar in a hundred. The annual reports of 2025 and 2026 carry the same standard warning: NVIDIA ["may fail to sell any meaningful standalone software or services"](https://s201.q4cdn.com/141608511/files/doc_financials/2026/q4/10K-NVDA.pdf).

The chief executive sees it differently. In October 2026 Jensen Huang said that software licenses would become "a major part" of the business, for example at [about $2,000 for each chip and year](https://www.tomshardware.com/pc-components/gpus/nvidia-discusses-usd2-000-per-gpu-annual-software-fee-for-running-agents-on-ai-infrastructure-firm-already-charges-more-than-twice-that-amount-for-its-ai-enterprise-software-platform) for software that runs agents (press, grade E). It was an example without a product or a date. It is less than half of today's list price.

## Contributions to open source

![Bars of changes in the second half of 2026. vLLM: AMD 1,343, Intel 511, NVIDIA 330. SGLang: AMD 791, NVIDIA 430, Intel 334. PyTorch: Intel 655, AMD 633, NVIDIA 295.](../../assets/charts/nvidia-people.svg)

**Figure 5. In the engines of others NVIDIA works hard, and AMD harder.** Source: code history, July to December 2026, counted by company address, `data/calc/chipmakers_in_projects.csv` and `pytorch_people.csv`, grade A.

In all of 2024 NVIDIA's people had made seven changes to vLLM and SGLang. In half of 2026 it was 760. NVIDIA also owns useful pieces: NIXL, which moves data between chips, Model Optimizer, which shrinks models, and since December 2025 Slurm, the job planner of many supercomputers. Some users [feared](https://www.thestar.com.my/tech/tech-news/2026/04/07/nvidia-acquisition-of-schedmd-sparks-worry-among-ai-specialists-about-software-access) that Slurm would now favor NVIDIA chips (press, grade E). A year later the plug-ins for AMD, Intel and Amazon are still there, and in October 2026 NVIDIA's own people wrote a new one for AMD (our reading of its code, grade A).

## Independent performance evidence

NVIDIA sells no answers, so the outside tests of the other company pages do not apply. We found no outside test of NIM. There is something better: NVIDIA's own list of problems.

![Dot chart of 36 set-ups in which NVIDIA's engine did less work than the free vLLM, by 12% to 80%, 19.5% in the middle.](../../assets/charts/nvidia-nim.svg)

**Figure 6. In the last container with its own engine NVIDIA advised large models to use the other one.** Source: [release notes of NIM 1.15](https://archive.docs.nvidia.com/nim/large-language-models/1.15.0/release-notes.html), read December 2026, our count, grade C. A list of known problems shows losses only.

The next version came without the own engine. In InferenceX, the public benchmark, the picture is mixed: TensorRT-LLM leads clearly with some models and is far behind with others.

## Customer case study

**Microsoft Bing, December 2024.** The best case is told [by the customer](https://blogs.bing.com/search-quality-insights/2024/12/Bing-s-Transition-to-LLM-SLM-Models-Optimizing-Search-with-TensorRT-LLM/). Bing moved a small language model for its "deep search" from vLLM to TensorRT-LLM, on A100 chips. Nineteen of twenty batches were ready within 3.03 seconds, before within 4.76. One running copy answered 6.6 queries a second in place of 4.2. Bing writes that the cost fell by 57%.

**Checking the arithmetic.** 6.6 is 57% more than 4.2. So the post seems to have taken 57% more queries for 57% less cost (our reading). At the same price for a machine one query costs 36% less.

**And two things changed at once.** The old side was a vLLM of October 2023 with 16-bit numbers. The new side was half a year younger and used 8 bits. So the gain belongs to the format and to the age as well as to the engine. Grade D.

## Customers

| Evidence level | Who |
|---|---|
| Own words, about free software | Bing; Baseten, DeepInfra, Prime Intellect and Together AI use [Dynamo](../../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md) |
| Quoted or named by NVIDIA, in its own material | [Pinterest](https://nvidianews.nvidia.com/news/dynamo-1-0) on Dynamo; [Amgen (for training) and ServiceNow](https://www.nvidia.com/en-us/data-center/products/ai-enterprise/) on the paid package |
| Resells or manages it | AWS, Microsoft, Google and Oracle in their shops; AWS also manages Dynamo |
| Lost their service after a purchase | Customers of OctoAI, Lepton and CentML. Inception ended its service on 28 December 2026; that NVIDIA buys the firm is only reported (grade E) |

We found no customer who says in public what it pays for the software.

## Pricing

A license of $4,500 is 51 cents an hour if the chip never rests. In a cloud the same right costs $1 an hour. So from 4,500 hours a year, about half the time, the yearly license is cheaper (our calculation). Five years cost as much as four. For some cards a license of five years is included. Schools and young firms pay a quarter.

## Revenue

| Said on | Figure for software, service and support | Type | Grade |
|---|---|---|---|
| 21 November 2023 | $1 billion a year by January 2024 | Forecast | C |
| 28 August 2024 | Nearly $2 billion a year by January 2025 | Forecast | C |
| 20 November 2024 | $1.5 billion a year, above $2 billion by January 2025 | Run rate and forecast | C |
| Since then | None, in every call and filing that we opened | | |

**Two years of silence are a finding, too.** The figures contain more than inference, for example software for simulation. NVIDIA's reports have no line for software.

## Compute

It makes the chips and gets new ones first. For its own research it also rents: contracts for data centers and clouds of a little over $100 billion, its chief financial officer said in the [earnings call](https://s201.q4cdn.com/141608511/files/content_files/NVDA-3Q27-Earnings-Transcript.pdf) of 17 November 2026 (grade C).

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose NVIDIA |
|---|---|---|
| [vLLM and Inferact](inferact.md), [SGLang and RadixArk](radixark.md) | Free, on many kinds of chips, first with new models | The same engines, tested for its chips, with support |
| [Red Hat](red-hat.md) | Support for vLLM on several kinds of chips | One supplier for chip and software |
| [Modular](modular.md), owned by Qualcomm | One program for several makers of chips | The widest range of finished kernels |
| AMD's software | Free, and more people in the open engines | A lead of many years in CUDA |

**One firm, four roles.** NVIDIA is or was a shareholder of eight of our sixteen companies: Baseten, Fireworks, Together, fal, DeepInfra, RadixArk, Tensormesh, and OpenRouter until its sale (`data/calc/nvidia_stakes.csv`). It makes the chips that nearly all of them rent. It writes code in the two engines that most of them use, and it sells support beside them. How much of the money raised returns to NVIDIA as orders nobody says, that we found.

**Trouble with its purchases.** The US Justice Department examines whether the Groq deal was built [to avoid a review](https://thenextweb.com/news/doj-nvidia-groq-licensing-antitrust-review) (New York Times, September 2026, relayed, grade E). It has also [looked at](https://www.tomshardware.com/tech-industry/artificial-intelligence/dept-of-justice-reportedly-probes-nvidia-over-usd13-billion-hugging-face-ai-platform-acquisition-concerns-raised-over-competition-in-ai-and-pressure-on-customers) Hugging Face and at the maker of Slurm (Reuters, relayed, grade E). NVIDIA calls the Groq story "a prime example of the American system working as designed". Two US agencies wrote on 17 December that large deals of this kind [must be reported](https://www.ftc.gov/system/files/ftc_gov/pdf/joint-ftc-doj-reverse-acquihire-statement.pdf) in advance. For Hugging Face NVIDIA itself [asked](https://ieu-monitoring.com/editorial/eu-commission-to-review-nvidias-proposed-acquisition-of-hugging-face/1257079) the European Commission for a review and may not close before it ends.

**Trouble with its software.** In May 2026 NVIDIA closed a [hole in its server Triton](https://www.tenable.com/cve/CVE-2026-24207), rated 9.8 of 10, that let strangers in without a login. In August 2025 the security firm Wiz had shown how to [take over](https://www.infosecurity-magazine.com/news/vulnerabilities-nvidias-triton/) a Triton server completely. In one search we found no report of a real break-in this way. Twelve NIM models, among them the container of Kimi K3, lose support on [17 January 2027](https://docs.nvidia.com/nim/large-language-models/2.1.8/resources/eol-notices). NVIDIA promises at least 30 days of notice. On which day it told its customers the page does not say. In May 2026 speakers sued NVIDIA and eight other firms for training on their voices without consent ([press](https://capitolnewsillinois.com/news/tech-giants-sued-over-stealing-voices-of-well-known-journalists-voice-actors-to-train-ai/), grade E).

**What became of the firms it bought** is told on the pages on [deals](../4.08-deals.md) and on [the compiler startups](../case-studies/03-compiler-startups.md).

## Advantage test

![Bar chart of nine scores from 0 to 5. Access to chips and capital score 5. Talent scores 4. Open source and neutrality score 3. Lock-in and customers score 2. Speed and data score 1.](../../assets/charts/nvidia-advantage.svg)

**Figure 7. The strength lies under the software, not in it.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 1 | No outside test of what it sells; its own engine leads some tests and loses others |
| Workflow lock-in | 2 | Code in CUDA must be rewritten to leave, but NIM and Dynamo, which stand here, have standard interfaces |
| Influence over open source | 3 | Owns widely used parts; leads neither of the two main engines |
| Access to chips | 5 | Makes them |
| Customer relationships | 2 | Praise and cases about free software; nobody speaks of the paid edition |
| Proprietary workload data | 1 | May train on the text sent to its free models; no gain shown for its software |
| Talent | 4 | Authors of formats and kernels that the whole field uses |
| Neutrality | 3 | Any model in any large cloud, on one maker's chips |
| Access to capital | 5 | The balance sheet of one of the world's largest companies |

**Could a well-funded rival copy this in 12 months?** The container, the planner and the sharing of chips, yes. Red Hat sells much the same. CUDA with its thousands of kernels, no. But a customer who runs vLLM hardly touches CUDA, and vLLM runs on other chips as well.

**Verdict: temporary**, for the software as a business. Its engine lost its place in its own product to free rivals within two and a half years. The base below has lasted for twenty years, and what it earns stands in the price of the chip.

## Bull case, bear case

**Bull.** Millions of chips are in use. A small fee on each, for agents and support, would be a large business. With Hugging Face NVIDIA would own the place where most open models are found.

**Bear.** Everything that it charged for becomes free after a while. Others lead the engines, AMD has more people in them, and its purchases now meet the authorities.

**The fact that would settle it:** a software figure in a filing, or a price list for the agent software.

The nearest semiconductor comparison is the design kit that a chip factory gives its customers. It costs them little, works for one factory only and brings orders for wafers. The comparison breaks on rivals. Only the factory can write its own design kit. The engines for NVIDIA's chips have free rivals, and these work for other chips, too.

## Related pages

- [TensorRT-LLM](../../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md), [Dynamo](../../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md), [NVIDIA opens its software](../../part-3-frameworks/case-studies/04-nvidia-opens-software.md)
- [Why chip makers buy software companies](../case-studies/04-chip-makers-buy-software.md), [deals](../4.08-deals.md)
- [Where the hardware matters](../../part-3-frameworks/3.18-hardware.md)
- [6.3 Scenarios to 2030](../../part-6-synthesis/6.3-scenarios.md)

## Sources

- [A] NVIDIA, annual report for the year to January 2026. <https://s201.q4cdn.com/141608511/files/doc_financials/2026/q4/10K-NVDA.pdf>
- [B] NVIDIA, price list and license guide, opened 2026-12-31. <https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/latest/pricing.html>
- [B] NVIDIA, NIM offerings, version 2.1.8, opened 2026-12-31. <https://docs.nvidia.com/nim/large-language-models/2.1.8/about-nim-llm/nim-offerings>
- [B] NVIDIA, release notes of NIM 1.15 (2025), last changed 2026-08-21. <https://archive.docs.nvidia.com/nim/large-language-models/1.15.0/release-notes.html>
- [C] Earnings call of 20 November 2024, transcript. <https://www.fool.com/earnings/call-transcripts/2024/11/20/nvidia-nvda-q3-2025-earnings-call-transcript/>
- [D] Bing (2024-12-17). TensorRT-LLM in search. <https://blogs.bing.com/search-quality-insights/2024/12/Bing-s-Transition-to-LLM-SLM-Models-Optimizing-Search-with-TensorRT-LLM/>
