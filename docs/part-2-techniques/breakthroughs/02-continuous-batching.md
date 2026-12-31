# 2.18.2 Continuous batching

**Type:** breakthrough story 2.18.2 · **Checked:** 2026-12-30 · **Mechanism:** [page 1.4](../../part-1-foundations/1.4-batching-speed-cost.md) and [card 2.11](../cards/2.11-scheduling-routing.md) · **Reading time:** 8 minutes

> **In one sentence:** in July 2022 a Korean team let requests join and leave a machine after every single word, and the waste of empty seats disappeared.

## The problem before

A chip is efficient only when it serves many requests together. So servers collected requests into a *batch*, a group that runs side by side. For photos this works, because every photo takes the same time.

Answers in text have different lengths. A request that needs ten words sat in the same group as one that needed five hundred. It was finished, and could not leave. New requests stood outside until the slowest was done.

The numbers were poor. In one test a model the size of GPT-3 ran on 16 A100 chips. At a limit of 0.19 seconds for each word, the best software then in use handled **one request every five seconds**.

## Who solved it

The system is called **Orca**. Its [paper](https://www.usenix.org/system/files/osdi22-yu.pdf) of July 2022 is by Gyeong-In Yu, Joo Seong Jeong, Geon-Woo Kim, Soojeong Kim and Byung-Gon Chun. They worked at Seoul National University and at **FriendliAI**, a company that Chun, a professor there, had founded in 2021.

In a 2026 [interview](https://cerebralvalley.beehiiv.com/p/friendliai-the-inference-engine-behind-vllm) Chun says that the paper's success led to the company. The records show the other order. The company, its first funding and its patent application all date from 2021.

## The insight

![Before: three requests start together, and two seats stay empty until the longest is done. After: a new request takes each seat as soon as it is free.](../../assets/svg/orca-before-after.svg)

**Figure 1. Ask again after every word, not after every group.** Source: schematic after Orca, July 2022.

**Schedule one step, not one request.** A model writes one token at a time anyway. After each step the scheduler can look again: who is done, who is waiting, who fits?

A second idea made it possible, and few people mention it. Requests at different positions cannot share the *attention* step, because their histories have different lengths. Everything else in the model can be shared. Orca runs attention one by one and joins the rest. The paper calls it *selective batching*.

## Why others had missed it

![Table. Model servers from 2016 handed over a whole group and waited. BatchMaker of April 2018 let requests join, for recurrent networks. Orca of July 2022 did it for Transformers.](../../assets/svg/orca-near-misses.svg)

**Figure 2. It had been done, for a kind of model that was dying.** Source: papers, 2016 to 2022; the reading is ours.

**The software was cut in two at the wrong place.** One program collected requests. Another ran the model. The first handed over a whole group and waited for all of it. Neither could act in the middle.

**The idea had come too early.** BatchMaker, from Tsinghua and New York University, let a new request join a running group in April 2018. But it was made for *recurrent networks*. The Transformer paper was already ten months old and about to replace them. Orca explains why the older method did not carry over: in a Transformer each position is a different kind of step.

We found no product that used BatchMaker.

## The original result

**The famous figure is 36.9 times.** It is true, and it needs its conditions.

![Bars of requests a second: the old system 0.18, Orca without groups 0.52, with groups of 8 3.0, of 16 4.9, of 32 6.8.](../../assets/charts/orca-steps.svg)

**Figure 3. What is inside the famous 36.9 times.** Source: Orca, July 2022, read from its figure, grade C.

The rival could form groups of up to eight. At this point it ran **no groups at all**. Its best setting was one request at a time. The paper explains why: in a bigger group, requests of different lengths held each other up. That is the very waste that Orca removed.

About 2.9 times came before any grouping. Keeping both servers busy gives at most 2 times, and Orca's own engine was up to 1.5 times as fast. About 13 times came from serving more requests in each step.

![Bar chart of gains: 42 times with 341 billion weights, 36.9 with 175 billion, 13.4 with 101 billion, 7.1 when every answer has the same length. Another team's copies: 8.3 with known lengths, 2.2 with room for the longest answer.](../../assets/charts/orca-sizes.svg)

**Figure 4. From 42 times down to 2, by model, by load and by tester.** Source: Orca, July 2022, and PagedAttention paper, September 2023, both grade C.

- **Smaller models gain less.** With 101 billion weights the gain is 13 times. When few people use it, the old system was faster.
- **Equal answers gain less.** Then nobody has to leave early.
- **A second team rebuilt Orca in three versions.** The one that knew every length in advance gained about 8 times, in the middle of six tests. The one that reserved memory for the longest possible answer gained 2.2. So good scheduling is worth little while memory is wasted. The [story of PagedAttention](04-pagedattention.md) starts there.

## How it spread

![Timeline: BatchMaker in April 2018, FriendliAI's patent application in December 2021, Orca in July 2022, Hugging Face's open code in October 2022, the name in May 2023, vLLM and the 23x headline in June 2023, the patent fight of July 2024 and the settlement of January 2025.](../../assets/svg/orca-timeline.svg)

**Figure 5. Open engines had it before most people knew its name.** Source: `data/milestones.csv`, 2018 to 2025.

Orca's own code was never published. Three months after the paper, Hugging Face committed a server that already let requests join. Its code and first posts do not mention Orca. In May 2023 its documentation used the words **"continuous batching"**. That is the earliest use we found. The Orca paper never says it.

In June 2023 the company Anyscale wrote of ["23x throughput"](https://www.anyscale.com/blog/continuous-batching-llm-inference), and the term went around the world. That test compared vLLM with Hugging Face's basic code, on one chip, with very uneven answers. Continuous batching alone gave 8 times. The post says that it did not separate the causes.

## What it made obsolete

**Servers that batch by request**, for text. Also NVIDIA's own FasterTransformer, the rival in the test. NVIDIA ended it in October 2023 and offered the new method in its successor under the name *in-flight batching*.

## Who made money

![Three boxes. FriendliAI, the inventors, raised about 26 million dollars. RadixArk raised 100 million and Inferact 150 million, both on open engines.](../../assets/svg/orca-money.svg)

**Figure 6. The inventors raised a tenth of what the open engines did.** Source: company statements and press, 2021 to 2026, in `data/funding.csv`.

FriendliAI sells access to models and has raised about $26 million. In August 2025 it had 25 to 30 large customers and no profit yet (press, grade E). The companies behind vLLM and SGLang raised $250 million together. Both engines use the method.

**There was a fight over it.** FriendliAI holds a US patent on adding and removing requests between steps. In July 2023 it sued Hugging Face. A year later Hugging Face asked the patent office to cancel the patent. The first older work in its filing is listed only as "Gao". We take that to be the BatchMaker paper, whose first author is Pin Gao. In January 2025 both sides ended the case on secret terms. The patent office closed its own case without a decision. So nobody has tested the patent, and it is still in force. We found no other lawsuit and no public license.

## What replaced or improved it

Nothing replaced it. Later ideas repaired its side effects.

- **A long prompt still blocked everyone** for one step. *Chunking* cuts it into slices ([card 2.8](../cards/2.08-prefill-decode-split.md)).
- **Memory ran out** once many requests could sit down. *Paging* made room.
- **In today's vLLM the batch has vanished as a unit.** The scheduler hands out a number of tokens for each step, to whoever needs them ([page 3.1](../../part-3-frameworks/deep-dives/3.01-vllm.md)).

## The semiconductor comparison

An old batch furnace holds a boat of wafers until the last one is done. A cluster tool refills a chamber as soon as one wafer leaves.

It breaks on knowledge. A fab knows how long each wafer needs. Nobody knows how long an answer will be until it ends.

## Related pages

- [3.17 Build a tiny engine](../../part-3-frameworks/3.17-tiny-engine.md): the idea in code, with measured steps
- [1.4 Batching, speed and cost](../../part-1-foundations/1.4-batching-speed-cost.md)
- [PagedAttention and the birth of vLLM](04-pagedattention.md)
- [2.11 Scheduling and cache-aware routing](../cards/2.11-scheduling-routing.md)
- [2.0 How inference got fast](../2.00-history.md)

## Sources

- [B] Yu et al. (2022-07-11). Orca. <https://www.usenix.org/system/files/osdi22-yu.pdf>
- [B] Gao et al. (2018-04-23). BatchMaker, in `data/milestones.csv`, row `h-batchmaker18`
- [D] Anyscale (2023-06-22). <https://www.anyscale.com/blog/continuous-batching-llm-inference>
- [B] Kwon et al. (2023-09-12). <https://arxiv.org/abs/2309.06180>
- [C] Chun, interview (2026-02-12). <https://cerebralvalley.beehiiv.com/p/friendliai-the-inference-engine-behind-vllm>
- [A] Court and patent office records, rows `b02-ms-patent21` to `b02-ms-settle25` in `data/milestones.csv`
