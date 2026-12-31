# SiliconFlow

**Type:** company deep dive 4.3.15 · **Checked:** 2026-12-31 · **Group:** inference cloud, China · **Sources:** its draft prospectus with audited accounts, price pages and release notes, a paper with Huawei, a state institute's test, interviews · **Reading time:** 10 minutes

**Why this company?** The plan asks for one Chinese provider, chosen on evidence. SiliconFlow is the only one of the five that we compared whose audited accounts can be opened today. The other four are PPIO, Infinigence AI, Novita AI and Approaching.AI. PPIO filed twice for the stock exchange, and both filings have lapsed. For no American seller of tokens is there such a document.

## Snapshot

| | |
|---|---|
| What it does | Runs open models for others and sells the answers by the token, whole groups of machines by the month, or its software for the customer's own machines |
| Founded | 29 August 2023, Beijing |
| Latest round | Second part of the B+ round and a Series C, [September 2026](https://www.infoq.cn/article/oP7tDkoaamphFBkDY8uW), no value given (grade D). Last known value: 7.74 billion yuan, about $1.1B, June 2026 (filing) |
| Revenue | 55.3 million yuan in 2025, about $7.7M, recognized and audited (grade A) |
| Chips | All rented |
| Stock exchange | Applied in Hong Kong on 30 June 2026. Not listed on 31 December |
| Verdict | **Temporary advantage.** Runs many kinds of Chinese chips and earns well with installed software. Its token business cost twice what it brought in |

(Conflict note: Anthropic made the author of this page. We found no investor, supplier or customer in common. SiliconFlow offers its models inside Anthropic's Claude Code and compares them with Claude in its advertising.)

Yuan figures are converted at the rate of the day or the average of the year, by the European Central Bank.

## Founding story

Yuan Jinhui left Microsoft's research lab in Beijing and started OneFlow in 2017, an open program for *training* large models. For four years it had no revenue, as Yuan [tells it](https://www.163.com/dy/article/IPT9ADAN0531M1CO.html). Then the team of 40 lived through four employers in one year. In spring 2023 a co-founder of the delivery firm Meituan took it into a new AI lab. The founder fell ill, and in June Meituan bought the lab. In August 35 of the 40 left with Yuan and began again. The prospectus adds a detail: the old company was in Yuan's hands again by then or soon after. In June 2026 SiliconFlow agreed to buy its inventions for 44.5 million yuan.

The bet had turned round. Few would train models, and everybody would run them. The first product was software to run models faster. It sold badly, says Yuan, because Chinese customers hardly pay for software alone. So from May 2024 the company sold the computing as well.

## Timeline

![Timeline from February 2017 to December 2026: OneFlow, Meituan's purchase, the new company, the token service, the rush for DeepSeek R1, the paper with Huawei, the filing in Hong Kong, new money from state funds and an attack.](../../assets/svg/siliconflow-timeline.svg)

**Figure 1. The second company of the same people is already older than its market.** Source: `data/milestones.csv` and `data/funding.csv`, 2017 to 2026.

## What customers buy

![Four offers: tokens on a shared service, reserved groups of machines by the month, software in the customer's own center, and TokenPlus, a gateway to several sellers.](../../assets/svg/siliconflow-doors.svg)

**Figure 2. The word "token seller" fits a quarter of its revenue of 2025.** Source: [price page](https://www.siliconflow.cn/pricing), December 2026; prospectus, June 2026.

![Bar chart of revenue in 2025: software at the customer's site 26.1 million yuan, reserved machines 15.0, shared tokens 14.3.](../../assets/charts/siliconflow-revenue.svg)

**Figure 3. In 2025 the largest part was still installed software.** Source: [prospectus](https://www1.hkexnews.hk/app/sehk/2026/108701/documents/sehk26063002928.pdf), June 2026, grade A.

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

![Line chart for one Ascend 910C chip that writes answers. 1,943 tokens a second at 20 tokens a second for each user, 974 at 41, 538 at 67. The rent for a million tokens rises from about 1.4 to 2.7 and 5 yuan.](../../assets/charts/siliconflow-ascend.svg)

**Figure 5. A faster answer for the user costs more than three times as much.** Source: [Huawei and ten people of SiliconFlow](https://arxiv.org/abs/2506.12708), June 2025, grade B; rent of late 2026 by [Shanghai Metals Market](https://news.metal.com/newscontent/SRH4GVAADPBL4SYGLU57LR5DIVPPKXBLTLSUOEA-smm-computing-power-news-910c-16-units-quoted-at-52000-per-unit-per-month), grade E; our division.

The paper is a maker's own test. Its headline of 6,688 tokens a second for reading is a projection with a perfect spread of the work. Measured were 5,655. For each chip the Ascend writes about as fast as NVIDIA's H800 at DeepSeek, 1,943 against 1,850. It wins only when the result is divided by its smaller computing power.

## The insight behind the company

**"Healthy price cuts rest on yield, not on subsidy"** ([Yuan](https://www.siliconflow.cn/news/91919bed-fa3d-41d5-b473-1c4ef6afa03e), December 2026, in Chinese). The word is the one that chip factories use for the share of good chips. Whoever gets more tokens out of the same hour can ask less and still earn.

The books of 2025 show the other half. SiliconFlow gave away computing for 54.2 million yuan to people who never paid. That is almost as much as its whole revenue, and it stands under marketing.

![Stacked bar. Of 159 million yuan of computing bought in 2025, 60 served paying customers, 54 was given away and 45 went into research. Revenue was 55 million.](../../assets/charts/siliconflow-computing.svg)

**Figure 6. It bought computing for 2.9 times its revenue.** Source: prospectus, June 2026, grade A; the sum is ours.

## Contributions to open source

OneDiff and BizyAir make picture models faster and easier to use. OneDiff has had no change since May 2025. The engine is closed. We found no change from its addresses in vLLM, SGLang or Mooncake (our count, December 2026).

## Independent performance evidence

![Grid of a state institute's test in August 2026. DeepSeek V4 Pro: speed 1st of 7, calls that worked 98.3%, 6th of 7. Qwen3.5: 2nd of 3, 96.0%, 3rd. GLM-5.1: 2nd of 4, 99.9%, shared 1st. Kimi K2.6: 5th of 5, 99.9%, shared 3rd.](../../assets/svg/siliconflow-caict.svg)

**Figure 7. First with one model, last with another.** Source: [CAICT](https://www.caict.ac.cn/kxyj/qwfb/ztbg/202610/P020261023366841562136.pdf), an institute under China's industry ministry, October 2026, grade A.

In its worst month only 85% of the calls to one Qwen model worked. The filing promises 99.95%.

| Test, the same as for its rivals | SiliconFlow | Grade |
|---|---|---|
| [Artificial Analysis](https://artificialanalysis.ai/leaderboards/providers), 30 December 2026, four models; ranks are our count | Speed: 24th of 29, 21st of 22, 21st of 21, 21st of 22. Cost: **1st of 29**, 18th, 17th, 20th | B |
| [Epoch AI](https://huggingface.co/datasets/xeophon/epoch-benchmark-sweep), December 2025: hard questions, four models, through a marketplace | 6.8 to 20.1 points behind the best seller. Some answers stopped at a length limit | B |
| [Moonshot](https://raw.githubusercontent.com/MoonshotAI/K2-Vendor-Verifier/main/README.md), November 2025: orders to tools in the right form | 99.8% and 99.0%, near the maker | C |
| [Openbenchmarks](https://openbenchmarks.com/inference), September 2026 | Not in it | |

**Reliability.** Its [status page](https://siliconflow.statuspage.io) shows one incident ever, from 2024. Nothing there mentions the attack of December 2026.

## Customer case study

**Haivivi, a maker of talking toys, October 2026.** Its technical head [speaks](https://www.siliconflow.cn/customers/e6bfcef0-0bd5-476d-8619-6aa5a2e20b4f) on SiliconFlow's site (grade C, in Chinese). More than 300,000 toys are in use, 50,000 of them on a normal day. A child cried because the toy answered too slowly. The firm gave SiliconFlow one small job, to sort what a child wants. In its own test the host was faster than the model's maker.

**Checking the arithmetic.** Toys that have been on sale for a year still have about 200 turns of talk a day. 50,000 times 200 are 10 million turns a day at most. More cannot be checked. The model, the price and the seconds are missing.

**The other lesson.** Running its own models is this customer's stated goal. The host is a station on the way.

## Customers

| Evidence level | Who |
|---|---|
| In the audited accounts | The five largest brought 45% of revenue in 2025. The first, 13.6%, is an unnamed maker of AI chips. The second, 12.8%, is Huawei |
| Customer's own words | Haivivi |
| Joint case with numbers from the company | Guizhou Mobile, whose parent's fund is an investor; China Orient Asset, the same; the car brand Voyah |
| Counted by the company | 716,012 paying users of the token service in 2025, about 20 yuan each for the year (our division) |

So two makers of chips stood for a quarter of the revenue. Huawei is customer, supplier and shareholder at once. Customers for installed software fell from 28 to 20.

## Pricing

The same version of DeepSeek V4.1 Flash costs four times as much on the Chinese site as on the international one: 8 yuan for a million written tokens by day, or $1.20, against $0.30. We found no explanation. On its own gateway TokenPlus other sellers ask a third of its Chinese list price.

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

All figures are grade A. For 2026 there is only a growth of tokens: 163 billion a day in December 2025, 579 billion in April 2026. A press release of June spoke of "trillions" a day over the past year. The filing two weeks later did not.

## Compute

It owns no chips. Five suppliers took 71% of its purchases in 2025, among them Alibaba and Huawei, both shareholders. In June 2026 it signed for computing over 60 months, worth 3,491 million yuan, about $514 million, with a supplier that it does not name.

**One year of that contract is 12.6 times the revenue of 2025** (our division). It is also more than all the money that the company has raised so far, about 3.4 billion yuan.

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose SiliconFlow |
|---|---|---|
| Volcano Engine (ByteDance), Alibaba Cloud, Baidu | Own models, own chips at two of them, one contract | Trains no model of its own; many kinds of chips |
| PPIO | Faster on GLM and Kimi in the state institute's test | Installed software |
| DeepSeek itself | First with new versions | More models |
| Do it yourself with vLLM on Ascend | No license | People who know these chips |

By a study that SiliconFlow paid for, three clouds serve 87% of China's token market. It is fourth with 1.5%.

**The attack.** On 9 December 2026 its Chinese site was attacked, and keys of customers were at risk. [All older keys](https://api-docs.siliconflow.cn/docs/release-notes/overview) stop working on 1 January 2027. The international site was not touched, it says.

## Advantage test

![Bar chart of nine scores from 0 to 5. Neutrality scores 4. Talent, customer relationships and access to chips score 3. Capital, lock-in and cost score 2. Open source and data score 1.](../../assets/charts/siliconflow-advantage.svg)

**Figure 9. Its best mark is for the chips of others.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 2 | Cheapest of 29 with one model; near the end for speed |
| Workflow lock-in | 2 | Installed software at 20 customers; the token service has a standard interface |
| Influence over open source | 1 | Two small tools without care; nothing for the engines |
| Access to chips | 3 | One contract over five years, all rented |
| Customer relationships | 3 | One customer speaks for itself; two chip makers are the largest |
| Proprietary workload data | 1 | Says that it keeps no requests |
| Talent | 3 | A team that has stayed together since 2017 |
| Neutrality | 4 | NVIDIA and several Chinese chips in use |
| Access to capital | 2 | About $500M raised, and a larger bill already signed |

**Could a well-funded rival copy this in 12 months?** The token service, yes; three clouds are ahead already. Software that runs well on six kinds of Chinese chips would take longer.

**Verdict: temporary.** What earns money today is installed software, and that part is small. What grows is the token business, and in 2025 it cost more than twice what it brought. We know this only because SiliconFlow had to publish it. The books of its American rivals are closed, and we do not know how they look.

## Bull case, bear case

**Bull.** China must run its models on its own chips, and few know how. State money and phone companies bring machines and customers. Installed software keeps 82 of every 100 yuan.

**Bear.** Three clouds sell the same tokens and make the models as well. The five-year bill needs a revenue that does not exist yet. The largest customers are chip makers who want their chips to look good.

**The fact that would settle it:** the gross margin of the cloud business in the next filing. Hong Kong demands newer accounts before a hearing.

The nearest semiconductor comparison is a contract packager that works for every chip maker and belongs in part to two of them. Its skill with odd parts is real. The comparison breaks on the bill. A packager signs for its machines when the orders are in. SiliconFlow signed for five years of computing before it had the customers.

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
