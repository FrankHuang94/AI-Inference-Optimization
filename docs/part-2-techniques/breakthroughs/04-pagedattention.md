# 2.18.4 PagedAttention and the birth of vLLM

**Type:** breakthrough story 2.18.4 · **Checked:** 2026-12-30 · **Mechanism:** [vLLM deep dive](../../part-3-frameworks/deep-dives/3.01-vllm.md) · **Reading time:** 8 minutes

> **In one sentence:** in 2023 a Berkeley team managed a model's notes the way an operating system manages memory, and what began after an embarrassing demo became the most used open engine.

## The problem before

In the summer of 2022 a Berkeley laboratory put a giant open model on the web for everyone to try. "It was ridiculously slow", one of the team, Zhuohan Li, said [later](https://sequoiacap.com/article/building-the-future-meet-the-2024-sequoia-open-source-fellows).

The chip was not busy. It was *full*. A model keeps notes on every request, the [KV cache](../../part-1-foundations/1.3-kv-cache.md). Nobody knows how long an answer will become. So software reserved one unbroken stretch for the longest possible answer. In the systems of the day, only **20% to 38%** of that room ever held real notes.

## Who solved it

**Woosuk Kwon** and **Zhuohan Li** led the work, with Siyuan Zhuang, Ying Sheng, Lianmin Zheng, Cody Hao Yu, Joseph Gonzalez, Hao Zhang and Ion Stoica. Most were at Berkeley's Sky Computing Lab.

![Four steps. Seoul 2020: Woosuk Kwon and Gyeong-In Yu lead a paper together. Seoul, July 2022: Yu publishes Orca. Berkeley, August 2022: a demo is far too slow. Berkeley, June 2023: vLLM.](../../assets/svg/paged-people.svg)

**Figure 1. Two authors of one Seoul paper stood behind two breakthroughs.** Source: papers and slides, 2020 to 2024.

One link is hardly ever told. In 2020 Kwon and Gyeong-In Yu were joint first authors of a [paper](https://arxiv.org/abs/2012.02732) at Seoul National University. Yu went on to [Orca](02-continuous-batching.md). Kwon went to Berkeley and solved the problem that Orca left open. The first version of the project was called CacheFlow. It became vLLM three days before the launch.

## The insight

![Before: two requests reserve long stretches, mostly empty. After: small blocks of four requests lie mixed, and a table finds them.](../../assets/svg/paged-before-after.svg)

**Figure 2. Hand out memory in small pages, as an operating system does.** Source: schematic; shares from the paper, September 2023.

Computers solved this in the 1960s. A program believes that it owns one long stretch of memory. In truth it gets small *pages* from all over, and a table keeps track. The paper draws the parallel: ["blocks as pages, tokens as bytes, and requests as processes"](https://arxiv.org/abs/2309.06180).

Blocks are handed out only as an answer grows. So more requests fit, and more requests in each step mean more output. The two ideas need each other. [Continuous batching](02-continuous-batching.md) offers seats, and paging makes room for them.

## Why others had missed it

**The tools were built for fixed shapes.** Programs for AI expected every table of numbers to lie in one piece and to have a known size. For training that holds.

**The best system before saw no fault in it.** Orca reserved room in advance, and praised the effect: a request could never run out of memory.

**And it looked like a step backward.** Reading notes through a table made the attention step 20% to 26% slower. A specialist who looked at that step alone would have said no. The gain appears only in the whole system.

## The original result

![Bar chart of gains: 24 times against Hugging Face's basic code, 2.5 against TGI, then 2.33, 1.6 and 1.05 against a rebuilt Orca in six tests.](../../assets/charts/paged-numbers.svg)

**Figure 3. 24 times, against code that was not built for serving.** Source: vLLM launch post, June 2023, grade D; paper, September 2023, grade C.

**"Up to 24 times"** is from the [launch post](https://vllm.ai/blog/2023-06-20-vllm). The rival was Hugging Face's basic library, with requests in fixed groups. So the figure contains continuous batching, which vLLM did not invent. Against TGI, the best open server of that day, the same post gives **2.2 to 2.5 times**.

**"2 to 4 times"** is from the paper. Orca's code was not public. The authors wrote three versions of it. The strongest was told the length of every answer in advance, which no real system can know. Against that one the gain is 1.05 to 2.3 times, **1.6 in the middle** of six tests. The weakest case had short texts and plenty of memory. Where memory is plentiful, paging gives nothing.

Both posts and papers used older open models. The launch post tested 7 billion weights on one A10G chip and 13 billion on one A100. The paper went up to 175 billion on eight A100.

A test by the company Anyscale two days after the launch agrees with the smaller figures: 2.0 to 2.9 times against TGI on the same chip. It is not fully independent, because one of the paper's authors co-founded that company.

## How it spread

![Timeline: slow demo in August 2022, first code in February 2023, Chatbot Arena in April, launch in June, Hugging Face's copy on 1 July, a grant in August, the paper in September, a rival in May 2024, several page sizes in June 2025, the deletion of the kernel in July 2026, and a growing memory pool in November 2026.](../../assets/svg/paged-timeline.svg)

**Figure 4. Copied in eleven days. Its own kernel deleted after three years.** Source: `data/milestones.csv`, 2022 to 2026.

It had users before it had a paper. From April 2023 it ran Chatbot Arena, a public site where people compare models. By the team's account it served 30,000 requests a day, 60,000 at the peak, with half of the chips. A laboratory with few machines had to be careful, and this was its proof that care paid.

Eleven days after the launch, Hugging Face built it into its own server. NVIDIA had the idea in its engine by October.

## What it made obsolete

**One unbroken stretch for the longest answer.** The main engines all hand out small blocks now. NVIDIA's has a [setting](https://github.com/NVIDIA/TensorRT-LLM/blob/c66df86d8aab46949d25e072edce20a541f7aea6/tensorrt_llm/llmapi/llm_args.py) that still keeps enough blocks back for each request's maximum. Since version 1.3 it [ignores that setting](https://github.com/NVIDIA/TensorRT-LLM/blob/c66df86d8aab46949d25e072edce20a541f7aea6/tensorrt_llm/_torch/pyexecutor/scheduler/scheduler_v2.py#L201-L206) for 30 of 81 kinds of models, among them Llama and DeepSeek.

## Who made money

For three years, hardly anyone at the project. The first money was a grant from the investor a16z in August 2023, explicitly not an investment. The code began its move to a foundation in July 2024 and joined the PyTorch Foundation in May 2025, so no company owns it. Red Hat bought Neural Magic, a company with many vLLM developers, in January 2025.

Several creators founded **Inferact** in November 2025. In January 2026 it raised $150 million, with a16z among the leaders. [Page 3.1](../../part-3-frameworks/deep-dives/3.01-vllm.md) tells who controls the project today.

## What replaced or improved it

![Four boxes. The table of blocks is alive. The project's own kernel was deleted in July 2026. Swapping notes to ordinary memory was removed. Sharing notes between branches moved out of the core.](../../assets/svg/paged-survive.svg)

**Figure 5. The kernel is gone. The idea runs under every other kernel.** Source: vLLM code and documentation, 2026.

On 2 July 2026 the project merged a change named "Delete PagedAttention". It removed 1,472 lines. The [design page](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/design/paged_attention.md) now opens with the words "This is a historical document".

What went was the project's own *kernel*, the small program that does the attention step on the chip. [FlashAttention](03-flashattention.md) and NVIDIA's library had learned to read blocks, and they were faster. What stayed is the table of blocks. It is the part that mattered.

Two rivals tested the idea itself.

- **Let the chip do the paging.** [vAttention](https://arxiv.org/abs/2405.04437) (May 2024) used the memory hardware of the GPU and kept the notes in one piece. It was 1.1 to 1.2 times faster on long documents, and equal for writing. It needs changes to NVIDIA's driver.
- **Pages of several sizes.** Newer models keep different kinds of notes for different layers. One page size wastes room there. Jenga, partly by the same authors, gained 1.8 times on such models.

## The semiconductor comparison

It is like the change from full wafer lots to carriers with a single wafer. Small units fill every gap in the line.

It breaks on who has to know. An operating system hands out pages, and programs never notice. Here every kernel had to be rewritten to look through the table. That is why the old ones died and the table lived.

## Related pages

- [vLLM deep dive](../../part-3-frameworks/deep-dives/3.01-vllm.md)
- [1.3 The KV cache](../../part-1-foundations/1.3-kv-cache.md)
- [Continuous batching](02-continuous-batching.md)
- [RadixAttention and the price of a cached token](07-radixattention.md), which came from the same laboratory

## Sources

- [B] Kwon et al. (2023-09-12). PagedAttention. <https://arxiv.org/abs/2309.06180>
- [D] vLLM (2023-06-20). Launch post. <https://vllm.ai/blog/2023-06-20-vllm>
- [C] Sequoia (2024-11-11). <https://sequoiacap.com/article/building-the-future-meet-the-2024-sequoia-open-source-fellows>
- [B] Kwon and Yu et al. (2020-12-04). Nimble. <https://arxiv.org/abs/2012.02732>
- [B] Prabhu et al. (2024-05-07). vAttention. <https://arxiv.org/abs/2405.04437>
- [A] vLLM source history, rows `b04-ms-…` in `data/milestones.csv`
