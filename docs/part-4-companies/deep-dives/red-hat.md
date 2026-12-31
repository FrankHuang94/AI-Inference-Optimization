# 4.3.13 Red Hat

**Type:** company deep dive 4.3.13 · **Checked:** 2026-12-31 · **Group:** paid care for free engines · **Sources:** IBM's reports, life-cycle rules, price lists of resellers and clouds, Red Hat's own security database, code histories, MLPerf tables, company posts · **Reading time:** 13 minutes

## Snapshot

| | |
|---|---|
| What it does | Sells care for free programs: a tested, slowly changing version of the engine vLLM and of llm-d, which spreads requests over many machines. Repairs and somebody to call come with it |
| Founded | 1993. The inference business came with Neural Magic (2018, from MIT), bought in January 2025 |
| Owner | IBM, since 2019, for [$34 billion](https://www.redhat.com/en/about/press-releases/ibm-closes-landmark-acquisition-red-hat-34-billion-defines-open-hybrid-cloud-future) |
| Revenue | No figure for AI. All of Red Hat: [$7,327 million](https://www.ibm.com/downloads/documents/us-en/15db52348fc203a4) in 2025 (recognized, grade A) |
| Chips | The customer's |
| Verdict | **Temporary advantage.** A copyable product, sold by a trusted name. The engine is the free one. What it sells is time |

(Conflict note: Anthropic made the author of this page. IBM, Red Hat's owner, has been a [partner of Anthropic](https://newsroom.ibm.com/2025-10-07-2025-ibm-and-anthropic-partner-to-advance-enterprise-software-development-with-proven-security-and-governance) since October 2025. NVIDIA, the rival in the prices and tests below, has [invested in Anthropic](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation). Red Hat's engineers buy Claude, and 40% of their changes to vLLM since July 2026 name Claude as co-author.)

## Founding story

Nir Shavit, a professor at MIT, was mapping the brain of a mouse and could not program GPUs. An ordinary processor had to do. His lesson was that ["a CPU can do what a GPU does"](https://www.technologyreview.com/2020/06/18/1003989/ai-deep-learning-startup-neural-magic-uses-cpu-not-gpu/), if one programs it well. From this grew Neural Magic, with a closed engine that skipped the zeros in thinned-out models.

ChatGPT ended that plan. Large language models needed GPUs. "It was tough", chief executive Brian Stevens [says](https://www.redhat.com/en/technically-speaking/scaling-AI-inference). The firm had 42 people and no experience with NVIDIA's chips. It bet on vLLM, which was then two months old. For eight months of 2024 it tried to sell a closed version of it ([package](https://pypi.org/project/nm-vllm/)). Then Red Hat bought the firm. The price was never published. Stevens had been Red Hat's chief of technology before.

**Why Red Hat bought:** two of its products already ran on vLLM. Our reading: it bought the people on whom its own product depended.

## Timeline

![Timeline from 2018 to December 2026: Neural Magic starts, a closed engine for processors that could be loaded free, a closed vLLM, sale to Red Hat, the inference server and llm-d, a break-in at the consulting arm, a package with NVIDIA, llm-d to a foundation, tokens on IBM Cloud, malicious code in public packages, 18 months of support, version 3.6.](../../assets/svg/redhat-timeline.svg)

**Figure 1. From a closed engine for processors to care for an open one.** Source: `data/milestones.csv` and `data/deals.csv`, 2018 to 2026.

## What customers buy

![Four offers: the engine by the chip and year, Linux with the engine by the hour, the full platform by the server, tokens on IBM Cloud.](../../assets/svg/redhat-doors.svg)

**Figure 2. By the chip, by the server or by the token.** Source: Red Hat, [guide of July 2026](https://www.redhat.com/en/resources/ai-subscription-guide-detail); CDW, AWS Marketplace and IBM Cloud, December 2026.

## Software stack

![Four layers: platform (OpenShift AI, gateway), fleet (llm-d, and KServe, which starts and changes models), engine (vLLM, LLM Compressor for fewer bits, Speculators for guessers), base (Red Hat Linux). Red Hat's own layers are open. The programs of NVIDIA and AMD in the base are partly closed.](../../assets/svg/redhat-stack.svg)

**Figure 3. We found nothing closed in Red Hat's own layers.** Source: documentation, code and packages, December 2026. We compared only the files in Python, not the compiled ones.

**We checked the word "open".** Red Hat's build of vLLM can be downloaded without a login. We compared the check sums of all its Python files with the free version of the same number. In four versions 97% to 99% were identical (`data/calc/redhat_build_diff.csv`). In version 3.6 it is [97.3% of 2,772 files](https://packages.redhat.com/api/pypi/public-rhai/rhoai/3.6/cuda13.0-ubi9/simple/vllm/). There most of the added lines also stand in a later free version, so they were taken over early.

## Technical approach

| Technique | What it does | Its number and what is missing | Grade |
|---|---|---|---|
| [2.3 Prefix caching](../../part-2-techniques/cards/2.03-prefix-caching.md) | Its own service for its engineers | [96%](https://www.redhat.com/en/blog/serving-trillions-tokens-week-red-hat-ai) of the text read came from the cache in one week. After one restart the slowest tenth waited 18 seconds instead of 1.4 | D |
| [2.5 Moving the cache](../../part-2-techniques/cards/2.05-kv-cache-offloading.md) | A server keeps 20 million tokens in ordinary memory, 2.75 million on the chips | Same post, engine version missing | D |
| [2.6 Quantization](../../part-2-techniques/cards/2.06-quantization.md) | 838 ready models with tests | Only 1.1% of downloads are models with zeros, the idea of 2018 | A |

**One sentence to read with care.** IBM's chief executive said that llm-d runs large models ["at 5 to 10 times lower cost"](https://www.fool.com/earnings/call-transcripts/2026/10/21/ibm-ibm-q3-2026-earnings-call-transcript/). He named no yardstick. In a [post by IBM Research](https://research.ibm.com/blog/running-open-models-on-h100-gpus-with-llmd) of September 2026 it was the price of bought tokens, not another engine.

## The insight behind the company

**One layer over all chips, as Linux was one layer over all computers.** That is the message. What Red Hat really sells is time (our reading).

![Bars for how long one version is cared for: free vLLM 14 days, Red Hat 7 months for a normal and 18 months for a chosen version, NVIDIA 9 months.](../../assets/charts/redhat-time.svg)

**Figure 4. A free version lives two weeks. A bank cannot change its engine that often.** Source: [Red Hat's rules](https://access.redhat.com/support/policy/updates/rhaii), [NVIDIA's](https://docs.nvidia.com/ai-enterprise/lifecycle/latest/application-software.html) and release dates of vLLM in 2026 (middle, our count).

The price of calm is age. At the first sale of eight versions the vLLM inside was 25 to 67 days old (`data/calc/redhat_lag.csv`). On 31 December 2026 its normal line held vLLM 0.31.0 and its fast line 0.33.0, while the free one stood at 0.36.0.

**And calm is not the same as safe.** Red Hat rates 52 security holes in vLLM's own code as important or critical (`data/calc/vllm_holes_redhat.csv`). For 42 of them there is a repaired version. Holes in the other programs of the same package are not counted.

![Dots for 42 security holes: days from the publication of a hole to Red Hat's first repaired version, from 3 to 111, 40 in the middle.](../../assets/charts/redhat-repairs.svg)

**Figure 5. Half of the repairs took 40 days or more.** Source: Red Hat's [security database](https://access.redhat.com/hydra/rest/securitydata/cve.json?package=vllm&per_page=1000) (the link shows the newest entries only) and container catalog, August 2025 to December 2026, our count, grade A.

The free project usually had the repair in a new version before the hole was made public. For the ten repaired holes that let a stranger run programs, the middle was 23 days.

## Contributions to open source

It holds 12 of 62 seats in vLLM, 4 of 11 leads, and one of the five seats that decide a dispute. It also has one of three leads of llm-d. It writes about half of the changes to LLM Compressor and KServe.

![Lines for the share of changes to vLLM by person: Red Hat from 18.5% in the first half of 2025 to 5.3% in the second half of 2026, Inferact from 10.6% to 16.2%, AMD from 3.2% to 15.1%.](../../assets/charts/redhat-share.svg)

**Figure 6. Its people made the most changes to vLLM until June 2026. Since then it is fourth.** Source: history of vLLM, January 2025 to December 2026, all changes of a person whose last company address is the firm's, our count, grade A.

Its developer page still calls Red Hat the ["largest corporate contributor"](https://developers.redhat.com/articles/2026/10/14/vllm-vs-sglang-choosing-the-right-inference-engine-for-your-workload). By our count of changes that was true until the summer. By people it was true only in the first half of 2025. One known engineer, Nick Hill, went to [Inferact](inferact.md).

## Independent performance evidence

**Of the product as sold we found none.** Red Hat enters vLLM in the public contest MLPerf, where rivals check the results. In the first of the two rounds it was a version that we did not find in any product. In the second it was vLLM 0.24.0, as in product 3.5.

![Dots for four comparisons with NVIDIA's engine on the same card in MLPerf: 1.08 and 0.82 on the B200, 1.20 and 1.01 on the GB200.](../../assets/charts/redhat-duels.svg)

**Figure 7. Ahead when all questions lie ready, behind or level when people wait.** Source: MLPerf Inference [6.0](https://raw.githubusercontent.com/mlcommons/inference_results_v6.0/main/summary_results.json) and [6.1](https://raw.githubusercontent.com/mlcommons/inference_results_v6.1/6623c6c8bac460c46a8768ac261bc0889c9c7f13/summary.csv), 2026, gpt-oss-120b, for each chip, our division, grade A. The number formats differ. Four more pairs with other models lie between 0.99 and 1.02, all against vLLM or an unnamed engine.

Its [own post](https://www.redhat.com/en/blog/red-hat-ai-tops-mlperf-inference-v60-vllm-qwen3-vl-whisper-and-gpt-oss-120b) prints the test behind the 0.82 as "a strong result" and does not say that a rival did 22% more. The [product page](https://www.redhat.com/en/products/ai/inference) still promises "24x higher throughput compared to competitors". The footnote leads to vLLM's first post of June 2023.

## Customer case study

**Ziraat Teknoloji, the computer firm of a Turkish bank.** Its manager [says](https://www.redhat.com/en/about/press-releases/red-hat-brings-autonomous-ai-agents-under-enterprise-control-red-hat-ai-36) in Red Hat's release that it went "from 300 million to over 7 billion daily tokens" on its own premises, with "1.5x faster inference". 1,200 developers and analysts use it. The bank has 25 million users a day (grade D).

- 7,000 / 300 = 23 times more.
- 7 billion / 1,200 = 5.8 million tokens for each person and day, if all of them come from these people. The text does not say so.
- 7 billion / 86,400 seconds = 81,000 tokens a second, spread over the whole day.

**Is 5.8 million plausible?** Only if coding agents send the same text again and again (our reading). At Red Hat itself 96% of the text came from the cache. Missing are the models, the chips, the share of the cache, the yardstick of the 1.5 and the bill.

## Customers

| Evidence level | Who |
|---|---|
| Customer's own words | Ziraat Teknoloji, Airbus Helicopters, Turkish Airlines, ARSAT of Argentina, all in Red Hat's own material |
| Users of the free llm-d, not customers | Cohere, DigitalOcean, JetBrains, Mistral |

Nobody that we found names the inference product, its price or its chips.

## Pricing

Red Hat prints no price. Resellers and clouds do.

![Prices for care of one chip and hour. By the hour: Red Hat Linux with the engine 0.05 dollars, its full platform 0.74, NVIDIA 1.00. By the year: Red Hat's engine 0.29, NVIDIA 0.51.](../../assets/charts/redhat-price.svg)

**Figure 8. Cheaper than NVIDIA: 1.8 times by the year, 1.3 to 20 times by the hour, for different packages.** Source: AWS Marketplace, [CDW](https://www.cdw.com/product/red-hat-ai-inference-server-premium-subscription-1-year-1-physical-vi/8441002) and [NVIDIA's list](https://docs.nvidia.com/ai-enterprise/planning-resource/licensing-guide/pricing/), December 2026, our division, `data/calc/support_prices.csv`.

On Amazon's machine with eight H100, at $6.88 for each chip and hour, this care costs 1% to 11% on top. The list also steers the buyer. By the prices of a [Japanese reseller](https://redhat.sios.jp/price_list) care for eight chips costs 3.2 million yen a year on Red Hat's Linux, 8.9 million on its Kubernetes, and 6.0 million as the full package with everything inside (`data/calc/redhat_server_of_8.csv`, December 2026, grade A). So whoever wants Kubernetes ends up with the full package. On IBM Cloud the same software sells tokens: gpt-oss-120b for $0.10 read and $0.45 written.

## Revenue

| Statement, all of Red Hat | Type | Said by | Grade |
|---|---|---|---|
| $5,827M, $6,490M, $7,327M in 2023, 2024 and 2025 | Recognized | IBM's annual report | A |
| $2,086M in the third quarter of 2026 | Recognized | [IBM's quarterly report](https://www.sec.gov/Archives/edgar/data/0000051143/000005114326000095/ibm-20260930.htm) | A |

For AI there is no figure, no number of customers and no number of staff.

## Compute

Customers bring the chips. The promise is "any model on any accelerator". The [catalog](https://catalog.redhat.com/api/containers/v1/repositories?filter=repository=regex=.*rhaii.*) is more careful: on sale for NVIDIA, AMD, ordinary processors and IBM's chips. Google's, Intel's and Amazon's chips are previews, and Amazon's build holds a vLLM of February 2026 (`data/calc/redhat_chips.csv`).

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose Red Hat |
|---|---|---|
| The free projects | Everything, and newer | Somebody to call, and a version that stands still |
| [NVIDIA](nvidia.md) | The same vLLM 0.31.0, frozen for nine months | Other makers' chips, a lower price |
| [Inferact](inferact.md) | The people who lead the engine | Linux, platform and contract from one hand |

**Trouble.** The trusted name has had two break-ins. In September 2025 strangers [copied data](https://www.redhat.com/en/blog/security-update-incident-related-red-hat-consulting-gitlab-instance) from a server of its consulting arm that held papers of customers' projects. Red Hat told the public on 2 October. Nissan later said that data of [about 21,000 of its customers](https://www.theregister.com/2025/12/23/21k_nissan_customers_data_stolen/) were among it (press, grade E). In May 2026 attackers used a developer's account to put [malicious code](https://access.redhat.com/security/vulnerabilities/RHSB-2026-006) into public packages for its web console. None was part of a product, says Red Hat.

Its platform OpenShift AI had holes of 9.9 out of 10 as well: [one in September 2025](https://access.redhat.com/security/cve/CVE-2025-10725) and [two in December 2026](https://access.redhat.com/security/cve/CVE-2026-134857). With them any user with a login could have become master of the machines.

## Advantage test

![Bar chart of nine scores from 0 to 5. Capital and neutrality score 4. Influence over open source, customers and talent score 3. Lock-in scores 2. Data, chips and speed score 1.](../../assets/charts/red-hat-advantage.svg)

**Figure 9. Trust, money and a voice in open source, but no lead in speed.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 1 | Level with NVIDIA's engine, and older than the free one |
| Workflow lock-in | 2 | 18 months of calm, tied to its platform; no code must be rewritten to leave |
| Influence over open source | 3 | Many seats, one of five votes, a shrinking share |
| Access to chips | 1 | Only the customer's chips |
| Customer relationships | 3 | Large firms speak in Red Hat's own material; one gives numbers |
| Proprietary workload data | 1 | Only its own engineers |
| Talent | 3 | Four leads of vLLM; one well-known loss |
| Neutrality | 4 | Four kinds of chips on sale, three as previews |
| Access to capital | 4 | IBM pays and decides |

**Could a well-funded rival copy this in 12 months?** NVIDIA already sells the same care for the same version. The trust of banks and airlines takes longer.

**Verdict: temporary advantage.** A copyable product, sold by a trusted name. It needs no lead in speed. It needs customers who fear change more than they fear old software.

## Bull case, bear case

**Bull.** Linux again. Whoever may not send data out needs an engine that stands still, somebody who repairs it and a name on the contract.

**Bear.** Nobody has to pay. The engine is the free one, its lead developers can leave, and the repairs come weeks after the free ones.

**The fact that would settle it:** IBM prints a yearly figure for Red Hat's AI, as it does for OpenShift. Or vLLM itself starts to care for old versions. Then the main thing that Red Hat sells would be free.

The nearest semiconductor comparison is a chip for cars: frozen, tested and promised for years, while phones get the new ones. The comparison breaks because a chip in the field cannot be repaired. This can.

## Related pages

- [vLLM](../../part-3-frameworks/deep-dives/3.01-vllm.md) · [llm-d and KServe](../../part-3-frameworks/deep-dives/3.05-llm-d.md)
- [Inferact](inferact.md) · [vLLM with Inferact, and SGLang with RadixArk](../comparisons/03-inferact-radixark.md)
- [Turning an open-source engine into a company](../case-studies/02-open-source-to-company.md)

## Sources

- [A] IBM, annual report for 2025. <https://www.ibm.com/downloads/documents/us-en/15db52348fc203a4>
- [A] Red Hat, security data for vLLM, 31 December 2026. <https://access.redhat.com/hydra/rest/securitydata/cve.json?package=vllm&per_page=1000>
- [A] MLCommons, MLPerf Inference 6.0 and 6.1. <https://github.com/mlcommons/inference_results_v6.1>
- [C] Red Hat, bulletins on the break-ins (2025-10-02 and 2026-06-01). <https://www.redhat.com/en/blog/security-update-incident-related-red-hat-consulting-gitlab-instance>, <https://access.redhat.com/security/vulnerabilities/RHSB-2026-006>
- [B] Red Hat, life cycle of its inference product. <https://access.redhat.com/support/policy/updates/rhaii>
- [C] MIT Technology Review (2020-06-18). Neural Magic. <https://www.technologyreview.com/2020/06/18/1003989/ai-deep-learning-startup-neural-magic-uses-cpu-not-gpu/>
- [D] Red Hat (2026-12-22). Its own service. <https://www.redhat.com/en/blog/serving-trillions-tokens-week-red-hat-ai>
