# 2.18.8 Splitting prefill from decode

**Type:** breakthrough story 2.18.8 · **Checked:** 2026-12-30 · **Mechanism:** [card 2.8](../cards/2.08-prefill-decode-split.md) · **Reading time:** 8 minutes

> **In one sentence:** two teams gave the two jobs of a model to different machines, and three years later chips are sold for only one of them.

## The problem before

A model first *reads* a prompt, then *writes* an answer. Engineers call the two jobs *prefill* and *decode*. Reading needs arithmetic. Writing needs fast memory. One machine did both in turn, and each job disturbed the other. While it read one long prompt, everybody else's answer stood still.

It was also a waste of money. NVIDIA's H100 had 3.4 times the arithmetic of the chip before it, the A100, but only 1.6 times the memory speed and no more memory. Operators bought the new chip for writing, which used little of what was new.

One test put a number on the harm. A chip that did both jobs handled 1.6 requests a second within its time limits. By the paper's own calculation, the two jobs apart would have allowed about twice as many (grade C).

## Who solved it

**Splitwise**, November 2023. Pratyush Patel of the University of Washington did part of the work as an intern at Microsoft, with Esha Choukse, Íñigo Goiri, Ricardo Bianchini and others there.

**DistServe**, January 2024. Yinmin Zhong and colleagues at Peking University and the company StepFun, with Hao Zhang's group at the University of California in San Diego.

