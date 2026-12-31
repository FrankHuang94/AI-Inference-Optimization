# 2.19.3 Moonshot: a chat service built around its memory

**Type:** case study 2.19.3 · **Checked:** 2026-12-30 · **Main sources:** the company's papers of 2024 and 2025, grades B to D, and its published traffic trace, which we recounted · **Reading time:** 11 minutes

## The short version

- Moonshot, a Chinese lab, serves the chat assistant Kimi. In March 2024 so many people came that it broke down. Its answer was **Mooncake**: one large store of old work, shared by all servers.
- Its famous gain of 525% comes from a simulation with one length of text. Read from the paper's figure, longer texts give about 200%, 50% and 17%. In a replay of real traffic about 100% of the requests kept the pace, against 57% with the old engine. That is the published **75%**.
- For live service the company states 115% more requests than its own earlier system. It does not say how it counted.
- **The best finding came later.** In real use the share of text found in the store rose to 50% at best and then fell below 20% at busy hours. The published test, one hour long, could not have shown it.
- Our recount of the published trace comes close to the company's numbers. It shows how faster servers alone could cause such a fall, but only with about ten times the traffic on each server.

The idea behind Mooncake, and who else had it, is told in [story 2.18.9](../breakthroughs/09-mooncake.md). This page looks at one company's service and its arithmetic.

## The organization and its workload

