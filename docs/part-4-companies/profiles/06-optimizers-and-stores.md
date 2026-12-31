# 4.4.6 Smaller models, faster kernels, shelves for notes: five short profiles

**Type:** short profiles 4.4.6 · **Checked:** 2026-12-31 · **Question:** who makes a living from making models smaller, chips faster, or memory larger? · **Reading time:** 10 minutes

## How to read these profiles

This page covers Unsloth, Multiverse Computing, Wafer, WEKA and VAST Data. The first two shrink models, the third tunes software for chips, the last two sell storage. Each profile has the same order: the firm, the offer and its price, the software, outside evidence, trouble, our judgment.

- **"Bits"** means the size of each number in a model. Fewer bits make a smaller file and a less exact model ([card 2.6](../../part-2-techniques/cards/2.06-quantization.md)).
- **"Read" and "written"** in a price mean a million tokens of the question and of the answer. A *kernel* is a small program for one calculation on one chip.
- **"Notes"** are what a model keeps about a text it has read, its KV cache. A larger shelf for them saves reading the same text again ([card 2.5](../../part-2-techniques/cards/2.05-kv-cache-offloading.md)).
- **One rule for all five:** ask what a gain is compared with. On this page the same product is 1.5 or 76 times better, depending on what it was compared with. None of the six comparisons is with a competing product.