They came from different sides. Splitwise asked about *cost*: which chip for which job? DistServe asked about *promises*: how many users get their answer in time? Google had mentioned the idea in one clause of a paper in [November 2022](https://arxiv.org/abs/2211.05102).

## The insight

![Before: one machine reads and writes in turn, so a long prompt stops all answers. After: some machines only read, others only write, and the notes travel between them.](../../assets/svg/split-before-after.svg)

**Figure 1. Two jobs that need different things get different machines.** Source: schematic after Splitwise and DistServe, 2023 and 2024.

**It seems to have started with electricity.** Three months before Splitwise, the same Microsoft group had published a study of [power use](https://arxiv.org/abs/2308.12908). It found that reading a prompt takes a lot of power, and writing does not. Five of its seven authors then signed Splitwise. The link is our reading, but the thought is close: if one job hardly uses the chip, give it another chip.

What had to travel were the notes that a model makes while reading, the [KV cache](../../part-1-foundations/1.3-kv-cache.md). Over a fast network this turned out to be cheap.

## Why others had missed it

This time the idea was not missed. It was turned down.

![Table. August 2023: Sarathi cuts prompts into slices and needs no second machine. February 2024: Splitwise's authors offer code to vLLM, never merged. July 2024: vLLM lists the split as an open proposal. March 2025: DeepSeek shows its service with numbers.](../../assets/svg/split-refused.svg)

**Figure 2. The rival was simpler, and it came first.** Source: code history and project posts, 2023 to 2025; the reading is ours.

**The code was offered and left lying.** In February 2024 the Splitwise authors handed their code to vLLM. It was never merged. vLLM released its own version in December, ten months later, and marked it as an experiment.

**There was a cheaper cure.** *Chunking* cuts a long prompt into slices and lets others write in between. It needs no second machine. One engine had it after two months. vLLM offered it after eight, still before its own split. In January 2025 vLLM even rebuilt its scheduler so that it no longer distinguished the two jobs at all.

**It asked for a rebuild.** DistServe's authors [remember](https://haoailab.com/blogs/distserve-retro/) much resistance in the open-source community, and little adoption in 2024.

## The original result

Two numbers are quoted everywhere: **7.4 times** more requests, or limits **12.6 times** tighter. Both are correct, and both sit at the edge. They come from the version of June 2024. The [first version](https://arxiv.org/abs/2401.09670v1), in January, said 4.5 and 10.2 times, and compared only with vLLM.

![Line chart of the share of requests on time against load. DistServe stays at 100% up to 1.5 requests a second. The rival with chunked reading starts at 91% and falls. At a goal of 90% the gain is 7.3 times by our reading, 7.4 in the paper. At 85% it is 2.1 times.](../../assets/charts/split-goals.svg)

**Figure 3. 7.4 times at a goal of 90%, and 2.1 times at 85%.** Source: DistServe, OSDI 2024, read from its figure, grade C.

**The 7.4 hangs on one line.** The goal was that 90% of requests arrive on time. Between half a request and one request a second the rival missed it by three points. So it passed only at the lowest load. Lower the goal to 85%, and the gain is 2.1 times. At a stricter goal of 99% the paper reports 1.3 to 8 times. The other three comparisons with chunking at 90% gave **1.6 to 1.8** (grade C).

**The 12.6 is against a system without chunking**, which passed only at the loosest limit that was tried. Against one with chunking it is 2.6.

Splitwise's figures, 1.4 times the output at 20% lower cost, are simulations. Later tests by outsiders top out at 1.7 times, and on some setups the split loses ([card 2.8](../cards/2.08-prefill-decode-split.md)).

## How it spread

![Timeline: study of electricity in August 2023, Splitwise in November, DistServe in January 2024, the code offered to vLLM in February, Kimi in June, vLLM's own version in December 2024, DeepSeek and NVIDIA Dynamo in March 2025, a design for two kinds of chip in October 2025, and a report on NVIDIA's reading chip in August 2026.](../../assets/svg/split-timeline.svg)

**Figure 4. From a study of electricity to a new kind of chip in three years.** Source: `data/milestones.csv`, 2023 to 2026. The last entry is an analyst's report, grade E.

**Large services did not wait for the engines.** Moonshot described a live split service in June 2024, and credits Splitwise with encouraging it. DeepSeek published its own in March 2025, with a full day of numbers. NVIDIA's Dynamo followed 17 days later.

After that the people moved, too. Since December 2025, DistServe's first author has signed DeepSeek's main papers. The engineer who wrote vLLM's version co-founded Tensormesh, a company for sharing caches.

## What it made obsolete

**The idea that every machine in a fleet should be the same**, at least for large fleets. Small ones still do better with one kind and chunking. No main engine splits by default.

## Who made money

![Three boxes. NVIDIA agreed to pay 17 billion dollars for Groq's license and people and sells its chip as the writing half. Cerebras sells its chips as the writing half. The authors: no company and no license found.](../../assets/svg/split-money.svg)

**Figure 5. The chip sellers earned, and the inventors did not.** Source: filings and company posts, 2025 and 2026, in `data/deals.csv`.

NVIDIA's path shows how fast it moved. In September 2025 it announced a chip only for *reading*, Rubin CPX. In December it agreed to pay $17 billion for a license and the people of Groq, whose chips are good at *writing*. By March 2026 it showed the writing chip in its plans and had put the reading chip on hold. In August an analyst reported that it was back, with other memory (press, grade E).

No price list shows the split as a line of its own.

## What replaced or improved it

- **A choice for each request.** Short prompts stay on the writing machine.
- **Machines that change roles** as the day goes on. This is still mostly research.
- **Splitting further**, inside the writing step itself.

Chunking has not gone away. It is still the default in vLLM.

## The semiconductor comparison

It resembles a package built from several dies, each made in the process that suits it. The gain depends on a fast link between them, and on matching how many of each you need.

It breaks on the ratio. In a package it is fixed at design time. Here the mix of long prompts and long answers changes by the hour, and one group is often idle.

## Related pages

- [3.4 NVIDIA Dynamo](../../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md) and [3.5 llm-d](../../part-3-frameworks/deep-dives/3.05-llm-d.md), which run such splits
- [2.8 Splitting prefill from decode](../cards/2.08-prefill-decode-split.md)
- [1.1 Prefill and decode](../../part-1-foundations/1.1-prefill-and-decode.md)
- [The cache as the center of the system](09-mooncake.md)
- [vLLM and SGLang on racks](../case-studies/07-rack-scale-vllm-sglang.md)

## Sources

- [B] Patel et al. (2023-11-30). Splitwise. <https://arxiv.org/abs/2311.18677>
- [B] Zhong et al. (2024-01-18). DistServe. <https://arxiv.org/abs/2401.09670>
- [B] Patel et al. (2023-08-24). POLCA. <https://arxiv.org/abs/2308.12908>
- [C] DistServe authors (2025-11-03). <https://haoailab.com/blogs/distserve-retro/>
- [A] vLLM code history, rows `b08-ms-swpr24` and `c28-ms-vllm-pd24` in `data/milestones.csv`
