# 4.3.7 Inferact (vLLM)

**Type:** company deep dive 4.3.7 · **Checked:** 2026-12-31 · **Group:** engine company · **Sources:** company posts, its contract and documentation, vLLM's governance files and git history, a marketplace's public counts · **Reading time:** 14 minutes

## Snapshot

| | |
|---|---|
| What it does | Sells tokens, reserved capacity and an installed serving platform, all built on the free engine vLLM |
| Founded | November 2025, San Francisco (press, grade E); launched in January 2026 |
| Latest round | Seed, $150M at $800M, [January 2026](https://inferact.ai/news/introducing-inferact-building-the-future-of-ai-inference) (grade D). Before or after the new money: not stated |
| Revenue | We found no figure |
| Chips | Rented; suppliers not named |
| Verdict | **Unproven.** One of its founders wrote most of the first version of the engine. We found nobody who says in public that they pay |

(Conflict note: Anthropic made the author of this page. Lightspeed led one of Anthropic's rounds and co-led another. Sequoia and Altimeter were among the leads of its [Series H](https://www.anthropic.com/news/series-h). All three own a part of Inferact. Claude handles about 31% of the tokens of an agent that Inferact uses [in-house](https://inferact.ai/news/agent-v-connecting-people-and-agents-for-autonomous-inference). And 60% of the changes that came from Inferact's addresses to vLLM since July 2026 name Claude as co-author, mostly Claude Opus 5.5.)

This page is about the company. The engine has [its own page](../../part-3-frameworks/deep-dives/3.01-vllm.md) and [its own history](../../part-3-frameworks/case-studies/01-vllm-history.md).

## Founding story

vLLM came out of a laboratory at Berkeley. Four of its makers run the company: Simon Mo as chief executive, Woosuk Kwon as chief technology officer, Kaichao You as chief scientist, and Roger Wang. Kwon is first author of the [paper behind vLLM](../../part-2-techniques/breakthroughs/04-pagedattention.md) and came by way of Google DeepMind and Thinking Machines Lab. Their professors, Ion Stoica and Joseph Gonzalez, signed the launch post. Several of the paper's nine authors work elsewhere. The best known is Zhuohan Li, its other first author, who [works at Meta](https://zhuohan.li/).

**The plan changed within a year.** In January the investor Andreessen Horowitz wrote that the company meant ["working with existing providers, not competing against them"](https://a16z.com/announcement/investing-in-inferact/). In November Inferact began to sell tokens under its own name, beside those providers. It has not explained the change. That it is one is our reading.

## Timeline

![Timeline from June 2023 to December 2026: vLLM published and given to a foundation, the seed round in January 2026, partnerships with Google and AMD, first customers and the start on a marketplace.](../../assets/svg/inferact-timeline.svg)

**Figure 1. The engine was free for two and a half years before the company came.** Source: `data/milestones.csv` and `data/funding.csv`, 2023 to 2026.

## What customers buy

![Four options: model APIs by the token, reserved capacity, the platform in the customer's own cloud, and engineers who join the customer's team. Only the first has a public price.](../../assets/svg/inferact-doors.svg)

**Figure 2. Only one of four prices is public.** Source: [Inferact's price page](https://inferact.ai/pricing) and [documentation](https://docs.inferact.ai/index.md), December 2026.

## Software stack

![Three layers. Private: control layer, engine components installed at customers, AI agents. Open source: vLLM, kernels for TPU and AMD, guessers. Rented: GPUs and TPUs.](../../assets/svg/inferact-stack.svg)

**Figure 3. A free engine at the core, a licensed platform around it.** Source: Inferact's contract and posts, November and December 2026.

The [contract](https://inferact.ai/msa) of 3 November 2026 lists "inference engine components" among the software that is installed at a customer. It forbids customers to decompile it and to publish performance results. It does not say in which form the engine comes, or how it differs from the free one. Open-source parts keep their own licenses. The chief executive [writes](https://inferact.ai/news/building-autonomous-inference-system) of one deployment that open source and production ran "on one branch".

## Technical approach

| Technique | What it says it does | Its own number | Grade |
|---|---|---|---|
| [2.1 Kernels](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | One program for a whole writing step on Google's TPU | [Over 700 tokens a second](https://inferact.ai/news/tpu-megakernels) for one user of Kimi K3 on 16 TPU chips, against 452 on 16 GB200. That needs six guessed words in a row to be right, the top of the usual range of 3 to 6. Without guessing 1.4 to 2 times | C |
| [2.3 Prefix caching](../../part-2-techniques/cards/2.03-prefix-caching.md) | Plans where saved text lies | On [one TPU setup](https://inferact.ai/news/scaling-kimi-k3-1-pro-agentic-serving-on-tpu) 75% of the prompt's tokens lay with the chips that wrote the answer, before 31% (Kimi K3.1 Pro) | C |
| [2.10 Parallelism](../../part-2-techniques/cards/2.10-parallelism-rack-scale.md) | Splits a model by layers to read prompts | See below | C |
| [2.16 AI-written software](../../part-2-techniques/cards/2.16-ai-written-inference.md) | Agents search for better settings | First word 2.8 times sooner on very long prompts, after a day | D |

Inferact publishes more detail than most. Its [post on splitting by layers](https://inferact.ai/news/pipeline-parallelism-in-agentic-era) states its own limits:

![Line chart of three layouts at seven limits for the first word. The new layout loses at 1 second, wins from 1.5 to 2.5 seconds, by 17% and 23% at 2 seconds, and ties without a limit. The points at 3 and 5 seconds are pale, because the makers leave them out.](../../assets/charts/inferact-pipeline.svg)

**Figure 4. The new layout wins in the middle, loses with impatient users and ties at full load.** Source: Inferact, November 2026, grade C.

## The insight behind the company

**Run the traffic, learn from it, and give the engine changes away.** In Mo's words, "Every performance improvement we find [goes upstream](https://inferact.ai/news/building-autonomous-inference-system) to vLLM." Inferact sells the running, not the program. The same essay admits the weak point. The loop is "still narrow", because Inferact sees only its own servers and what others choose to share.

**Why not sell support?** Our reading: it pays little. On AWS Red Hat's Linux for AI, with its version of vLLM inside, costs [$0.40 an hour](https://aws.amazon.com/marketplace/pp/prodview-vc3qboqpcobr6) on a server with eight H100. That is $0.05 for each chip, 1% to 2% of the chip's rent. By the year its engine alone costs about $0.29, its full platform by the hour $0.74 ([page 4.3.13](red-hat.md)).

## Contributions to open source

![Bar chart of who may accept changes into vLLM, by employer: Inferact 16, Red Hat 12, NVIDIA 7, AMD 6, Meta 4, IBM 3, Intel 3, DaoCloud 2, others 9. Of eleven lead seats Inferact has five and Red Hat four.](../../assets/charts/inferact-seats.svg)

**Figure 5. A quarter of the seats, and three of the five that decide a dispute.** Source: vLLM's list of committers, December 2026; `data/calc/maintainers_by_employer.csv`.

Above the eleven leads the [project's rules](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/governance/process.md) name five *lead maintainers*. They decide where the others cannot agree, and they adopt changes to the rules. Three of the five run Inferact. One works at Meta and one at Red Hat.

The name vLLM is a [registered trademark](https://lfprojects.org/policies/trademark-policy/) of a foundation, not of Inferact. The project's rules say that seats belong to people and not to companies. Red Hat and its owner IBM together have 15 seats against Inferact's 16.

**How much of the code does it write?** From July to December 2026, 5% of vLLM's changes came from its addresses, 525 of 10,563. With the private addresses of its staff it is 15% to 20%. A robot with an address of Inferact makes it look like far more:

![Bar chart by week. The share of vLLM changes that name the account vllm-agent rises from zero before mid-October 2026 to 57% in December. A dashed line marks 14 October.](../../assets/charts/inferact-agent.svg)

**Figure 6. This robot brings other people's proposed changes up to date. It hardly writes any.** Source: git history of vLLM, December 2026, our count; [change 61592](https://github.com/vllm-project/vllm/commit/d36158f91).

## Independent performance evidence

- **Answers.** Moonshot tests who serves its Kimi models correctly. On Kimi K3.1 Pro, Inferact is [within two points of the maker, or above it](https://github.com/MoonshotAI/Kimi-Vendor-Verifier), on all five tests, like nearly all of the eleven outside sellers (grade C). The two are [partners](https://inferact.ai/news/moonshot-partnership): Inferact helped to prepare the model before its release. So this is a check by the maker and no outside test.
- **Tool calls.** [.txt](https://providers.dottxt.ai/providers/inferact-vllm.json) counted broken tool calls on a marketplace from 23 to 29 December 2026. With eight models Inferact ranged from first place to 55th of 56 (grade B; .txt sells a cure for broken calls).
- **Speed.** One reading only. On 31 December 2026 its fast version of DeepSeek V4.1 Flash was the fastest of 71 offers on [OpenRouter](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214), 791 tokens a second, and the dearest (grade B, the price A). The free engine's results on [InferenceX](../../part-3-frameworks/layers/3.14-one-framework-many-chips.md) are public, and it submitted them itself.

## Customer case study

**MiniMax, a Chinese maker of models, October 2026.** Inferact says that it has carried part of the traffic of MiniMax M3.1 Flash [since its launch](https://inferact.ai/news/minimax-partnership), beside MiniMax's own machines. Before the switch it copied all live requests to the new model as a rehearsal.

**Checking the arithmetic.** The first word came after 0.8 seconds in place of 1.5, [for half of all requests](https://inferact.ai/news/building-autonomous-inference-system). That is 47% less. But the 1.5 seconds were Inferact's own first version, before it split reading from writing. So the number shows progress, not a lead over anybody. The post gives neither the number of chips nor tokens, share, price or length of the contract.

**The other lesson.** For a maker of open models the first day matters most. The best customer of an engine company may be the lab that needs a second pair of hands on that day.

## Customers

| Evidence level | Who |
|---|---|
| Customer's own words | [Prime Intellect](https://www.primeintellect.ai/blog/prime-inference): "developed in close partnership" with Inferact and NVIDIA. It does not say that it pays |
| Case with numbers, told by Inferact alone | MiniMax |
| Joint release | [Tencent](https://inferact.ai/news/tencent-partnership): Inferact runs its model Hy4 in production |
| Quoted by name on its site | MiniMax, Prime Intellect, Moonshot, Alibaba's Qwen team, Applied Compute, AMD |

We found nobody who says in public that they pay Inferact. Users of the free engine are not customers.

## Pricing

Its own list mostly repeats the maker's prices. On the marketplace OpenRouter the same company asks other prices, in both directions. A fast version of DeepSeek V4.1 Flash 1214 cost $3.65 for a million output tokens. That is ten times what its own list asks for the standard version, and the highest of 72 offers. Kimi K3 cost less than on its list.

## Revenue

We found **no figure**, not even from the press. What can be counted is the marketplace:

![Line chart of tokens a day of one new model at eight sellers, 14 to 30 December 2026. Inferact reaches 2.6 trillion on 17 December and falls to almost nothing by 26 December. On its best day Together sold 4.8 and Morph 4.2 trillion.](../../assets/charts/inferact-market.svg)

**Figure 7. Quick with a new model, and gone again.** Source: [OpenRouter](https://openrouter.ai/provider/inferact-vllm), December 2026, grade A for the counts; `data/calc/flash1214_daily.csv`.

On 14 December 2026 DeepSeek published a new model. Six of the eight sellers that we looked at, the maker and Inferact among them, sold it by the next day, all eight by the day after. On Inferact's best day, the 17th, Together and Morph sold more. Two days later 88% of its volume was gone, and by the 26th nearly all. Why is not known. On 30 December it sold only a fast version there, at the highest price of all. Over all models it went from 2.8 trillion tokens a day to 0.05.

## Compute

Inferact rents GPUs, runs AMD chips for customers and uses Google's TPUs. In November 2026 it claimed to serve [over 7 trillion tokens a day](https://inferact.ai/news/7-trillion-tokens-a-day) (grade D), on "thousands of GPUs". At the best speed that it reports, 1.4 million tokens a minute for each GB300, about 3,500 chips would be enough (our arithmetic). We found no way to check the claim from outside.

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose Inferact |
|---|---|---|
| The free engine | No price, no contract, readable code | Somebody else runs it |
| Red Hat | Support for a few cents an hour; a large company behind it | Many of the people who lead the engine |
| [RadixArk](radixark.md) | The engine SGLang, and training | vLLM, and a public price |
| [Baseten](baseten.md), [Fireworks](fireworks-ai.md) | Years of practice as a host | Prepares some models before their release; TPU as well |

**A conflict built into the business.** Many companies that use vLLM also sell tokens. They now depend on a project in which a competitor holds five of eleven lead seats and three of the five deciding ones. One of its job ads says so in its way. It asks for experience where partners, customers and ["potential competitors frequently overlapped"](https://jobs.ashbyhq.com/inferact/3b56b255-cf92-48a1-970b-9aee61564231).

## Advantage test

![Bar chart of nine scores from 0 to 5. Neutrality, talent and influence over open source score 4. The other six score 2.](../../assets/charts/inferact-advantage.svg)

**Figure 8. Strong around the engine, weak around the money.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 2 | Fastest and dearest of 71 with one model on a marketplace. Good results of the free engine are open to every rival |
| Workflow lock-in | 2 | An installed platform behind a standard interface |
| Influence over open source | 4 | Three of the five deciding seats in vLLM, without owning the name |
| Access to chips | 2 | Rents; three chip makers help |
| Customer relationships | 2 | Two labs announce with it that it runs production for them. The only numbers are its own, and nobody says that it pays |
| Proprietary workload data | 2 | Finds changes to the engine on real traffic; may not train on it |
| Talent | 4 | The founder who wrote most of the first version of vLLM, and five of its eleven leads |
| Neutrality | 4 | NVIDIA, AMD and Google chips in use |
| Access to capital | 2 | One round of $150M |

**Could a well-funded rival copy this in 12 months?** The service, yes. The position in the project, no. But the position does not bring money by itself.

**Verdict: unproven.** The company is a year old, and its main claim, that knowing the engine best earns a living, has no outside evidence yet.

## Bull case, bear case

**Bull.** Every lab that releases an open model needs it to run well on day one, on any chip. Few can do that sooner than the people who write the engine. Its users are the sales channel.

**Bear.** What makes serving faster is given away. What remains is racks, contracts and support, and richer companies do that. The marketplace showed how fast volume leaves.

**The fact that would settle it:** a customer who names Inferact, a volume and a price in public. We found none so far.

The nearest semiconductor comparison is SiFive, founded by the inventors of the free instruction set RISC-V. The standard belongs to a foundation, and the company sells designs built on it. The comparison breaks on copying. A chip design is paid for with each chip. An engine can be copied at no cost.

## Related pages

- [vLLM](../../part-3-frameworks/deep-dives/3.01-vllm.md) and [its history](../../part-3-frameworks/case-studies/01-vllm-history.md)
- [One framework, many chips](../../part-3-frameworks/layers/3.14-one-framework-many-chips.md), with the plug-in for TPU
- [RadixArk](radixark.md), the same question for SGLang
- [Hugging Face's TGI](../../part-3-frameworks/case-studies/03-tgi-maintenance.md), an engine whose owner found no business in it

## Sources

- [D] Inferact (2026-01-22). Launch. <https://inferact.ai/news/introducing-inferact-building-the-future-of-ai-inference>
- [B] Inferact, master contract (2026-11-03), documentation and prices, opened 2026-12-30. <https://inferact.ai/msa>
- [C] Simon Mo (2026-11-18). <https://inferact.ai/news/building-autonomous-inference-system>
- [C] Andreessen Horowitz (January 2026). <https://a16z.com/announcement/investing-in-inferact/>
- [A] vLLM, governance files and git history, 2026-12-30. <https://docs.vllm.ai/en/latest/governance/committers/>
- [A] OpenRouter, provider page, opened 2026-12-30. <https://openrouter.ai/provider/inferact-vllm>
- [B] .txt, reliability of providers, 23 to 29 December 2026. <https://providers.dottxt.ai/providers/inferact-vllm.json>
- [C] Moonshot AI, Kimi Vendor Verifier, opened 2026-12-30. <https://github.com/MoonshotAI/Kimi-Vendor-Verifier>
- [E] 36Kr (2026-01-23), relaying Bloomberg. <https://eu.36kr.com/en/p/3651294559003015>