(Conflict note: Anthropic made the author of this page. Lightspeed has invested in Unsloth and [Anthropic](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation), NVIDIA in WEKA, VAST Data and Anthropic, Fidelity in VAST Data and Anthropic. AMD holds shares of Wafer and Anthropic. WEKA's test data are partly recorded from Claude Code. One of the five authors of the study behind Figure 1 is [on leave at Anthropic](../4.09-people-origins.md).)

## Unsloth

**The firm.** Founded 2023 in San Francisco by Daniel and Michael Han. Twelve people, independent. Neither the amount of its funding nor any revenue is public.

**Offer and price.** Free programs to train, shrink and run models on one machine, and ready-made small files of new open models. Paid versions for firms exist on request.

**Software.** All open. Its own part is a method that gives each layer of a model its own number of bits. To run models it leans on [llama.cpp](../../part-3-frameworks/deep-dives/3.07-llama-cpp-local.md). A user picks a file that fits into the memory and presses start.

![Line chart of right answers against file size for one model. From 54.7 to 9.95 gigabytes the score falls from 84.6% to 82.2%. At 8.4 it is 78.0%, at 7.2 70.5%, at 6.7 52.9%, at 6.2 29.0%.](../../assets/charts/small-unsloth.svg)

**Figure 1. A fifth of the size costs little. Then comes the cliff.** Source: [five authors](https://arxiv.org/abs/2609.26333) from NVIDIA and the institute ISTA, September 2026, grade B, one run each with Qwen3.8-27B. They have a method of their own to show.

**Outside evidence.** Figure 1 is the best. Unsloth itself warns against its smallest files for agents.

**Trouble.** Two security holes in 2026, both repaired. In one of them a prepared model could [run a program](https://osv.dev/vulnerability/CVE-2026-93348) on the user's machine.

**Judgment.** The quickest hand between a new open model and a private computer. It has yet to find something to sell. **To watch in 2027:** a price list.

## Multiverse Computing

**The firm.** Founded 2019 in San Sebastián as a maker of quantum software. The Spanish state holds shares. In 2025 it had sales of 11.1 million euros and a loss of about 24 million, by a [press report](https://www.democrata.es/economia/multiverse-dispara-sus-perdidas-hasta-rozar-los-24-millones-en-2025-en-plena-expansion/) of its accounts (grade E). A round of up to $570 million, [announced in July 2026](https://thequantuminsider.com/2026/07/27/multiverse-computing-announces-series-c-fundraising-targeting-up-to-570-million/), is called closed by some papers. We found no notice of the firm that says so.

**Offer and price.** Smaller versions of open models, by the token or as files. Its Quasar 1.2, made from GLM-5.3, costs [$0.33](https://docs.compactif.ai/pricing/) for a million written tokens. The original costs $0.64 in the same shop.

**Software.** The method is closed and called "quantum-inspired". The open files show something more familiar. HyperNova 60B has the same parts as OpenAI's gpt-oss-120b, only fewer: 32 of 36 layers and 80 of 128 experts (our reading of the files). That is [pruning and training again](../../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md).

![Two rows of dots for the share of GLM-5.3's score that Quasar 1.2 keeps. Six tests that the company shows, three of them run by an outsider: 79% to 101%. Eight more outside tests: 51% to 79%.](../../assets/charts/small-multiverse.svg)

**Figure 2. The choice of tests decides.** Source: Multiverse's page and [Artificial Analysis](https://artificialanalysis.ai/models/quasar-1-2-358b), 31 December 2026, grades C and B.

**Outside evidence.** Artificial Analysis ran eleven tests on both models. Quasar keeps 51% to 93% of the original's score, 73% in the middle. The firm shows the three best of them. The loss is largest for agents and for not inventing facts. The company promises less than 5% as a rule. In August 2025 its smaller gpt-oss-120b solved [36.7% of a math test](https://simonwillison.net/2025/Aug/15/inconsistent-performance/) in which the best sellers of the original reached 93.3%. As a seller of the full GLM-5.4 it was the cheapest of 21 and 7th by time. Four authors of the consultancy Sopra Steria found [25.6% less energy](https://arxiv.org/abs/2507.08836) for each token with a smaller Llama (grade B).

**Trouble.** Its own probes wrote 95 notices from October to December 2026, most of them short. Quasar was reachable [98.7%](https://status.compactif.ai/) of the time.

**Judgment.** Half the size at half the price, with a real loss. **To watch in 2027:** a middle above 90% over all outside tests, and the closing of the round.

## Wafer

**The firm.** Founded 2025, San Francisco, 21 people. It began with an agent that rewrites slow code for chips. That product ["did not find traction"](https://www.wing.vc/content/investing-in-wafer), writes one of its investors. So the maker of a tool became a seller of tokens. In September 2026 it raised $40 million at $220 million. The same investor speaks of about $8 million a year (grade D).

**Offer and price.** Sixteen open models by the token, among the cheapest. GLM-5.3 costs [$0.179 read and $1.40 written](https://www.wafer.ai/pricing.md). With GLM-5.3 and two other models text that is already stored costs almost as much as new text. For agents, which send mostly stored text, the price advantage shrinks there. With most of its models stored text costs a fifth or less.

**Software.** SGLang and AMD's own engine, on rented chips. Closed is the agent that searches for the best settings and writes kernels.

![Bar chart of tokens a second from a server of eight chips with GLM-5.2. AMD with first settings 1,461, with another split 1,944, with better kernels from AMD's library 2,626. NVIDIA B200 3,192.](../../assets/charts/small-wafer.svg)

**Figure 3. Eighty percent more on AMD chips, without one kernel of its own.** Source: [Wafer](https://www.wafer.ai/blog/glm52-amd), July 2026, own test, grade C.

Of its four records on AMD chips three needed no new kernel. Wafer says so itself. The gain came from the search for settings.

**Outside evidence.** Cheap and mostly slow: 27th of 29, 16th of 22, 15th of 22 and 6th of 21 by time at Artificial Analysis, 3rd to 9th by cost (30 December 2026, our count, grade B). It has no result in InferenceX. A customer, the learning app [Brilliant](https://www.wafer.ai/cases/brilliant), tells of half the bill and three times the speed of its former seller, because it could stop writing answers in advance (grade C). An outside firm [tested its promise](https://www.wafer.ai/security) to keep no customer data in December, for requests that come through Vercel's gateway: five of six points tested, all met (told by Wafer, grade C).

**Trouble.** In the last forty days of 2026 the service was [reachable](https://status.wafer.ai/) 99.56% of the time.

**Judgment.** It gets much out of cheap machines. AMD's own progress is the nearest copy. **To watch in 2027:** an outside test in which it is fast as well.

## WEKA

**The firm.** Founded 2013, California and Tel Aviv, independent, more than 500 people. $375 million raised, last value $1.6 billion in 2024. Revenue passed [$100 million a year](https://www.weka.io/article/a-strategic-step-forward-for-weka-an-open-letter-from-our-ceo) in 2024, for storage in general (company, grade D).

**Offer and price.** Software that joins the flash drives of many machines into one store. A model's notes can lie there and come back to any chip. The list price on AWS is [$1,000 for each terabyte of flash and year](https://aws.amazon.com/marketplace/pp/prodview-2mfqnh6p4yurs).

**Software.** Closed. The plug-in for the free cache program LMCache now counts as outdated. For tests WEKA gives away [a replay tool](https://www.weka.io/article/meet-weka-kvlab) with recorded sessions of agents.

![Dot chart of published gains of WEKA's shelf, by what it was compared with. Against server memory with real sessions 1.5, against chip memory only 3.7, against server memory made small 4.2, against server memory far too small 10, against reading again 20 and 76.](../../assets/charts/small-weka.svg)

**Figure 4. The same shelf, 1.5 or 76 times better, by what it was compared with.** Some gains are waiting time, others amounts of work. Source: WEKA and partners, 2025 and 2026, own tests, grades C and D.

**Outside evidence.** Since September 2026 there is an official test, [MLPerf Storage 3.0](https://github.com/mlcommons/storage_results_v3.0). It measures how fast a store hands out notes, not what a user gains. A cloud entered a system with WEKA. By the data read a second it was third, fourth and last among the shared stores of eight sellers in the three settings, and it used more space than most (our count, `data/calc/mlperf_storage_kv.csv`, grade A).

**Trouble.** The server maker HPE stopped selling the software of WEKA and of two others in 2026, to push its own ([press](https://www.blocksandfiles.com/file/2025/11/07/hpe-stops-selling-qumulo-scality-and-weka-software/1721655), grade E).

**Judgment.** Useful when the notes do not fit into the server's memory. WEKA says that itself. **To watch in 2027:** the comparison with server memory that it has promised.

## VAST Data

**The firm.** Founded 2016, New York and Israel, about 1,200 people. In April 2026 it was valued at [$30 billion](https://www.cnbc.com/2026/04/22/nvidia-backs-ai-company-vast-data.html). It reports more than $500 million of contracts a year, again for all storage (company, grade D).

**Offer and price.** One system for all data of an AI cloud. Notes of a model are one use of the same license. Prices are not public. New AI clouds can get the software [free for a time](https://www.vastdata.com/press-releases/vast-data-launches-vast-takeoff-global-ai-cloud-provider-initiative).

**Software.** Closed. For notes VAST is the lowest shelf, and free programs above it decide what goes there. Its [guides](https://docs.vastdata.com/develop/docs/inference) cover vLLM, LMCache, Mooncake, SGLang and NVIDIA's Dynamo.

![A field of 1,000 dots, one for each customer. Fourteen are orange, with more than 100 million dollars each, and four of these are large, with more than 1 billion each.](../../assets/charts/small-vast.svg)

**Figure 5. Fourteen of more than 1,000 customers promised over $10 billion in three quarters.** What share of the total that is VAST does not say. Source: [VAST Data](https://www.vastdata.com/press-releases/leading-ai-builders-massive-commitments-vast-powered-infrastructure), November 2026, grade D. The sums include the hardware of partners.

**Outside evidence.** None for notes that we found. It is not among the twelve sellers in the MLPerf test of such notes. Its own and its partners' tests show the first word 2.1 to 127 times sooner. All of them compare with reading the text again or with chip memory only. With the same store the free program on top made the gain 2.5 or 4.9 times.

**Trouble.** On 18 December 2026 a group claimed to hold about 317,000 records from its customer system ([Calcalist](https://www.calcalistech.com/ctechnews/article/ozrcmahci), grade E). Nobody has confirmed it. We found no comment by VAST.

**Judgment.** The store under several large AI clouds. We found no customer that says it keeps a model's notes there. **To watch in 2027:** the papers for a stock-market listing.

## Related pages

- [Thirty-five short profiles](README.md) · [Tensormesh](../deep-dives/tensormesh.md), the firm behind LMCache
- [Quantization](../../part-2-techniques/cards/2.06-quantization.md) · [pruning and distillation](../../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) · [moving the cache out of the chip](../../part-2-techniques/cards/2.05-kv-cache-offloading.md)
- [Same model, different answers](../../part-2-techniques/case-studies/10-same-model-different-answers.md)

## Sources

- [A] MLCommons, results of MLPerf Storage 3.0 (2026-09-01). <https://github.com/mlcommons/storage_results_v3.0>
- [B] Five authors (2026-09-22). Disaggregated quantization, table 5. <https://arxiv.org/abs/2609.26333>
- [B] Artificial Analysis, Quasar 1.2 and GLM-5.3, 31 December 2026. <https://artificialanalysis.ai/models/quasar-1-2-358b>
- [C] Wafer (2026-07-03). GLM-5.2 on AMD chips. <https://www.wafer.ai/blog/glm52-amd>
- [C] Nebius and WEKA (2026-09-24). <https://nebius.com/blog/posts/nebius-weka-shared-kv-cache-benchmark-hgx-b300>
- Money and sales: `data/funding.csv` and `data/revenue.csv`, with a link in each row.
