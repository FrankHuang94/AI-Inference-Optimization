# Inferact (vLLM)

**Type:** company deep dive 4.3.7 · **Checked:** 2026-12-30 · **Group:** engine company · **Sources:** company posts, its contract and documentation, vLLM's governance files and git history, a marketplace's public counts · **Reading time:** 10 minutes

## Snapshot

| | |
|---|---|
| What it does | Sells tokens, reserved capacity and an installed serving platform, all built on the free engine vLLM |
| Founded | November 2025, San Francisco (press, grade E); launched in January 2026 |
| Latest round | Seed, $150M at $800M, [January 2026](https://inferact.ai/news/introducing-inferact-building-the-future-of-ai-inference) (grade D). Before or after the new money: not stated |
| Revenue | We found no figure |
| Chips | Rented; suppliers not named |
| Verdict | **Unproven.** It knows the engine better than anybody. Nobody says in public that they pay for it |

(Conflict note: Anthropic made the author of this page. Lightspeed led one of Anthropic's rounds and co-led another. Sequoia and Altimeter were among the leads of its [Series H](https://www.anthropic.com/news/series-h). All three own a part of Inferact. Claude handles about 31% of the tokens of an agent that Inferact uses [in-house](https://inferact.ai/news/agent-v-connecting-people-and-agents-for-autonomous-inference).)

This page is about the company. The engine has [its own page](../../part-3-frameworks/deep-dives/3.01-vllm.md) and [its own history](../../part-3-frameworks/case-studies/01-vllm-history.md).

## Founding story

vLLM came out of a laboratory at Berkeley. Four of its makers run the company: Simon Mo as chief executive, Woosuk Kwon as chief technology officer, Kaichao You as chief scientist, and Roger Wang. Kwon is first author of the [paper behind vLLM](../../part-2-techniques/breakthroughs/04-pagedattention.md) and came by way of Google DeepMind and Thinking Machines Lab. Their professors, Ion Stoica and Joseph Gonzalez, signed the launch post. One name is missing. Zhuohan Li, the paper's other first author, [works at Meta](https://zhuohan.li/).

**The plan changed within a year.** In January the investor Andreessen Horowitz wrote that the company meant ["working with existing providers, not competing against them"](https://a16z.com/announcement/investing-in-inferact/). In November Inferact began to sell tokens under its own name, beside those providers. It has not explained the change. That it is one is our reading.

## Timeline

![Timeline from June 2023 to December 2026: vLLM published and given to a foundation, the seed round in January 2026, partnerships with Google and AMD, first customers and the start on a marketplace.](../../assets/svg/inferact-timeline.svg)

**Figure 1. The engine was free for two and a half years before the company came.** Source: `data/milestones.csv` and `data/funding.csv`, 2023 to 2026.

## What customers buy

![Four options: model APIs by the token, reserved capacity, the platform in the customer's own cloud, and engineers who join the customer's team. Only the first has a public price.](../../assets/svg/inferact-doors.svg)

**Figure 2. Only one of four prices is public.** Source: [Inferact's price page](https://inferact.ai/pricing) and [documentation](https://docs.inferact.ai/index.md), December 2026.

## Software stack

![Three layers. Private: control layer, engine components as a binary, AI agents. Open source: vLLM, kernels for TPU and AMD, guessers. Rented: GPUs and TPUs.](../../assets/svg/inferact-stack.svg)

**Figure 3. The free engine and the sold engine are not the same package.** Source: Inferact's contract and posts, November and December 2026.

The [contract](https://inferact.ai/msa) of 3 November 2026 says that customers receive the engine components as a binary, that is, without readable source. It also forbids them to publish performance results. What the paid engine can do that the free one cannot is not spelled out.

## Technical approach

| Technique | What it says it does | Its own number | Grade |
|---|---|---|---|
| [2.1 Kernels](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | One program for a whole writing step on Google's TPU | [Over 700 tokens a second](https://inferact.ai/news/tpu-megakernels) for one user of Kimi K3, against 452 on a GB200 | C |
| [2.3 Prefix caching](../../part-2-techniques/cards/2.03-prefix-caching.md) | Plans where saved text lies | Found on the right machine in 75% of cases, before 31% | C |
| [2.10 Parallelism](../../part-2-techniques/cards/2.10-parallelism-rack-scale.md) | Splits a model by layers to read prompts | See below | C |
| [2.16 AI-written software](../../part-2-techniques/cards/2.16-ai-written-inference.md) | Agents search for better settings | First word 2.8 times sooner on very long prompts, after a day | D |

Inferact publishes more detail than most. That lets a reader check the headline of its [post on splitting by layers](https://inferact.ai/news/pipeline-parallelism-in-agentic-era):

![Line chart of three layouts at seven limits for the first word. The new layout loses at 1 second, wins from 1.5 to 5 seconds, by 17% and 23% at 2 seconds, and ties without a limit.](../../assets/charts/inferact-pipeline.svg)

**Figure 4. The new layout wins in the middle, loses with impatient users and ties at full load.** Source: Inferact, November 2026, grade C.

## The insight behind the company

**Run the traffic, learn from it, and give the engine changes away.** In Mo's words, "Every performance improvement we find [goes upstream](https://inferact.ai/news/building-autonomous-inference-system) to vLLM." Inferact sells the running, not the program. The same essay admits the weak point. The loop is "still narrow", because Inferact sees only the servers that it runs itself.

**Why not sell support?** Because it pays little. Red Hat's version of vLLM costs [$0.40 an hour](https://aws.amazon.com/marketplace/pp/prodview-vc3qboqpcobr6) on a server with eight H100. That is $0.05 for each chip, about 1% of the chip's rent.

## Contributions to open source

![Bar chart of who may merge code into vLLM, by employer: Inferact 16, Red Hat 12, NVIDIA 7, AMD 6, Meta 4, IBM 3, Intel 3, DaoCloud 2, others 9. Of eleven lead seats Inferact has five and Red Hat four.](../../assets/charts/inferact-seats.svg)

**Figure 5. The strongest voice, not the only one.** Source: vLLM's list of committers, December 2026; `data/calc/maintainers_by_employer.csv`.

The name vLLM is a [registered trademark](https://lfprojects.org/policies/trademark-policy/) of a foundation, not of Inferact. The project's rules say that seats belong to people and not to companies. Red Hat and its owner IBM together have 15 seats against Inferact's 16.

**How much of the code does it write?** From July to December 2026, 6% of vLLM's changes came from its addresses. With the private addresses of its staff it is 15% to 20%. One tempting number is wrong:

![Bar chart by week. The share of vLLM changes that name the account vllm-agent rises from zero before mid-October 2026 to 57% in December. A dashed line marks 14 October.](../../assets/charts/inferact-agent.svg)

**Figure 6. This robot updates proposals. It hardly writes any.** Source: git history of vLLM, December 2026, our count; [change 61592](https://github.com/vllm-project/vllm/commit/d36158f91).

## Independent performance evidence

- **Answers.** Moonshot tests who serves its Kimi models correctly. On Kimi K3.1 Pro, Inferact's scores [match the maker's own](https://github.com/MoonshotAI/Kimi-Vendor-Verifier), and so do those of the ten other sellers (grade C).
- **Tool calls.** [.txt](https://providers.dottxt.ai/providers/inferact-vllm.json) counted broken tool calls on a marketplace from 23 to 29 December 2026. With eight models Inferact ranged from first place to 55th of 56 (grade B; .txt sells a cure for broken calls).
- **Speed.** We found no outside test of its service. Its results on [InferenceX](../../part-3-frameworks/layers/3.14-one-framework-many-chips.md) are public, and it submitted them itself.

## Customer case study

**MiniMax, a Chinese maker of models, October 2026.** Inferact says that it has carried part of the traffic of MiniMax M3.1 Flash [since its launch](https://inferact.ai/news/minimax-partnership), beside MiniMax's own machines. Before the switch it copied all live requests to the new model as a rehearsal.

**Checking the arithmetic.** The first word came after 0.8 seconds in place of 1.5, [for half of all requests](https://inferact.ai/news/building-autonomous-inference-system). That is 47% less. But the 1.5 seconds were Inferact's own first version, before it split reading from writing. So the number shows progress, not a lead over anybody. The post gives neither the number of chips nor tokens, share, price or length of the contract.

**The other lesson.** For a maker of open models the first day matters most. The best customer of an engine company may be the lab that needs a second pair of hands on that day.

## Customers

| Evidence level | Who |
|---|---|
| Customer's own words | [Prime Intellect](https://www.primeintellect.ai/blog/prime-inference): "developed in close partnership" with Inferact and NVIDIA. It does not say that it pays |
| Joint case with numbers | MiniMax |
| Joint release | [Tencent](https://inferact.ai/news/tencent-partnership): Inferact runs its model Hy4 in production |
| Quoted by name on its site | Applied Compute, AMD |

We found nobody who says in public that they pay Inferact. Users of the free engine are not customers.

## Pricing

Its own list mostly repeats the maker's prices. On the marketplace OpenRouter the same company asks other prices, in both directions. A fast version of DeepSeek V4.1 Flash 1214 cost $3.65 for a million output tokens. That is ten times its own list price and the highest of 71 offers. Kimi K3 cost less than on its list.

## Revenue

We found **no figure**, not even from the press. What can be counted is the marketplace:

![Bar chart of tokens a day from 13 November to 30 December 2026. Below 0.2 trillion until 14 December, 2.8 trillion on 17 December, 0.05 trillion on 30 December.](../../assets/charts/inferact-market.svg)

**Figure 7. First with a new model, then alone no longer.** Source: [OpenRouter](https://openrouter.ai/provider/inferact-vllm), December 2026, grade A for the counts.

Inferact was ready on the first day of a new DeepSeek model and sold trillions of tokens. Two weeks later 98% of that volume was gone. Why it fell is not known. Our reading: rivals were ready, too, and cheaper.

## Compute

Inferact rents GPUs by NVIDIA and AMD and uses Google's TPUs. In November 2026 it claimed to serve [over 7 trillion tokens a day](https://inferact.ai/news/7-trillion-tokens-a-day) (grade D). At the best speed that it reports, that would keep about 3,500 GB300 chips busy (our arithmetic). Nobody outside can check the claim.

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose Inferact |
|---|---|---|
| The free engine | No price, no contract, readable code | Somebody else runs it |
| Red Hat | Support for a few cents an hour; a large company behind it | The people who wrote the engine |
| [RadixArk](radixark.md) | The engine SGLang, and training | vLLM, and a public price |
| [Baseten](baseten.md), [Fireworks](fireworks-ai.md) | Years of practice as a host | New models on day one, on TPU as well |

**A conflict built into the business.** Many companies that use vLLM also sell tokens. They now depend on a project in which a competitor holds five of eleven lead seats. One of its job ads says so in its way. It asks for experience where partners, customers and ["potential competitors frequently overlapped"](https://jobs.ashbyhq.com/inferact/3b56b255-cf92-48a1-970b-9aee61564231).

## Advantage test

![Bar chart of nine scores from 0 to 5. Neutrality, talent and influence over open source score 4. Customer relationships score 3. The other five score 2.](../../assets/charts/inferact-advantage.svg)

**Figure 8. Strong around the engine, weak around the money.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 2 | Top results on TPU; changes go to everybody |
| Workflow lock-in | 2 | An installed platform behind a standard interface |
| Influence over open source | 4 | Leads vLLM, without owning the name |
| Access to chips | 2 | Rents; three chip makers help |
| Customer relationships | 3 | Two labs let it run production; no payer speaks |
| Proprietary workload data | 2 | Sees real traffic; may not train on it |
| Talent | 4 | Most of the people who made vLLM |
| Neutrality | 4 | NVIDIA, AMD and Google chips in use |
| Access to capital | 2 | One round of $150M |

**Could a well-funded rival copy this in 12 months?** The service, yes. The position in the project, no. But the position does not bring money by itself.

**Verdict: unproven.** The company is a year old, and its main claim, that knowing the engine best earns a living, has no outside evidence yet.

## Bull case, bear case

**Bull.** Every lab that releases an open model needs it to run well on day one, on any chip. Nobody can do that sooner than the people who write the engine. Its users are the sales channel.

**Bear.** What makes serving faster is given away. What remains is racks, contracts and support, and richer companies do that. The marketplace showed how fast volume leaves.

**The fact that would settle it:** a customer who names Inferact, a volume and a price in public. None has so far.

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
- [A] vLLM, governance files and git history, 2026-12-30. <https://github.com/vllm-project/vllm/blob/main/docs/governance/committers.md>
- [A] OpenRouter, provider page, opened 2026-12-30. <https://openrouter.ai/provider/inferact-vllm>
- [B] .txt, reliability of providers, 23 to 29 December 2026. <https://providers.dottxt.ai/providers/inferact-vllm.json>
- [C] Moonshot AI, Kimi Vendor Verifier, opened 2026-12-30. <https://github.com/MoonshotAI/Kimi-Vendor-Verifier>
- [E] 36Kr (2026-01-23), relaying Bloomberg. <https://eu.36kr.com/en/p/3651294559003015>