Kimi became known for reading long documents. In February 2025 the company wrote of ["thousands of nodes"](https://www.usenix.org/system/files/fast25-qin.pdf) and over 100 billion tokens a day (no conditions, grade D).

It also did something rare. It [published an hour of traffic](https://github.com/kvcache-ai/Mooncake/tree/e1ea5d31bb5e46ff2df9f90e7c2fbaf52fcdee8c/FAST25-release), without the words but with lengths, times and the parts that repeat. We counted it again.

| One hour, a sample | Chats | Tools and agents |
|---|---|---|
| Requests | 12,031 | 23,608 |
| Tokens in, average | 12,035 | 8,596 |
| Tokens out, average | 343 | 182 |
| Input seen before, with endless memory | 37% | 57% |

Requests and lengths match the paper. For reuse the paper's table prints 40% and 59%, two or three points more than our count. The hit rates in its own test are closer to ours.

## The constraint

On 20 March 2024 traffic rose far beyond the plan. Business customers got the error ["engine is overloaded"](https://m.cls.cn/detail/1626146) (press, grade E). More chips could not be had quickly, the first [paper](https://arxiv.org/abs/2407.00079) says. So the same chips had to serve more people.

A model keeps *notes* while it reads, the [KV cache](../../part-1-foundations/1.3-kv-cache.md). If a user comes back, old notes save reading the text again. But they are large. A server with 1 TB of ordinary memory holds the notes of about 3 million tokens for a model of 70 billion weights. The published hour of chats is a load for about 16 servers. Spread over 16, each would be full after half an hour. After that, old notes are lost.

## What they changed

![Diagram. The Conductor picks servers. Servers that read fetch old notes from a shared store and add new ones. Servers that write take the finished notes. The store is built from the memory of all servers.](../../assets/svg/moon-design.svg)

**Figure 1. The store is in the middle, and the chips stand around it.** Source: Mooncake papers, 2024 and 2025, simplified.

1. **Split the work.** Some servers only read prompts, others only write answers ([card 2.8](../cards/2.08-prefill-decode-split.md)).
2. **Pool the memory.** Every server gives its ordinary memory to one store that all can reach.
3. **Build a fast road.** The team wrote its own software to move notes between servers, at 87 GB a second over a network rated at 100.
4. **Let the notes decide.** A scheduler, the *Conductor*, adds up three times for each server: fetching the notes, waiting in line, reading the rest. The smallest sum wins.
5. **Say no early.** Under overload, it refuses a request before reading it, not after.

![Bar chart of seconds to read a prompt of which 95% was seen before. 8,000 tokens: 0.97 again, 0.14 from the store. 128,000 tokens: 27.5 and 2.33.](../../assets/charts/moon-reread.svg)

**Figure 2. Fetching old notes beats reading again, above all for long texts.** Source: Mooncake, February 2025, grade C.

## Techniques used

| Technique | Role here |
|---|---|
| [2.3 Prefix caching](../cards/2.03-prefix-caching.md) and [2.5 Offloading](../cards/2.05-kv-cache-offloading.md) | The store |
| [2.8 Splitting reading from writing](../cards/2.08-prefill-decode-split.md) | Two groups of servers |
| [2.11 Scheduling and routing](../cards/2.11-scheduling-routing.md) | The Conductor |

## Results

| Claim | What it really is | Grade |
|---|---|---|
| +525% | **Simulated** prompts of 16,000 tokens, four servers. The old engine handled one request at a time | C |
| +75% | A **replay** of real arrival times, 20 servers on each side. Share of requests on time, 100% against 57%, at the strictest limit | C |
| +59% to +498% | A replay of the chat trace, 16 servers on each side, by the time limit chosen | C |
| +22% to +64% | The same test with the tools trace. Here the old engine kept its own cache | C |
| +115% and +107% | **Live** service on two kinds of chip, A800 and H800, against its own earlier system based on vLLM; "historical statistics" | D |

On two public sets of texts the 2024 paper found 20% and 40%.

All tests used a *dummy model* with the shape of a model of 70 billion weights. The papers do not say what its weights were. That is fair for speed. It says nothing about answers.

**Look where the two largest numbers sit.**

![Bar chart of the gain by length of prompt: 525% at 16,000 tokens, 200% at 32,000, 50% at 64,000 and 17% at 128,000.](../../assets/charts/moon-simulated.svg)

**Figure 3. The famous 525% is one of four results, and the best one.** Source: Mooncake paper, June 2024, grade C; our reading of its figure.

Only a few speeds were tested. The old engine passed at 0.2 requests a second and failed at the next step, 0.5. The new one passed at 1.25. If the old one could hold almost 0.5, the gain is 150%, not 525%. The steps are as coarse at the other lengths, so none of the four numbers is exact.

![Pairs of bars for the share of requests that kept the pace. At 100 ms for each token 16% and 97%, at 200 ms 39% and 100%, at 300 ms 63% and 100%, at 500 ms 86% and 100%.](../../assets/charts/moon-limits.svg)

**Figure 4. The famous 498% belongs to the strictest limit.** Source: Mooncake, February 2025, grade C.

At a limit of 100 milliseconds for each token, 97% of requests kept the pace against 16%. That is where 498% comes from. At 500 milliseconds the gain is 16%. And these are shares of one replay at one speed. They do not say how much *more traffic* the servers could carry. The same is true of the 75%.

**A newer paper tells what went wrong.** The [journal version](https://madsys.cs.tsinghua.edu.cn/publication/mooncake-a-kvcache-centric-disaggregated-architecture-for-llm-serving/ToS2025-Qin.pdf) of October 2025 has a section on missteps. We found few accounts as open as this one.

- The share found in the store peaked at 50%. Later it fell below 20% at busy hours. The servers had become faster, so the store filled sooner. And web pages that were read once pushed out notes that were still needed.
- The Conductor kept its list in memory. A restart erased it.
- In working hours people sent long documents, in the evening short chats. So the right mix of readers and writers changed with the time of day.

The cures: do not store text that is used once, never drop notes that a customer pays to keep, and add drives.

## Checking the arithmetic

**The time saved can be rebuilt.** We took the published trace, the published reading times and a store of 50 million tokens. That gives 35%, 53% and 64% less reading time for the chats, the tools and a set of public texts (`scripts/calc/mooncake_trace.py`). The paper prints 36%, 53% and 64%. File and chart come from the same authors, so this shows consistency, not proof.

**A big store pays for chats more than for tools.**

![Pairs of bars for the share of input found. Chats: 14% with one server's memory, 37% with the shared store. Tools and agents: 42% and 57%.](../../assets/charts/moon-pool.svg)

**Figure 5. Tools repeat a few openings. Chats repeat only themselves.** Source: Moonshot's trace, our recount, December 2026.

Tool requests share a handful of fixed openings, which fit into one server. Each chat has its own history, so chats need room.

**And our model reproduces a fall.** We kept the store and sent more traffic through each server.

![Line chart of the share found in the store: 37% at normal traffic, 36% at twice, 31% at four times, 23% at eight times, 14% at sixteen times.](../../assets/charts/moon-traffic.svg)

**Figure 6. In our model, faster servers find less in the same store.** Moonshot reports the same effect. Source: `scripts/calc/mooncake_trace.py`, December 2026, a model.

**A quiet correction.** For two years the paper printed an average prompt of 7,590 tokens and 50% reuse for the tools trace. Version 5, of October 2026, prints 8,590 and 55%, without a note. Our count agrees with version 5. Papers that quote "50%" use the old table.

**The live figures cannot be turned into a cost.** 100 billion tokens a day on 2,000 servers is 579 tokens a second for each. In the company's own replay each server handled 2,631. So the public figures are lower limits, or many servers did other work.

## What was not disclosed

- Kimi's model, its size, and the size of its notes.
- The number of servers and chips.
- How the 115% was counted. The paper names only the chips and the baseline.
- When the share fell, when it was repaired, and what it is today.
- Cost, and how many users were refused.

## What others could and could not copy

**Could copy:** a lot. The transfer software has been open since November 2024, the store since March 2025. The scheduling rule is printed in the paper. Approaching.AI, a company that two of the paper's authors helped to start, says that it handles over a trillion tokens a day with [the open version](https://kvcache.ai/blog/mooncake-in-approaching-ai/) (company claim, grade C).

**Could not copy at once:** the Conductor itself, which was described and not released. Nor the long chats that make a store worth having.

**The limits today.** The notes of Moonshot's own newest model are about 6 times smaller than those of the test model for an average chat, and 16 times for very long texts. So a great store matters less. And its [July 2026 report](https://arxiv.org/abs/2607.24653) ties each session to one cluster, because the links between clusters are too slow. Shortage came back as well. On 19 July 2026 the company [stopped taking new subscribers](https://m.thepaper.cn/newsDetail_forward_33618490) (press, grade E).

## The lesson

Measure a cache over weeks, not over one hour. Speed up everything else, and the same memory must serve more users. It will find less.

The nearest semiconductor comparison is a chip that passes at one test corner and fails in the field at another. The comparison breaks on the cause. Here the corner moved because the rest of the system got better.

**Ask a seller:** what share of the input was found in the store last week, at the busiest hour?

## Related pages

- [Story: the cache as the center of the system](../breakthroughs/09-mooncake.md)
- [2.5 KV cache offloading](../cards/2.05-kv-cache-offloading.md)
- [2.11 Scheduling and cache-aware routing](../cards/2.11-scheduling-routing.md)
- [DeepSeek's inference system](02-deepseek-inference-system.md), which went straight to disks

## Sources

- [B] Qin et al. (2024-06-24, version 5 of 2026-10-08). Mooncake. <https://arxiv.org/abs/2407.00079>
- [B] Qin et al. (2025-02-25). FAST 2025. <https://www.usenix.org/system/files/fast25-qin.pdf>
- [B] Qin et al. (2025-10-23). ACM Transactions on Storage. <https://madsys.cs.tsinghua.edu.cn/publication/mooncake-a-kvcache-centric-disaggregated-architecture-for-llm-serving/ToS2025-Qin.pdf>
- [A] Published traces. <https://github.com/kvcache-ai/Mooncake/tree/e1ea5d31bb5e46ff2df9f90e7c2fbaf52fcdee8c/FAST25-release>
- [B] Moonshot AI (2026-07-27). Kimi K3 report. <https://arxiv.org/abs/2607.24653>
