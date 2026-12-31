# 2.18.10 Serving giant expert models across many machines

**Type:** breakthrough story 2.18.10 · **Checked:** 2026-12-30 · **Mechanism:** [card 2.9](../cards/2.09-moe-serving.md) · **Reading time:** 9 minutes

> **In one sentence:** in early 2025 DeepSeek showed that a very large model gets *cheaper* to run when it is spread over more machines, if enough users share it.

## The problem before

An *expert model* is cut into blocks, and each *token*, a piece of a word, uses only a few of them. DeepSeek V3 has 256 such experts in most layers and uses 8 for each token. That saves arithmetic.

It creates another cost. In every step the chip must fetch the experts from memory. If 32 tokens share a step, each expert gets **one token** on average. That is like opening 256 heavy books to read one line in each.

Everyone knew the trick for ordinary models: serve more users at once. But a single server soon runs out of room, because the experts fill its memory.

## Who solved it

There is no single inventor. A Google team around **Noam Shazeer** described the trouble in [January 2017](https://arxiv.org/abs/1701.06538) and gave the cure for *training*: let many machines pool their tokens. **Samyam Rajbhandari** and the DeepSpeed team at Microsoft brought it to *serving* in [January 2022](https://arxiv.org/abs/2201.05596).

**DeepSeek**, a lab in Hangzhou, made it work in public. Its open transfer library names nine authors, Chenggang Zhao first. We cannot say that it was the first to do so. Neither Google nor OpenAI has told how it serves its own expert models.

## The insight

![Before: one server and 32 tokens in a step, one token for each expert. After: many servers act as one and 8,192 tokens share a step, so each expert gets about 256.](../../assets/svg/experts-before-after.svg)

**Figure 1. Do not fit the model to the server. Let all users meet at the same experts.** Source: schematic with DeepSeek V3's numbers, December 2024.

**The model does not have to fit into a server.** Treat eighteen servers as one machine. Each chip holds only a few experts. The tokens of all users travel to them, over the network, in every step. Then one fetch from memory serves hundreds of tokens.

For ordinary models, more chips for each copy mean more talk and less output from each chip. Here it can be the other way round.

![Bar chart of tokens for each expert in one step: 1 with 32 tokens, 8 with 256, 64 with 2,048, 256 with 8,192.](../../assets/charts/experts-tokens.svg)

**Figure 2. The same experts, better used.** Source: our calculation, December 2026, if all experts are equally popular.

## Why others had missed it

In the open, they had not missed it. They had no use for it.

![Table of six steps from 2017 to 2025. Google names the problem. Switch advises to shrink the model. GLaM warns of cost at low traffic. DeepSpeed-MoE shows the gain with no large open model to serve. vLLM tries whole experts and drops them. DeepSeek has the model, the traffic and the code.](../../assets/svg/experts-near-misses.svg)

**Figure 3. The cure was printed in 2017. No public service showed it at work for eight years.** Source: papers and tagged code, 2017 to 2025; the reading is ours.

**Google's papers went another way.** The Switch paper of 2021 calls serving such models inconvenient. Its remedy was to shrink the expert model into a small ordinary one. Google's [GLaM](https://arxiv.org/abs/2112.06905) paper adds the reason: more machines raise the cost, above all when few people use the model. In [February 2024](https://blog.google/technology/ai/google-gemini-next-generation-model-february-2024/) Google announced an expert model of its own, Gemini 1.5, at first for a limited group of customers. It has not said how it serves it.

**There was little to serve.** The first popular open expert model, Mixtral, came in December 2023, and it fits into one server.

**The open engines went the wrong way.** In December 2023 vLLM placed whole experts on different chips, but let every token run through every expert. That saved nothing. Seven weeks later it cut each expert across all chips instead. The right method returned in version 0.8, in March 2025.

**Specialists misjudged the cost.** In February 2025 the founder of a Chinese seller, Luchen, [estimated](https://m.huxiu.com/article/4082898.html) that 100 billion written tokens a day would need 4,000 to 5,000 servers.

![Bar chart of written tokens a second for one server: a seller's estimate 289, DeepSeek's average day 8,575.](../../assets/charts/experts-misjudged.svg)

**Figure 4. A specialist was at least thirty times too low.** Source: press reports, February and March 2025, grade E; DeepSeek, March 2025, grade C.

The founder had a point about spare capacity: a steady service cannot run full all day. DeepSeek's layout, code and traffic were all different, and no source divides the gap between them.

## The original result

Three public proofs came within five months.

- **December 2024.** The [V3 report](https://arxiv.org/abs/2412.19437) says that DeepSeek writes with groups of 320 chips. It gives no speed.
- **1 March 2025.** DeepSeek published a full day of its service, with 144 chips in each writing group. [Case 2.19.2](../case-studies/02-deepseek-inference-system.md) rebuilds it.
- **5 May 2025.** The SGLang team [copied the design](https://www.lmsys.org/blog/2025-05-05-large-scale-ep/) on 96 borrowed H100 chips. Its nine writing servers reached 22,282 tokens a second each. That was 5.2 times the team's older layout, with experts cut over 16 chips.

That last number has conditions. Writing was tested alone, as if the reading were done elsewhere for free. The baseline was the team's own and lacked the split, the new kernels and the *balancer*, a program that copies the busiest experts. So 5.2 is not the gain of the wide group alone (grade D).

**It can also fail.** With one user, an independent test found half the speed (grade A). Over an ordinary network, Perplexity measured a twelfth with one model (grade D, [card 2.9](../cards/2.09-moe-serving.md)).

## How it spread

![Timeline from Google's paper in January 2017 over GShard, DeepSpeed-MoE, Mixtral and DeepSeek V3 to DeepSeek's open code in February 2025, vLLM in March, SGLang's copy in May, NVIDIA's sales pitch in December 2025 and DeepSeek's advice of October 2026.](../../assets/svg/experts-timeline.svg)

**Figure 5. Eight years of papers, then ten weeks to copy.** Source: `data/milestones.csv`, 2017 to 2026.

DeepSeek opened its [transfer code](https://github.com/deepseek-ai/DeepEP) on 25 February 2025. vLLM had a switch for spread experts three weeks later. SGLang's copy took ten weeks. By June the same team ran it on NVIDIA's rack with 72 chips on one fast network.

## What it made obsolete

- **Shrinking an expert model** into an ordinary one just to serve it.
- **The server as the unit** for the largest models. The unit became the group.

Cutting every expert across all chips is *not* obsolete. It still wins when few users share the machine.

## Who made money

![Three boxes. Buyers: fifteen days after DeepSeek-V2 a rival cut one price by 97%. NVIDIA sells 72-chip racks with expert models as the reason. Luchen ended its DeepSeek service.](../../assets/svg/experts-money.svg)

**Figure 6. Buyers gained first. How much NVIDIA gained is not public.** Source: press and company statements, 2024 and 2025, grades D and E.

**Buyers** came first. In May 2024 DeepSeek sold its V2 at 1 yuan for a million tokens in. Fifteen days later [Alibaba Cloud cut one price by 97%](https://kr-asia.com/llm-prices-hit-rock-bottom-in-china-as-alibaba-cloud-enters-the-fray). V2 still ran on single servers then, so the wide layout did not start that price war.

**NVIDIA** made the design a sales argument. In December 2025 it told buyers that expert models run ["10x faster"](https://blogs.nvidia.com/blog/mixture-of-experts-frontier-models/) on its rack than on eight-chip servers (company claim, grade D: chip, number format and software change as well). It does not say how much of its sales comes from such models.

**One seller left.** Luchen announced the end of its DeepSeek service on 1 March 2025, the day on which DeepSeek published its margin ([press](https://www.gamersky.com/tech/202503/1892217.shtml), grade E). It told customers only that its business was changing. People close to the company named the cost.

## What replaced or improved it

The groups grew smaller again, then more flexible. DeepSeek now advises [64 to 128 chips](https://raw.githubusercontent.com/deepseek-ai/DeepInfer/cdd32f0ce5827ccdb817745d961d27c5353ec61e/doc/inference_deployment_qa.md) for writing and 2 to 8 for reading. New software sends tokens and does the arithmetic in one program. Another kind copies busy experts while the model writes. And 4-bit experts are faster to fetch, so the width helps less than it did.

## The semiconductor comparison

It works like a multi-project wafer. Many small customers share one expensive set of masks, and the cost for each falls with the size of the crowd.

It breaks on patience. A wafer run can wait until it is full. Here the run leaves about every 20 milliseconds, full or not. That is why this design belongs to services with many users at every hour.

## Related pages

- [2.9 Serving expert models](../cards/2.09-moe-serving.md)
- [2.10 Parallelism and rack-scale serving](../cards/2.10-parallelism-rack-scale.md)
- [DeepSeek's inference system](../case-studies/02-deepseek-inference-system.md)
- [vLLM and SGLang on racks](../case-studies/07-rack-scale-vllm-sglang.md)

## Sources

- [B] Shazeer et al. (2017-01-23). <https://arxiv.org/abs/1701.06538>
- [B] Rajbhandari et al. (2022-01-14). DeepSpeed-MoE. <https://arxiv.org/abs/2201.05596>
- [B] Du et al. (2021-12-13). GLaM. <https://arxiv.org/abs/2112.06905>
- [B] DeepSeek-AI (2024-12-27). DeepSeek-V3. <https://arxiv.org/abs/2412.19437>
- [D] LMSYS Org (2025-05-05). <https://www.lmsys.org/blog/2025-05-05-large-scale-ep/>
- [E] KrASIA (2024-05). Prices in China. <https://kr-asia.com/llm-prices-hit-rock-bottom-in-china-as-alibaba-cloud-enters-the-fray>
