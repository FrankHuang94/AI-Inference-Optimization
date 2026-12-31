# 4.3.10 Modular

**Type:** company deep dive 4.3.10 · **Checked:** 2026-12-31 · **Group:** compiler and engine company, owned by a chip maker · **Sources:** filings of the buyer, company posts and license, source code, two long interviews with the founders, one customer's post, a public marketplace · **Reading time:** 15 minutes

## Snapshot

| | |
|---|---|
| What it does | Writes a language (Mojo) and an engine (MAX) that run the same model on chips of several makers. Sells tokens and reserved machines |
| Founded | January 2022, San Francisco Bay Area |
| Owner | Qualcomm, since 28 July 2026 ([release](https://www.qualcomm.com/news/releases/2026/07/qualcomm-completes-acquisition-of-modular); the day stands in its annual report) |
| Price of the sale | About $3.1B in shares on the day of closing; [$2,615M](https://s204.q4cdn.com/645488518/files/content_files/QCOM-09-27-26-10-K_Final-v2-IR.pdf) in the buyer's books (filings, grade A) |
| Money raised before | $380M; last value $1.6B, September 2025 |
| Revenue | Not published, neither by Modular nor by its owner |
| Chips | Rented |
| Verdict | **Unproven.** Some of the best compiler people in the field. But no neutral benchmark has a result with MAX, and the firm that promised neutral ground now belongs to a chip maker |

(Conflict note: Anthropic made the author of this page. General Catalyst has invested in Modular and in [Anthropic](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation). GV, the largest seller of Modular's shares, belongs to Alphabet, which owns a part of Anthropic. Modular's engineers use Claude, among other tools. Its service sells open models that compete with Claude.)

## Founding story

Chris Lattner started LLVM, the kit from which most compilers are built, and the language Swift at Apple. Tim Davis led products for TensorFlow at Google. They met there while Lattner ran the software for Google's TPU chips.

In 2021 Davis [asked](https://www.latent.space/p/modular) 50 to 100 companies what hurt. The answer became the idea of the firm. The fastest code is written by the makers of chips, each for its own chip. A company with two kinds of chips needs everything twice.

They did not plan a new language. ["I'm not going to invent a programming language"](https://signalsandthreads.com/why-ml-needs-a-new-programming-language/) was Lattner's first thought. But the team found no other way to write one fast program for several chips.

**The product changed once.** In May 2023 Modular showed an engine that ran finished models on *processors*. In December 2024 MAX began to serve language models on NVIDIA's graphics chips. So it became a rival of [vLLM](../../part-3-frameworks/deep-dives/3.01-vllm.md). The firm gives no reason. We read it as an answer to the language models.

## Timeline

![Timeline from January 2022 to December 2026: first code, Mojo, the engine on NVIDIA chips, open kernels, AMD chips, two large rounds, BentoML, the sale to Qualcomm, open language, readable engine, a jump on the marketplace.](../../assets/svg/modular-timeline.svg)

**Figure 1. Four and a half years from the first line of code to the sale.** Source: `data/milestones.csv`, `data/funding.csv` and `data/deals.csv`, 2022 to 2026.

## What customers buy

![Four offers: the free language and engine, tokens on its own site, the same tokens cheaper on a marketplace, reserved machines and private installations by contract.](../../assets/svg/modular-doors.svg)

**Figure 2. The tools are free, the running of models is sold.** Source: Modular's [prices](https://www.modular.com/pricing) and OpenRouter, December 2026.

On the marketplace OpenRouter the service carries another name, [ModelRun](https://openrouter.ai/provider/modelrun). The same call costs 1 to 7 times as much on Modular's own site, 2.3 times in the middle of seven models (`data/calc/modular_own_vs_openrouter.csv`). We found no word on why.

## Software stack

![Three layers. Open source: Mojo and the kernels. Readable, but not open: the engine MAX with its new core Mach. Rented: chips of NVIDIA and AMD from Cirrascale, HydraHost and TensorWave, TPUs from Google, base on AWS.](../../assets/svg/modular-stack.svg)

**Figure 3. Three quarters of the code are open source, but not the engine itself.** Source: source tree of version 26.8.0, December 2026, our count, `data/calc/modular_source_tree.csv`, grade A.

**MAX may be read and used free, but it is not open source.** Its [license](https://www.modular.com/legal/max-license) lets anybody change it and pass the result on, but only as a finished program. The changed source text may be shown only in a copy that is made to send the changes back. Whoever sells it as a service must show Modular's mark. The usual definition of open source allows no such limits. Mojo has been open source since August 2026.

Kernels are the small programs that do one step of arithmetic on a chip. Mojo is the language in which Modular writes them.

One detail is telling. Mach, the new core of the engine, is written in Rust and not in Mojo. A rewrite is planned.

## Technical approach

| Technique | What it does | Its number and what is missing | Grade |
|---|---|---|---|
| [2.1 Kernels and compilers](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | One library of kernels for all chips, 1.26 million lines | At multiplying square matrices level with NVIDIA's library at one size, 90% of it at the next. Language models do not use such squares, as [the firm itself says](https://www.modular.com/blog/matrix-multiplication-on-blackwell-part-4---breaking-sota) | C |
| [2.7 Guessing ahead](../../part-2-techniques/cards/2.07-speculative-decoding.md) | Five methods | None | |
| [2.8 Split](../../part-2-techniques/cards/2.08-prefill-decode-split.md), [2.11 Routing](../../part-2-techniques/cards/2.11-scheduling-routing.md) | Router that knows stored text | "Over 2x" in chats, everything else missing | D |
| [2.14 Pictures](../../part-2-techniques/cards/2.14-multimodal-media.md) | FLUX.2 on its compiler | 3.4 to 4.1 times the free Diffusers, by picture size | D |

**Its claims against vLLM have grown while the details have shrunk.** The first test, of December 2024, gives nearly all conditions. MAX was ["within 2%"](https://www.modular.com/blog/max-gpu-state-of-the-art-throughput-on-a-new-genai-platform) of vLLM (grade C). Eight later claims speak of "parity or better" up to 2.2 times the work, one of them of 5.5 times for the first word. Each of them leaves out the load, the model or the version of the rival (grade D).

## The insight behind the company

**"LLVM but for AI."** Before LLVM each chip maker wrote a compiler of its own. Then they shared one, and languages and chips could change independently. Modular wants to do the same for models.

In April 2025 Lattner explained why chip makers fail at this. They are ["structurally incapable of seeing a software ecosystem as a standalone product"](https://www.modular.com/blog/democratizing-ai-compute-part-9-why-do-hw-companies-struggle-to-build-ai-software). The post names Intel, AMD, Apple and Qualcomm. Fourteen months later Modular agreed to become part of one of them.

The comparison with LLVM breaks at one point. LLVM belongs to a foundation. MAX belongs to a company, and that company to a maker of chips.

## Contributions to open source

Mojo and its kernels stand in one [large public repository](https://github.com/modular/modular), with 275 names of authors in the second half of 2026. Outsiders may change the compiler since September. The use is still small. In December the package of MAX was loaded 14,000 times in thirty days, vLLM 3 million times (`data/calc/modular_downloads.csv`, machines included).

## Independent performance evidence

![Dot chart of ModelRun's places by price and by speed for seven models. DeepSeek V4.1 Flash 1214: 2nd of 71 by price and 65th by speed. DeepSeek 1017: 3rd and 40th of 52. MiniMax M3.1 Flash: 1st and 4th of 11. Gemma 4 31B: 5th and 4th of 21. GLM-5.3: 13th and 19th of 47. Qwen3.8 27B: 14th and 9th of 25. GLM-5.3-Flash: 31st and 13th of 49.](../../assets/charts/modular-places.svg)

**Figure 4. Cheap with five of seven models, fast with small ones, slow with the two that carry most of its traffic there.** Source: [OpenRouter](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214), half an hour on 31 December 2026, our count, grade A for the prices and B for the speeds.

In August the firm [wrote](https://www.modular.com/blog/modcon-announcements) that its endpoints ranked "at or near the top" for the first word and for speed. In late December this holds for Gemma 4 31B. It does not hold for the two DeepSeek models, which carry 94% of its tokens on OpenRouter. Whether it held in August we cannot check.

| Test, the same as for its rivals | Modular | Grade |
|---|---|---|
| [Artificial Analysis](https://artificialanalysis.ai/leaderboards/providers), 30 December 2026, one model stored; places are our count | DeepSeek V4.1 Flash: 29th of 29 by speed, 22nd by cost, perhaps at the higher prices of its own site (our reading) | B |
| Broken orders to tools, [.txt](https://providers.dottxt.ai/providers/modelrun.json), 24 to 31 December 2026 | Seven models: from 2nd of 18 to 43rd of 56 | B |
| Openbenchmarks, Epoch AI, Moonshot's check | Not in them | |
| InferenceX and MLPerf, the public tests of engines | No result with MAX | |
| Tests by two sellers of rented chips, one chip, Llama 3.1 8B | [Spheron](https://www.spheron.network/blog/modular-max-mojo-gpu-cloud-llm-inference/), May 2026: 7% to 16% more work than vLLM, level with NVIDIA's engine. [Vast.ai](https://vast.ai/article/modular-max-vs-vllm-performance-comparison-on-vast-ai), July 2025: 18% more, with five questions one after the other | D for both. Spheron does not name the version of NVIDIA's engine |

**The language has been tested by outsiders.** Scientists of [Oak Ridge National Laboratory](https://arxiv.org/abs/2509.21039) wrote four science programs in Mojo (September 2025, grade A). Where memory sets the limit, Mojo was level with AMD's language and reached 78% to 102% of NVIDIA's. In heavy arithmetic it reached 59% and 82% on the NVIDIA chip and 38% on the AMD chip. The fourth program ran more than twice as fast as NVIDIA's version at three sizes and over 50 times slower at the largest. On the AMD chip it was over 100 times slower at every size that finished. None of the four was a language model.

**Reliability.** ModelRun served nothing at all from 11 to 15 November and from 5 to 7 December 2026. In December it was the only one with such a gap among the 85 sellers that had traffic around these days (our count). We found no explanation.

## Customer case study

**Inworld, a firm that sells speech for apps, August 2025.** Its engineers [wrote](https://inworld.ai/blog/how-we-made-state-of-the-art-speech-synthesis-scalable-with-modular) that they moved a speech model from vLLM to MAX in less than eight weeks, together with Modular. The first two seconds of sound came "on average ~70% faster". The price could be about 60% lower than otherwise (grade D, because the load is missing).

**Checking the arithmetic.** Only a part can be checked. The first sound came after 0.2 seconds at best. "70% faster" can mean 30% of the time or 1.7 times the speed. So the time before was 0.67 or 0.34 seconds. The number of users and the price before are missing, and the 60% compares with a price that never existed. Known are the chip, one B200, and the version of vLLM.

**What happened afterwards.** The page now tells the story in the past tense. When Inworld opened its own service in October 2026, it named NVIDIA's engine and not Modular. Whether it left is not said.

## Customers

| Evidence level | Who |
|---|---|
| Customer's own words | Inworld, in the past tense |
| Quoted with praise | MiniMax. Its president [says](https://www.modular.com/case-studies/minimax) that Modular serves its model M3 "in production on large scale". Modular speaks of [billions of tokens a minute](https://www.modular.com/blog/modcon-announcements) (company claim, grade D) |
| Joint case with numbers from Modular | [Hippocratic AI](https://www.modular.com/case-studies/hippocratic): slowest 1% of answers about 30% faster. It shares investors with Modular |
| Anonymous | Buyers on OpenRouter: 19.0 trillion tokens in December 2026, 1.8 in November |

![Bar chart of ModelRun's tokens a day on OpenRouter from October to December 2026: under 0.15 trillion until early December, with two gaps at zero, then up to 1.56 trillion.](../../assets/charts/modular-volume.svg)

**Figure 5. Most of its volume on OpenRouter is three weeks old.** Source: OpenRouter, October to December 2026, grade A. Two thirds of December is one model at the second-lowest price of 71 offers.

**A promise that did not last.** In February 2026 Modular bought BentoML, a tool for running models, and its cloud. A founder wrote that ["nothing will change for our customers"](https://forum.modular.com/t/modular-has-acquired-bentoml-ask-us-anything/2706). In October the same person wrote that the cloud is being [phased out](https://forum.modular.com/t/bentoml-oss-status/3569).

## Pricing

GLM-5.3 costs $4.40 for a million written tokens on Modular's site and $1.80 as ModelRun. For an agent's call with DeepSeek V4.1 Flash the gap is 7.1 times (our calculation, `data/calc/modular_own_vs_openrouter.csv`). Prices for reserved machines are not public.

## Revenue

None published. The owner's annual report calls Modular a unit that is too small to be reported on its own. Two databases print estimates without a method. We do not use them.

![Bar chart of four values of one purchase, in billions of dollars: 3.9 on the day of the news, 3.1 at closing, 2.7 two days later, 2.6 in the books.](../../assets/charts/modular-price.svg)

**Figure 6. One purchase, four prices, all of them right.** Source: filings of June to September 2026, grade A, the first by the press. It was paid in shares, and the share price fell.

The sellers got mostly shares. About 4 million of the 18 million went to a few leaders and are tied to four years of work. GV, the first investor, speaks of 27 times its first money (press, grade E).

## Compute

It rents. Its [trust page](https://trust.modular.com/) names Cirrascale, HydraHost and TensorWave for chips, Google for TPUs and AWS as the base. TensorWave rents out AMD chips. Amounts are not public.

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose Modular |
|---|---|---|
| vLLM and SGLang | Free, open source, measured in public, on more kinds of chips | One code for NVIDIA and AMD, small container |
| The chip makers' own software | The last percent on their chip | No tie to one maker of chips in the code |
| [Gimlet Labs](gimlet-labs.md) | Splits one model over several kinds of chips | A language and kernels that the customer can extend |
| Fireworks, Together, Baseten | Known customers, wider service | Lower prices on the marketplace |

**Is it still neutral?** The firm says that it will serve ["hardware that competes directly with Qualcomm"](https://www.modular.com/blog/modcon-announcements). In its documentation it tests regularly on two chips, one of NVIDIA and one of AMD. The first published plug-in for a new chip is for Qualcomm's own accelerators, in December 2026. Google's TPU was done by an outside firm, and that code is promised.

## Advantage test

![Bar chart of nine scores from 0 to 5. Capital, neutrality and talent score 4. Customers score 3. Chips, open source, lock-in and speed score 2. Data scores 1.](../../assets/charts/modular-advantage.svg)

**Figure 7. The people are the asset.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 2 | Low prices in one half-hour at the marketplace, slow where the volume is, no neutral test of the engine |
| Workflow lock-in | 2 | Mojo binds, but most buyers use a standard interface and write none of it |
| Influence over open source | 2 | One open language and its kernels; the engine is not open |
| Access to chips | 2 | Three hosts and Google, all rented |
| Customer relationships | 3 | MiniMax with praise, one customer with numbers of its own, told in the past tense; BentoCloud ends |
| Proprietary workload data | 1 | Three weeks of anonymous traffic and one large lab; no gain shown |
| Talent | 4 | The founder of LLVM and MLIR, the kits under most new compilers |
| Neutrality | 4 | NVIDIA and AMD in use; the owner makes chips |
| Access to capital | 4 | A strong parent pays and decides |

**Could a well-funded rival copy this in 12 months?** The service, yes. The kernels for two makers' chips, largely; the free engines have them. A language with a compiler of this quality, no. But it is open source now, so a rival need not copy it.

**Verdict: unproven.** The claim is that one layer of software can be as fast as each maker's own. After four and a half years no neutral tester has measured that for a language model.

## Bull case, bear case

**Bull.** The kinds of chips multiply, and no maker can write all the software. A shared layer with the best compiler people and a rich owner could become the common one. Qualcomm's chief executive speaks of ["an Android moment"](https://s204.q4cdn.com/645488518/files/doc_events/2026/July/InvestorDay2026_Transcript_Final.pdf).

**Bear.** Other makers of chips may not build on a rival's property. Amazon and Google give away their own bridges. vLLM is everywhere, and AI has begun to write kernels.

**The fact that would settle it:** a result with MAX in a public test such as InferenceX, for one well-known model on two makers' chips. Or a chip maker other than Qualcomm that makes MAX its main path. Neither existed on 31 December 2026.

The nearest semiconductor comparison is a maker of design tools. Rival chip makers all use its programs, because it sells no chips. The comparison breaks on the owner. Since July Modular has belonged to one of them.

## Related pages

- [Compilers](../../part-3-frameworks/layers/3.08-compilers.md), [kernels](../../part-3-frameworks/layers/3.09-kernels.md), [one framework, many chips](../../part-3-frameworks/layers/3.14-one-framework-many-chips.md)
- [The compiler startups](../case-studies/03-compiler-startups.md), [why chip makers buy software companies](../case-studies/04-chip-makers-buy-software.md)

## Sources

- [A] Qualcomm, annual report for the year to 27 September 2026, note 9. <https://s204.q4cdn.com/645488518/files/content_files/QCOM-09-27-26-10-K_Final-v2-IR.pdf>
- [A] OpenRouter, seller ModelRun, read on 31 December 2026. <https://openrouter.ai/provider/modelrun>
- [A] Oak Ridge National Laboratory (2025-09-25). Mojo in science. <https://arxiv.org/abs/2509.21039>
- [B] MAX License, 21 October 2026. <https://www.modular.com/legal/max-license>
- [D] Spheron (2026-05-13). Four engines on one chip. <https://www.spheron.network/blog/modular-max-mojo-gpu-cloud-llm-inference/>
- [D] Modular (2026-08-18). News of its conference. <https://www.modular.com/blog/modcon-announcements>
- [C] Founders' interviews: Latent Space (2023-09-14), <https://www.latent.space/p/modular>; Jane Street (2025-09-03), <https://signalsandthreads.com/why-ml-needs-a-new-programming-language/>
- [D] Inworld (2025-08). <https://inworld.ai/blog/how-we-made-state-of-the-art-speech-synthesis-scalable-with-modular>
