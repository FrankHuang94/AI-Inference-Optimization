# 4.4.1 Chip makers judged by their software: eight short profiles

**Type:** short profiles 4.4.1 · **Checked:** 2026-12-31 · **Question:** how much of today's models really runs on each chip, and who has to do the work? · **Reading time:** 15 minutes

## How to read these profiles

This page covers Groq, Cerebras, SambaNova, Etched, AMD, Tenstorrent, d-Matrix and Huawei. [NVIDIA](../deep-dives/nvidia.md) has its own page. Every profile has the same order: the firm, the offer and its price, the software, outside evidence, trouble, our judgment. The subject is the software. The chips are on page [3.18](../../part-3-frameworks/3.18-hardware.md).

- **One question decides:** a new open model comes out today. Who brings it to this chip? With AMD and Huawei it is the makers of the open engines, together with the firm. With Tenstorrent anybody may try. With the other five it is the firm alone, at d-Matrix together with one partner.
- **Speed places** ("first of 13") are our count of the list of sellers at [Artificial Analysis](https://artificialanalysis.ai/leaderboards/providers) on 31 December 2026, by tokens a second, grade B. Four more tests stand for all token sellers alike in [one table](README.md#the-same-tests-for-all-who-sell-tokens).
- **Two other names:** InferenceX is a public test bench for chips and engines. MLPerf is an audited contest of the industry.
- **"Read" and "written"** in a price mean a million tokens of the question and of the answer. A *kernel* is a small program for one calculation on one chip.
- **"Weights"** are the numbers that make up a model. A customer's "own weights" are a model that it has changed itself.

![Table of eight chip makers with three columns. Who fits a new model: AMD and Huawei with the open engines, Tenstorrent and anybody, the others alone. Place in vLLM or SGLang: AMD and Huawei in the main projects, Tenstorrent an open plug-in, SambaNova a private one, Cerebras for reading only, the rest none found. Outside speed test: AMD, Groq, Cerebras and SambaNova yes, Tenstorrent one press test, Etched and d-Matrix none, Huawei only by a rival.](../../assets/svg/chips-table.svg)

**Figure 1. Only two of the eight have the open engines on their side.** Source: vLLM and SGLang code of December 2026; model lists of the firms, 31 December 2026; `data/calc/outside_tests.csv`.

(Conflict note: Anthropic made the author of this page. AMD, NVIDIA and Google hold shares of Anthropic, and AMD supplies it from 2027. Among the investors that several of these firms share with Anthropic are Fidelity, BlackRock, Altimeter, T. Rowe Price, Sequoia, Jane Street, Temasek, QIA, Coatue and Blackstone. Claude models wrote parts of Huawei's plug-in and of AMD's repairs.)

## Groq

**The firm.** Founded 2016. In December 2025 NVIDIA took a license to its technology for $17.0 billion, [$13.0 billion of it paid at once](https://s201.q4cdn.com/141608511/files/doc_financials/2026/q4/10K-NVDA.pdf), and hired its founder and many engineers. That was no purchase of the firm ([page 4.8](../4.08-deals.md)). What stayed is a cloud with a new chief executive, the third in twelve months. It raised [$1 billion](https://groq.com/newsroom/groq-closes-usd350-million-series-a-building-the-world-s-leading-ai-inference-cloud) in 2026, with NVIDIA among the investors by its own plan and by the press.

**Offer and price.** Open models by the token on its own chip, the LPU. Gpt-oss-120b costs [$0.33 read and $0.71 written](https://console.groq.com/docs/models), after a rise on 1 December. Until then it was $0.15 and $0.60.

**Software.** Compiler, runtime and service are closed. Outsiders cannot run them. Groq fits each model to the chip itself.

![Three bars: 10 models open to everybody, of which 4 write text; 4 models by contract only; 12 models shut since the license.](../../assets/charts/chips-groq.svg)

**Figure 2. Ten models for everybody, four of them write text.** Five of the twelve were shut only for customers without a contract. In the year before the license Groq had shut 22. Source: Groq's list of [models](https://console.groq.com/docs/models) and [deprecations](https://console.groq.com/docs/deprecations), 31 December 2026, our count, grade B.

**Outside evidence.** Fast: first or second in all five lists where it stands. Dear in four of them. On right answers Epoch AI put it 10th, 10th and 13th of 18 in December 2025. In Moonshot's check of November 2025 every order to a tool had the right form, but Groq's choice of the moment to call a tool matched the maker's by only 70 of 100 points with Kimi K2 0905 (the bar was 80, grade C).

**Trouble.** The free plan now allows [100 requests a day](https://console.groq.com/docs/rate-limits) for each model (grade B). A blog remembers [1,000](https://www.grizzlypeaksoftware.com/articles/p/groq-free-tier-in-2027-whats-left-after-a-year-of-cuts-veoij16h) (grade E). Two former engineers with shares are [suing the directors](https://www.cnbc.com/2026/10/05/nvidia-groq-deal-stockholder-lawsuit.html) over the deal. Groq calls the suit "meritless".

**Judgment.** It licensed its recipe, lost its cooks, and plans to buy the finished dish back: racks with NVIDIA's version of its own chip. **To watch in 2027:** the number of models that everybody can buy.

## Cerebras

**The firm.** Founded 2015. It makes a chip as large as a whole wafer. Listed since May 2026. Third quarter 2026: [$210.8 million](https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073366/cbrsannouncesfinancialresu.htm) of sales, $141.9 million of it from the cloud and other services (grade A). OpenAI alone brought [$72.4 million](https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073494/cbrs-20260930.htm). It has also [lent Cerebras](https://techcrunch.com/2026/05/04/openais-cozy-partner-cerebras-is-on-track-for-a-blockbuster-ipo/) about $1 billion and may buy more than 33 million of its shares.

**Offer and price.** Answers by the token, reserved capacity, or machines. Gpt-oss-120b costs $0.35 and $0.75, after $0.25 and $0.69 at the end of 2025, and repeated text gets no discount.

**Software.** Compiler and engine are closed. Where GPUs read for the wafers, vLLM or SGLang does the reading.

![Three bars: 3 models with a public price, 55 sets of weights by contract, 7 models withdrawn from the public shelf in 2026.](../../assets/charts/chips-cerebras.svg)

**Figure 3. Three for everybody, 55 by contract, these three included.** Source: Cerebras, lists of [public](https://inference-docs.cerebras.ai/models/overview) and [dedicated](https://inference-docs.cerebras.ai/dedicated/overview.md) models, 31 December 2026, our count, grade B.

**Outside evidence.** The fastest seller of gpt-oss-120b, first of 13 and first of 12, and the dearest both times. Its answers reached [91.8%](https://artificialanalysis.ai/articles/endpoint-accuracy-index-v1-1) of the reference in October, with an uncertainty from 84.9% to 98.7%. We found no explanation ([case 2.19.10](../../part-2-techniques/case-studies/10-same-model-different-answers.md)). In December 2025 Epoch AI had it 4th of 18 with one model and 11th of 15 with another, 26 points behind, because 39% of the answers were cut off or never came.

**Trouble.** A short seller, a firm that earns when the share falls, wrote in October that a wafer lasts about two years. Cerebras [denies it](https://www.cerebras.ai/blog/what-it-took-to-build-wafer-scale-and-why-it-lasts) and points to a test for ten years. In December a shareholder [sued](https://esgnews.com/cerebras-ipo-lawsuit-chip-lifespan/) on the same ground. Cerebras had raised the life in its books from one to three years [to three to five](https://www.cerebras.ai/blog/what-it-took-to-build-wafer-scale-and-why-it-lasts). No court has ruled. Its [status page](https://status.cerebras.ai/) shows 23 notices of trouble in 2026. A [hole](https://nvd.nist.gov/vuln/detail/CVE-2026-137418) in its free collection of model code became public in November (6.3 of 10 on the older scale, 2.1 on the newer), and Cerebras had not answered the finder (grade B).

**Judgment.** The top speed at the top price, with two customers for 72% of sales. **To watch in 2027:** whether that share falls.

## SambaNova

**The firm.** Founded 2017. It raised [$1 billion at $11 billion](https://sambanova.ai/press/sambanova-completes-first-close-of-1b-financing-at-11b-valuation) in July 2026. No sales figure is public.

**Offer and price.** Air-cooled racks with its serving software, and a small cloud. Gpt-oss-120b costs $0.22 and $0.59 there. All four cloud models are "Preview" and ["should not be used in production"](https://docs.sambanova.ai/docs/en/models/sambacloud-models).

**Software.** The compiler is closed. On top runs vLLM with a private plug-in, `vllm-rdu`, that no public store of packages holds.

![A bar of 34 models in three parts: 11 stable, 8 preview, 15 that end in March 2027. Beside it one model for the new chip SN50.](../../assets/charts/chips-sambanova.svg)

**Figure 4. Thirty-four models on the old chip, one on the new.** Source: SambaNova, [list](https://docs.sambanova.ai/docs/en/sambastack/service-administration/model-deployment/supported-models-and-bundles) of version 3.0.3, 21 December 2026, our count, grade B.

**Outside evidence.** Second to sixth place in five speed lists, always in the dearer half. As the writing half beside NVIDIA chips it did [less than a good NVIDIA rack](../../part-3-frameworks/3.18-hardware.md) for each chip. Epoch AI had it third, first and last of 18.

**Trouble.** On the older chip the newest models serve only 4 to 8 requests at a time. Its status page still lists five models that have been withdrawn.

**Judgment.** Many models wait on one machine and swap fast. That suits a research center better than a mass service. **To watch in 2027:** how many models run on the SN50.

## Etched

**The firm.** Founded 2022. A chip for one kind of model only, the transformer. It raised $300 million in July and [$700 million at $21 billion](https://www.etched.com/progress/from-zero-to-one) in August 2026. "$1B in demand" means signed orders, by its own word.

**Offer and price.** Racks, on request. No price and no list of models.

**Software.** All its own and closed. The only public piece that we found is a [package of 2023](https://pypi.org/project/etched/) with an early compiler.

![Five bars of percent gained by code that OpenAI's models wrote for Etched chips: 14 for reading Kimi K3, 21 for one kernel, then 27, 49 and 116 for DeepSeek-V3.1 with 1, 16 and 256 users.](../../assets/charts/chips-etched.svg)

**Figure 5. With 256 users the new code did more than twice the work of the tuned code.** Source: [OpenAI and Etched](https://openai.com/index/faster-inference-with-etched/), 18 December 2026, own test, grade D. No speed in tokens is given.

**Outside evidence.** None that we found. A job ad of December seeks a person to bring the chip to InferenceX, Artificial Analysis and MLPerf.

**Trouble.** The great speeds that it claimed in 2024 were never shown to outsiders, that we found.

**Judgment.** Its one named customer, the trading firm Jane Street, also led its last round. **To watch in 2027:** the first row in a public benchmark.

## AMD

**The firm.** The one large rival of NVIDIA that sells to everybody. Its data center business took in $8,546 million in the third quarter of 2026, processors included (grade A). Case [3.19.6](../../part-3-frameworks/case-studies/06-rocm-amd.md) tells the history of its software.

**Offer and price.** Chips and racks. The software is free. The MI355X costs [$4.50](https://www.digitalocean.com/pricing/gpu-droplets) an hour at DigitalOcean, as an offer that can be taken back.

**Software.** All open. AMD's code sits in the main projects of vLLM and SGLang. Since July 2026 its agents, called [Hyperloom](https://github.com/AMD-AGI/Hyperloom/blob/c98504e3485e4121b1856f91f6ba83fa6b4cdd68/docs/upstream-results.md), look for lost speed and send repairs. Claude and Codex drive them.

![One bar of 115 changes that AMD's agents sent to vLLM and SGLang: 34 accepted for speed, 28 accepted so that something works at all, 2 other, 11 open, 40 closed without being accepted.](../../assets/charts/chips-amd.svg)

**Figure 6. Nearly half of the accepted repairs only made a model run or answer correctly.** Source: Hyperloom's list and the histories of both engines, 2 December 2026, our count, grade A.

**Outside evidence.** 2,703 of 7,568 runs in InferenceX are on AMD. In 7 of 14 cases with new models AMD's MI355X caught up to nine tenths of the work of NVIDIA's B200, after 15 to 69 days. In the other seven it did not while they were tested. The full comparison is in [case 3.19.6](../../part-3-frameworks/case-studies/06-rocm-amd.md).

**Trouble.** A flaw in the library that links its chips let a neighbor in the network [run code](https://www.amd.com/en/resources/product-security/bulletin/amd-sb-6033.html). It was repaired in July and made public in September 2026. And vLLM installs with one line only for one version of Python. With an older one the program for NVIDIA arrives, and fails.

**Judgment.** The only chip here on which nearly every new open model runs, with code that everybody can read. New models still break there first. **To watch in 2027:** the first public result of the MI455X.

## Tenstorrent

**The firm.** Founded 2016, about 1,000 people. It raised [$1.5 billion at $6.2 billion](https://finance.yahoo.com/technology/ai/articles/tenstorrent-announces-1-5b-series-120000649.html) in October 2026.

**Offer and price.** Cards, workstations from [$9,999](https://www.storagereview.com/news/tenstorrent-quietbox-2-brings-risc-v-ai-inference-to-the-desktop), servers, licenses for the design, and now tokens.

**Software.** Open down to the driver, with an open plug-in for vLLM. Anybody can bring a model. A new kind of model must be written by hand.

![Four steps with the number of language models on each: experimental 16, functional 72, complete 28, top performance 0.](../../assets/charts/chips-tenstorrent.svg)

**Figure 7. By its own marks the open software is halfway for language models.** Functional means at least a tenth of the possible speed, complete at least half of it. For pictures, sound and video 43 of 46 entries are "complete". Source: Tenstorrent, [release list 0.29.0](https://github.com/tenstorrent/tt-inference-server/tree/a75c3561d4a1a005816f35778d85c992800a023a), 30 December 2026, 116 pairs of language model and machine, our count, grade A.

**Outside evidence.** One press test, second hand: before the launch in April 2026 EE Times saw [255 tokens a second](https://www.indexbox.io/blog/tenstorrent-launches-galaxy-blackhole-server-and-cluster/) for one user with DeepSeek R1, on 16 servers of 32 chips each. The firm says "up to 350" (grade E). It is not in InferenceX.

**Trouble.** One of its models, GLM-5.3, was reachable only [94.2%](https://status.tenstorrent.com/) of the last ninety days. Most of the gaps were announced as maintenance. In October 2026 a [hole](https://nvd.nist.gov/vuln/detail/CVE-2026-113743) in its open library became public (6.3 of 10 on the older scale, 2.1 on the newer). A newer version closes it.

**Judgment.** It is the most open of all and grades itself honestly. A surprise: on the marketplace OpenRouter it sold 1.402 trillion tokens in thirty days, more than Groq, Cerebras and SambaNova together. It is cheap there, not fast. Which chips serve three of its five models is not public. **To watch in 2027:** the first language model marked "top performance".

## d-Matrix

**The firm.** Founded 2019, more than 250 people. $450 million raised, the last round at $2 billion in 2025.

**Offer and price.** Cards that do the writing, alone or beside GPUs. No price is public. A demo cloud has a waiting list.

**Software.** Closed, except for one tool. In 2026 it bought [Wallaroo](https://www.unite.ai/d-matrix-buys-wallaroo-to-orchestrate-inference-across-chips/), whose program steers models over mixed chips.

![Bars of tokens a second for one user with gpt-oss-120b, with the number of chips: one OpenAI Jalapeno 832, two H100 with 24 d-Matrix cards of two chips each 543, five GB200 527, eight H100 275.](../../assets/charts/chips-dmatrix.svg)

**Figure 8. Two GPUs and 24 cards, 50 chips in all, for one fast answer.** Source: [d-Matrix](https://www.d-matrix.ai/from-20b-to-120b-heterogeneous-attention-ffn-disaggregation-for-gpt-oss-120b-with-d-matrix-corsair-and-nvidia-h100/), December 2026, own test, grade D; the other three from InferenceX, grade B. The last bar is for each of four users.

**Outside evidence.** None that we found.

**Trouble.** A card has 2 gigabytes of fast memory. For a model of middle size d-Matrix needed 24 of them. It also bent the choice of experts toward those already loaded. It says so: 92.1% of the words stay the same.

**Judgment.** It cuts every layer of a model between two makers' chips over an ordinary network. We know of no earlier example. NVIDIA does the same with a chip of its own. **To watch in 2027:** a first outside result.

## Huawei

**The firm.** Founded 1987, not listed. Sales of 880.9 billion yuan in [2025](https://www.huawei.com/en/news/2026/3/annual-report-2025). Its AI chip Ascend gets no line of its own.

**Offer and price.** Chips, racks, and tokens from its cloud, all with free software.

**Software.** Three paths at once: its own engine MindIE, the plug-in for vLLM, and code inside SGLang. The base layer CANN is public. But its license allows use ["solely for use in systems with Huawei AI Processors"](https://raw.gitcode.com/cann/ops-transformer/raw/master/LICENSE). So it is not open in the usual sense.

![Bars of changes in 2026: the vLLM plug-in 6,971, the framework MindSpore 2,553, the engine MindIE in three parts 2,255, kernels for SGLang 536.](../../assets/charts/chips-huawei.svg)

**Figure 9. The plug-in for a foreign engine gets more work than Huawei's own engine.** Source: main branches on GitHub, January to December 2026, our count, grade A. MindIE's home is another site, so its count may be too low.

**Outside evidence.** None that is neutral. Engineers of JD.com got [1.2 to 1.7 times](https://arxiv.org/abs/2510.14686) MindIE's work from the same chips with their own engine (grade B, old versions). DeepSeek [writes](https://raw.githubusercontent.com/deepseek-ai/DeepInfer/cdd32f0ce5827ccdb817745d961d27c5353ec61e/doc/inference_deployment_qa.md) that at its night price one Ascend 950DT earns $17.6 an hour and one NVIDIA SM100 $47.5 (grade C).

**Trouble.** By [American guidance of May 2025](https://www.bis.gov/media/1575) the use of the Ascend 910B, 910C and 910D may break export rules (grade A). Its list is open and meant for all Chinese chips of this class. The newer 950, which DeepSeek uses, is not named. vLLM's own [test job for Ascend](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/.buildkite/hardware_tests/ascend_npu.yaml) was switched off for a time. On 31 December it ran again, and it may fail without stopping a release.

**Judgment.** We found no other Chinese chip maker inside both open engines with a top lab in production on its chips. The price is a large team (our reading): 863 people wrote in the plug-in within a year, not all of them Huawei's. **To watch in 2027:** whether the plug-in follows vLLM within two versions. At the end of December its stable version was six behind, its test version one.

## Related pages

- [Thirty-five short profiles](README.md) · [NVIDIA](../deep-dives/nvidia.md) · [Gimlet Labs](../deep-dives/gimlet-labs.md)
- [One framework, many chips](../../part-3-frameworks/layers/3.14-one-framework-many-chips.md) · [where the hardware matters](../../part-3-frameworks/3.18-hardware.md) · [ROCm](../../part-3-frameworks/case-studies/06-rocm-amd.md)
- [Why chip makers buy inference software companies](../case-studies/04-chip-makers-buy-software.md)

## Sources

- [A] Cerebras, 10-Q for the third quarter of 2026. <https://www.sec.gov/Archives/edgar/data/0002021728/000162828026073494/cbrs-20260930.htm>
- [A] Tenstorrent, release list of tt-inference-server, 30 December 2026. <https://github.com/tenstorrent/tt-inference-server>
- [B] Epoch AI, sweep of sellers, December 2025. <https://huggingface.co/datasets/xeophon/epoch-benchmark-sweep>
- [B] JD.com (2025-10-16). xLLM. <https://arxiv.org/abs/2510.14686>
- [D] OpenAI and Etched (2026-12-18). <https://openai.com/index/faster-inference-with-etched/>
- Money, purchases and counts: `data/funding.csv`, `data/deals.csv` and `data/calc/profile_facts.csv`, with a link in each row.
