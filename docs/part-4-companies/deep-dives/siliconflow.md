# 4.3.15 SiliconFlow

**Type:** company deep dive 4.3.15 · **Checked:** 2026-12-31 · **Group:** inference cloud, China · **Sources:** its draft prospectus with audited accounts, price pages and release notes, a paper with Huawei, a state institute's test, interviews · **Reading time:** 16 minutes

**Why this company?** We wanted one Chinese provider among the sixteen firms. SiliconFlow is the only one of the five that we compared whose audited accounts could be opened at the end of 2026. The other four are PPIO, Infinigence AI, Novita AI and Approaching.AI. PPIO filed twice for the stock exchange, and both filings have lapsed. For no American seller that lives mainly from the tokens of open models did we find such a document.

## Snapshot

| | |
|---|---|
| What it does | Runs open models for others and sells the answers by the token, whole groups of machines by the month, or its software for the customer's own machines |
| Founded | 29 August 2023, Beijing |
| Latest round | Second part of the B+ round and a Series C, [September 2026](https://www.infoq.cn/article/oP7tDkoaamphFBkDY8uW), no value given (grade D). Last known value: 7.74 billion yuan, about $1.1B, June 2026 (filing) |
| Revenue | 55.3 million yuan in 2025, about $7.7M, recognized and audited (grade A) |
| Chips | All rented |
| Stock exchange | Applied in Hong Kong on 30 June 2026. Not listed on 31 December |
| Verdict | **Temporary advantage.** Runs many kinds of Chinese chips and earns well with installed software. Its cloud, tokens and reserved machines together, cost 2.2 times what it brought in |

(Conflict note: Anthropic made the author of this page. We found no investor, supplier or customer in common. But Anthropic takes sides on this subject. It [does not sell](https://www.anthropic.com/news/updating-restrictions-of-sales-to-unsupported-regions) to companies controlled from China and asks for strong export controls on chips. It has [accused](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks) DeepSeek, Moonshot and MiniMax, whose models SiliconFlow sells, of copying Claude. SiliconFlow offers its models inside Anthropic's Claude Code and compares them with Claude in its advertising.)

Yuan figures are converted at the rate of the day or the average of the year, by the European Central Bank.

## Founding story

Yuan Jinhui left Microsoft's research lab in Beijing and started OneFlow in 2017, an open program for *training* large models. For four years it had no revenue, as Yuan [tells it](https://www.163.com/dy/article/IPT9ADAN0531M1CO.html). Then the team of 40 lived through four employers in one year. In spring 2023 a co-founder of the delivery firm Meituan took it into a new AI lab. In June Meituan bought the lab. In August 35 of the 40 left with Yuan and began again. In June 2026 SiliconFlow agreed to buy its inventions for 44.5 million yuan.

The bet had turned round. Few would train models, and everybody would run them. The first product was software to run models faster. It sold badly, says Yuan, because Chinese customers hardly pay for software alone. So from May 2024 the company sold the computing as well.

## Timeline

![Timeline from February 2017 to December 2026: OneFlow, Meituan's purchase, the new company, the token service, the rush for DeepSeek R1, the paper with Huawei, the filing in Hong Kong, new money from state funds and the news of an attack.](../../assets/svg/siliconflow-timeline.svg)

**Figure 1. The same people started twice. The second company had its first sale in its fourth month.** Source: `data/milestones.csv` and `data/funding.csv`, 2017 to 2026.

## What customers buy

![Four offers: tokens on a shared service, reserved groups of machines by the month, software in the customer's own center, and TokenPlus, a gateway to several sellers.](../../assets/svg/siliconflow-doors.svg)

**Figure 2. The word "token seller" fits a quarter of its revenue of 2025.** Source: [price page](https://www.siliconflow.cn/pricing), December 2026; prospectus, June 2026.

![Bar chart of revenue in 2025: software at the customer's site 26.1 million yuan, reserved machines 15.0, shared tokens 14.3.](../../assets/charts/siliconflow-revenue.svg)

**Figure 3. In 2025 the cloud overtook installed software, 53% of revenue against 47%.** The cloud is tokens and reserved machines together. Source: [prospectus](https://www1.hkexnews.hk/app/sehk/2026/108701/documents/sehk26063002928.pdf), June 2026, grade A.

## Software stack

![Three layers. Private: the engine SiliconLLM and a planner for many kinds of chips. Open source: OneDiff and BizyAir for pictures, no longer cared for. Rented: NVIDIA, Huawei Ascend, Moore Threads and MetaX chips from Alibaba, Huawei and others.](../../assets/svg/siliconflow-stack.svg)

**Figure 4. A closed engine on many kinds of rented chips.** Source: prospectus and company posts, 2024 to 2026.

Yuan calls the engine SiliconLLM written from the ground up. The filing names no open engine as its base.

## Technical approach

| Technique | What it says it does | Its number and what is missing | Grade |
|---|---|---|---|
| [2.8 Prefill and decode split](../../part-2-techniques/cards/2.08-prefill-decode-split.md), [2.9 Expert models](../../part-2-techniques/cards/2.09-moe-serving.md) | With Huawei: DeepSeek R1 on 256 Ascend chips | See Figure 5 | B |
| [2.6 Quantization](../../part-2-techniques/cards/2.06-quantization.md) | Made the 8-bit version for that test | Near DeepSeek's own service in 16 tests | B |
| [3.14 Many chips](../../part-3-frameworks/layers/3.14-one-framework-many-chips.md) | Chips of Moore Threads read, NVIDIA-class chips write | A [test with the chip maker](https://www.siliconflow.cn/news/vztpt9m5ijsupt2k2quotssg): the Chinese chip reads at about half the speed of its rival | C |
| Engine as a whole | "3 to 5 times" the work | No baseline named | D |

![Two bar charts for one Ascend 910C chip that writes answers. 1,943 tokens a second at 20 tokens a second for each user, 974 at 41, 538 at 67. The rent for a million tokens rises from 1.27 to 1.47 yuan to 2.5 to 2.9 and 4.6 to 5.3.](../../assets/charts/siliconflow-ascend.svg)

**Figure 5. A faster answer for the user costs more than three times as much.** Source: [Huawei and ten people of SiliconFlow](https://arxiv.org/abs/2506.12708), June 2025, grade B; rent of late 2026 by [Shanghai Metals Market](https://news.metal.com/newscontent/SRH4GVAADPBL4SYGLU57LR5DIVPPKXBLTLSUOEA-smm-computing-power-news-910c-16-units-quoted-at-52000-per-unit-per-month), grade E; our division.

The paper is a maker's own test. Its headline of 6,688 tokens a second for reading is a projection with a perfect spread of the work. Measured were 5,655. For writing its table has four results for each chip: the Ascend 1,943 tokens a second, NVIDIA's H800 at DeepSeek 1,850 on an average day and 2,325 in DeepSeek's published profile, an H100 with SGLang 2,172. The Ascend wins only when the result is divided by its smaller computing power. Its figure and that of SGLang assume that 70% of the guessed tokens are right.

## The insight behind the company

**"Healthy cost cutting rests on yield, not on subsidy"** ([Yuan](https://www.siliconflow.cn/news/91919bed-fa3d-41d5-b473-1c4ef6afa03e), December 2026, our translation). Yuan compares with refineries, which learned to get more gasoline out of a barrel. Whoever gets more tokens out of the same hour can ask less and still earn.

The books of 2025 show the other half. SiliconFlow gave new users free tokens that cost it 54.2 million yuan of computing. That is almost as much as its whole revenue, and it stands under marketing.

![Stacked bar. Of 159 million yuan of computing bought in 2025, 60 served paying customers, 54 was given away and 45 went into research. Revenue was 55 million.](../../assets/charts/siliconflow-computing.svg)

**Figure 6. It bought computing for 2.9 times its revenue.** Source: prospectus, June 2026, grade A; the sum is ours.

## Contributions to open source

OneDiff and BizyAir make picture models faster and easier to use. OneDiff has had no change since May 2025. The engine is closed. We found no change from its addresses in vLLM, SGLang or Mooncake (our count, December 2026).

## Independent performance evidence

![Grid of a state institute's test in August 2026. DeepSeek V4 Pro: speed 1st of 7, calls that worked 98.3%, 6th of 7. Qwen3.5: 2nd of 3, 96.0%, 3rd. GLM-5.1: 2nd of 4, 99.9%, shared 1st. Kimi K2.6: 5th of 5, 99.9%, shared 3rd.](../../assets/svg/siliconflow-caict.svg)

**Figure 7. Level with the best on one model, last with another.** The first place with DeepSeek V4 Pro is a tie, 64.18 tokens a second against 64.15 at Tencent. For the first word it was 4th of 7, 3rd of 3, 1st of 4 and 4th of 5. Source: [CAICT](https://www.caict.ac.cn/kxyj/qwfb/ztbg/202610/P020261023366841562136.pdf), an institute under China's industry ministry, October 2026, grade A.

In its worst month only 85% of the calls to one Qwen model worked. The filing promises 99.95%.

| Test, the same as for its rivals | SiliconFlow | Grade |
|---|---|---|
| [Artificial Analysis](https://artificialanalysis.ai/leaderboards/providers), 30 December 2026, four models; ranks are our count | Speed: 24th of 29, 21st of 22, 21st of 21, 21st of 22. Cost: **1st of 29**, 18th, 17th, 20th | B |
| [Epoch AI](https://huggingface.co/datasets/xeophon/epoch-benchmark-sweep), December 2025: hard questions, four models, through a marketplace | 6.8 to 20.1 points behind the best seller. Some answers stopped at a length limit | B |
| [Moonshot](https://raw.githubusercontent.com/MoonshotAI/K2-Vendor-Verifier/0bc5061be1a7b5667c2ec71a546a6b1c9ff5af9a/README.md), November 2025: orders to tools in the right form | 99.8% and 99.0%, near the maker | C |
| Broken orders to tools, [.txt](https://providers.dottxt.ai/providers/siliconflow.json), 24 to 31 December 2026 | Thirteen models: from 1st of 4 and 3rd of 9 to 50th of 56, 39th of 40, last of 8 and last of 6. In the last case, a small model, 69% of the orders were broken | B |
| [OpenRouter](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214), half an hour on 31 December 2026, DeepSeek V4.1 Flash | 10th of 71 by price, 70th by speed | B, the price A |
| [Openbenchmarks](https://openbenchmarks.com/inference), September 2026 | Not in it | |

**Reliability.** Its [status page](https://siliconflow.statuspage.io) shows one incident ever, from 2024. Nothing there mentions the attack of December 2026.

## Customer case study

**Haivivi, a maker of talking toys, October 2026.** Its technical head [speaks](https://www.siliconflow.cn/customers/e6bfcef0-0bd5-476d-8619-6aa5a2e20b4f) on SiliconFlow's site (grade C, in Chinese). More than 300,000 toys have been switched on so far, more than 50,000 are used on a normal day. The firm gave SiliconFlow one small job, to sort what a child wants. In its own test the host was faster than the model's maker.

**Checking the arithmetic.** Toys that have been on sale for a year still have about 200 turns of talk a day. 50,000 times 200 are about 10 million turns a day, if the newer toys are used as much. More cannot be checked. The model, the price and the seconds are missing.

**The other lesson.** This customer does not want to run models itself. Chips, tuning and new hardware are "very hard" to handle, says its technical head. Being hosted by SiliconFlow is, for the cost, "a rather final goal" (our translation).

## Customers

| Evidence level | Who |
|---|---|
| In the audited accounts | The five largest brought 45% of revenue in 2025. The first, 13.6%, is an unnamed maker of AI chips. The second, 12.8%, is Huawei. The list does not name it; we matched the sum with the note on related parties |
| Customer's own words | Haivivi |
| Joint case with numbers from the company | Guizhou Mobile, whose parent's fund is an investor; China Orient Asset, the same; the car brand Voyah |
| Counted by the company | 716,012 paying users of the token service in 2025, about 20 yuan each for the year (our division) |

So two makers of chips stood for a quarter of the revenue. Huawei is customer, supplier and shareholder at once. Customers for installed software fell from 28 to 20.

## Pricing

The same version of DeepSeek V4.1 Flash costs four times as much on the Chinese site as on the international one: 8 yuan for a million written tokens by day, or $1.20, against $0.30. At home it asks the [maker's own peak price](https://api-docs.deepseek.com/zh-cn/quick_start/pricing/) from 8:00 to 2:00. DeepSeek itself asks 8 yuan only in office hours and 4 otherwise. On SiliconFlow's gateway [TokenPlus](https://www.tokenplus.cn/model/01a27481-d958-7425-8a5a-9a59b47c94dd/deepseek-deepseek-v4-1-flash-1214) four sellers asked 1.4 to 1.5 yuan at noon on 31 December and twice that two hours later. Alibaba asked 8 both times. For the low price abroad we found no explanation.

A reserved group of machines pays only when it is busy. By the company's [own table](https://www.siliconflow.cn/reserved) it is cheaper than the shared service above a load of about 67% to 79% (our calculation for two models).

## Revenue

![Bar chart of gross margins in 2024 and 2025. Installed software: 92.4% and 82.5%. Tokens and reserved machines: minus 271.6% and minus 119.0%. Whole company: 39.4% and minus 24.0%.](../../assets/charts/siliconflow-margins.svg)

**Figure 8. Software earns, computing loses.** Source: prospectus, June 2026, grade A.

| Million yuan, recognized and audited | 2024 | 2025 |
|---|---|---|
| Revenue | 7.3 | 55.3 |
| Cost of revenue | 4.5 | 68.6 |
| Research | 64.5 | 209.2 |
| Loss for the year | 81.9 | 345.5 |

All figures are grade A. Of the loss of 2025, 158 million yuan are shares for staff and interest on investors' rights. Without them it was 187 million.

**For 2026 the filing gives hints that nobody has audited.** Tokens grew from 163 billion a day in December 2025 to 579 billion in April. In May sales abroad passed $1 million in one month, more than three times those of all 2025. And it expects to reach the exchange's revenue mark for a "commercial company" by the end of the year.

**Its own statements have been higher than its filing.** On 16 June 2026 it [announced](https://finance.eastmoney.com/a/202606163772976661.html) a round of more than 2 billion yuan, and several million dollars a month from abroad (press, grade E). The filing two weeks later shows [1.26 billion](https://finance.sina.com.cn/stock/observe/2026-07-06/doc-inifwmvt8614910.shtml) for that round and the next together, and more than one million dollars. Whether later money was counted in, it has not said.

## Compute

It owns no chips. Five suppliers took 71% of its purchases in 2025, among them Alibaba and Huawei, both shareholders. In June 2026 it signed for computing over 60 months, worth 3,491 million yuan, about $514 million, with a supplier that it does not name.

**One year of that contract is 12.6 times the revenue of 2025** (our division). It is more than all the money that the company has raised so far: about 3.4 billion yuan by its own count, about 2.8 billion by the paper Caixin (grade E).

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose SiliconFlow |
|---|---|---|
| Volcano Engine (ByteDance), Alibaba Cloud, Baidu | Own models, own chips at two of them, one contract | Trains no model of its own; many kinds of chips |
| PPIO | Faster on GLM and Kimi in the state institute's test | Installed software |
| DeepSeek itself | First with new versions | More models |
| Do it yourself with vLLM on Ascend | No license | People who know these chips |

By a study that SiliconFlow paid for, three clouds served 87% of China's token market in 2025. It was fourth with 1.5%.

**The attack.** On 10 December 2026 SiliconFlow [told of an attack](https://api-docs.siliconflow.cn/docs/release-notes/overview) on its Chinese site. The day of the attack is not given. Keys of some customers may have been stolen. The hole was closed on 9 December. It refunds accounts on which strange use is proven, and all older keys end on 1 January 2027. The international site was not touched, it says.

## Advantage test

![Bar chart of nine scores from 0 to 5. Neutrality scores 4. Talent, customer relationships and access to chips score 3. Capital and lock-in score 2. Speed or cost, open source and data score 1.](../../assets/charts/siliconflow-advantage.svg)

**Figure 9. Its best mark is for the chips of others.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 1 | Cheapest of 29 with one model, in the back half with three others; near the end for speed |
| Workflow lock-in | 2 | Installed software at 20 customers; the token service has a standard interface |
| Influence over open source | 1 | Two small tools that nobody has cared for since 2025; nothing for the engines |
| Access to chips | 3 | One contract over five years, all rented |
| Customer relationships | 3 | One customer speaks for itself; two chip makers are the largest |
| Proprietary workload data | 1 | Says that it keeps no requests |
| Talent | 3 | The core of a team that had worked together at OneFlow |
| Neutrality | 4 | NVIDIA and several Chinese chips in use |
| Access to capital | 2 | About $500M raised, and a larger bill already signed |

**Could a well-funded rival copy this in 12 months?** The token service, yes; three clouds are ahead already. Software that runs well on five kinds of Chinese chips would take longer. How much of its work runs on them the filing does not say.

**Verdict: temporary.** What earns money today is installed software. It is almost half of the revenue, but only 26 million yuan and 20 customers. What grows is the cloud, and in 2025 it cost more than twice what it brought. We know this only because SiliconFlow had to publish it. The books of its American rivals are closed, and we do not know how they look.

## Bull case, bear case

**Bull.** China must run its models on its own chips, and few know how. State money and phone companies bring machines and customers. Installed software keeps 82 of every 100 yuan.

**Bear.** Three clouds sell the same tokens and make the models as well. The five-year bill needs a revenue that does not exist yet. The largest customers are chip makers who want their chips to look good.

**The fact that would settle it:** the gross margin of the cloud business in the next filing. Hong Kong demands newer accounts before a hearing.

The nearest semiconductor comparison is a contract packager that works for every chip maker and belongs in part to three of them. Its skill with odd parts is real. The comparison breaks on the bill. A packager signs for its machines when the orders are in. SiliconFlow signed for five years of computing before it had the customers.

## Related pages

- [Moonshot's Mooncake](../../part-2-techniques/case-studies/03-moonshot-mooncake.md) and [one framework, many chips](../../part-3-frameworks/layers/3.14-one-framework-many-chips.md)
- [Huawei's software in short](../profiles/01-chip-makers.md)
- [A price war](../case-studies/05-price-war.md), with the books of a second Chinese seller
- [How the industry formed](../4.00-history.md), on the team's first company

## Sources

- [A] SiliconFlow, draft prospectus (2026-06-30). <https://www1.hkexnews.hk/app/sehk/2026/108701/documents/sehk26063002928.pdf>
- [A] CAICT, test of token services (2026-10-23), in Chinese. <https://www.caict.ac.cn/kxyj/qwfb/ztbg/202610/P020261023366841562136.pdf>
- [B] Zuo and others, DeepSeek on CloudMatrix 384 (2025-06-15). <https://arxiv.org/abs/2506.12708>
- [B] SiliconFlow, release notes and price pages, 31 December 2026. <https://api-docs.siliconflow.cn/docs/release-notes/overview>
- [C] Yuan Jinhui, interview (2024-02-01), in Chinese. <https://www.163.com/dy/article/IPT9ADAN0531M1CO.html>
- [C] Haivivi, interview (2026-10-15), in Chinese. <https://www.siliconflow.cn/customers/e6bfcef0-0bd5-476d-8619-6aa5a2e20b4f>
- [D] InfoQ (2026-09-20). New money, in Chinese. <https://www.infoq.cn/article/oP7tDkoaamphFBkDY8uW>
