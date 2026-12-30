# The cache as the center of the system

**Type:** breakthrough story 2.18.9 · **Checked:** 2026-12-30 · **Mechanism:** [card 2.5](../cards/2.05-kv-cache-offloading.md) · **Reading time:** 6 minutes

> **In one sentence:** in June 2024 a Chinese chat company and a university showed that the most valuable thing in a serving system is not the chip but the notes it has already made.

## The problem before

On 20 March 2024 the chat assistant Kimi was flooded. Business customers got the error ["engine is overloaded"](https://m.cls.cn/detail/1626146), and on the next day the app failed (press, grade E). Moonshot, its maker, could not get more chips quickly.

Much of the work was done twice. A model takes notes while it reads, the [KV cache](../../part-1-foundations/1.3-kv-cache.md). When a user returned with the same long document, those notes would have saved nearly all the reading. But they were gone, or they sat in another server. In one published hour of Kimi's chats, the notes would fill a server's whole memory in **under two minutes**.

## Who solved it

The [paper](https://arxiv.org/abs/2407.00079) of 24 June 2024 came from Moonshot AI and Tsinghua University in Beijing. Ruoyu Qin did part of the work as an intern at Moonshot. Xinran Xu led engineering there. On the university side stood Mingxing Zhang, Yongwei Wu and Weimin Zheng.

The background matters. Zhang's field was not AI. It was [memory shared between computers](https://madsys.cs.tsinghua.edu.cn/author/mingxing-zhang/). To a memory specialist, a room full of servers with idle memory is one large, unused store.

The name is a joke. Moonshot's Chinese name means "dark side of the moon", and a mooncake is what one eats at the moon festival.

## The insight

![Before: three servers, each with its own notes. A returning user is read again if the right server is busy. After: one store for all servers, and any free server fetches the notes.](../../assets/svg/center-before-after.svg)

**Figure 1. Ask where the notes are, not which chip is free.** Source: schematic after the Mooncake paper, June 2024.

The usual question was: which chip is free? The new one was: **where are the notes, and which chip can have them soonest?**

Two things follow. The idle memory of all servers becomes *one* store. And the scheduler adds up the time to fetch, to wait and to read the rest, and takes the smallest sum. A later title says it as a trade: ["Trading More Storage for Less Computation"](https://www.usenix.org/system/files/fast25-qin.pdf).

## Why others had missed it

![Table. CacheGen of October 2023 sent notes over a network. Pensieve of December 2023 and AttentionStore of March 2024 worked on one server. MemServe came one day after Mooncake and was tested on one server. Mooncake had one store across servers in a live service.](../../assets/svg/center-near-misses.svg)

**Figure 2. Everyone had a piece of it.** Source: first versions on arXiv, 2023 and 2024; the reading is ours.

**They believed that the network was too slow.** The later Mooncake paper says so about earlier systems. They kept notes inside one server, because they assumed that the network speed needed would be ["prohibitively high"](https://www.usenix.org/system/files/fast25-qin.pdf). The paper does the sum. For a model with 70 billion weights on eight older chips, fetching beats reading again from about 6 GB a second. The servers had a network of 100.

**Their tests used one machine.** On one machine nobody notices that the notes are in the wrong server.

**And it was in the air.** MemServe, from Huawei Cloud and partners, appeared [one day later](https://arxiv.org/abs/2406.17565) and claimed to join shared notes and split serving for the first time. So Mooncake was not alone with the idea. What it had was Kimi: a large live service that needed it.

## The original result

The paper's headline was "up to 525%" more requests. That number is simulated, for one length of text. A replay of real arrival times gave **75%** more requests in time. Both used a model with random weights. [Case 2.19.3](../case-studies/03-moonshot-mooncake.md) takes these numbers apart, and tells what went wrong in live use.

## How it spread

![Timeline from Kimi's overload in March 2024 and the paper in June to open code in November 2024 and March 2025, SGLang in August 2025, vLLM in May 2026, and Kimi's stop for new subscribers in July 2026.](../../assets/svg/center-timeline.svg)

**Figure 3. Two years from a crowded chat service to a standard part.** Source: `data/milestones.csv`, 2024 to 2026.

The first follower did it another way. Six weeks after the paper, DeepSeek kept every customer's notes on [disks](https://api-docs.deepseek.com/news/news0802/) and charged a tenth for text it had seen. We found no source that links the two.

The code came in two pieces, the transfer software in November 2024 and the store itself in March 2025. In between, the paper won the best paper award at FAST, a conference on *storage*. SGLang could use a shared store after 14 months, vLLM for good after 23. NVIDIA's cluster software, Dynamo, names Mooncake among the work that informed it.

The developers changed, too. In November 2026 the project's list of maintainers shows two people from Alibaba Cloud and none from Moonshot.

## What it made obsolete

**The sticky server.** Before, a service that wanted to keep notes had to send each user back to the same server. That ties users to busy machines. With one store, any server will do.

It did not remove the habit everywhere. Moonshot's own newest system ties each session to one *cluster* again, because the links between clusters are slow. The old rule came back one level higher.

## Who made money

![Four boxes. Moonshot served more users on the same chips. Approaching.AI, advised by three of the authors, raised over 1 billion yuan. Tensormesh raised 24.5 million dollars. Buyers pay little for cached text.](../../assets/svg/center-money.svg)

**Figure 4. The idea earned money for its neighbors, not under its own name.** Source: company statements, 2025 and 2026, grade D.

Moonshot gained requests, not license fees. The clearest business is **Approaching.AI** in Beijing. Three of the authors advise it. It runs large open models for other companies, and said in [July 2026](https://www.qbitai.com/2026/07/448820.html) that it had raised over 1 billion yuan in six months (company statement, grade D).

**Tensormesh** grew out of a parallel project in Chicago, LMCache, not out of Mooncake. We found no company that sells Mooncake itself.

## What replaced or improved it

![Bar chart of bytes of notes for each token: 327,680 for the test model of 2024, 16,992 for Kimi K3.1 Pro, 890 for DeepSeek V4.1 Flash.](../../assets/charts/center-smaller.svg)

**Figure 5. Smaller notes make the great store less urgent.** Source: Mooncake paper; `data/models.csv`, December 2026.

**Model makers shrank the notes.** The notes that once needed 16 servers would fit into one server for Kimi's model of December 2026. DeepSeek's newest go straight to drives, with no layer of ordinary memory between.

**New designs also break the simple rule.** Some models keep a running summary that cannot be cut back to an earlier point ([card 2.2](../cards/2.02-efficient-attention.md)). For those, "same opening, same notes" no longer holds without saved copies.

The idea itself won. Every main engine and cluster tool now asks where the notes are.

## The semiconductor comparison

Think of a cache shared by many processor cores. A hit anywhere saves a slow trip, and it pays only once the bus is fast enough. The same was true here. The network had to beat the arithmetic.

It breaks in one place. A core cannot recompute what it fails to find. A model can always read the text again. So the store must be faster than the chip, or nobody will use it.

## Related pages

- [Case: Moonshot and Mooncake](../case-studies/03-moonshot-mooncake.md), with the numbers rebuilt
- [2.5 KV cache offloading](../cards/2.05-kv-cache-offloading.md)
- [2.11 Scheduling and cache-aware routing](../cards/2.11-scheduling-routing.md)
- [RadixAttention and the price of a cached token](07-radixattention.md)

## Sources

- [B] Qin et al. (2024-06-24). Mooncake. <https://arxiv.org/abs/2407.00079>
- [B] Qin et al. (2025-02-25). Mooncake at FAST 2025. <https://www.usenix.org/system/files/fast25-qin.pdf>
- [B] Hu et al. (2024-06-25). MemServe. <https://arxiv.org/abs/2406.17565>
- [B] AttentionStore (2024-03-23). <https://arxiv.org/abs/2403.19708>
- [D] Approaching.AI (2026-07-13), press report. <https://www.qbitai.com/2026/07/448820.html>
