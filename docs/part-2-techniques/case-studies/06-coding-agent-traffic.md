# 2.19.6 Coding-agent traffic: what 52 people's agents really sent

**Type:** case study 2.19.6 · **Checked:** 2026-12-30 · **Main source:** a public trace, recounted by us, grade A; costs are a model with list prices · **Reading time:** 10 minutes

> Claude Code, made by Anthropic, is one of the two tools in this trace. Anthropic also made the author of this page.

## The short version

- A coding agent sends its whole history with every step. In a public trace of real work it **read 291 tokens for every one it wrote**.
- Suppose that every call had gone to a model at $2.00 for a million tokens, such as Claude Sonnet 5.6 or GPT-6.2 Sol. Then the sessions of 52 people would have cost $232,000 without a cache and $27,000 with it: **8.5 times less**. At the prices of the models they really used it is $549,000 and $88,000, or **6.2 times**.
- Studies report hit rates from 90% to 98%. One data set gives anything from **83% to 99%**, depending on what is averaged.
- **3% of the calls cause 56% of the new reading.** They come after a pause of more than five minutes, when the notes have often been thrown away.
- So the number to watch is not the hit rate. It is the misses, and the clock behind them.

## The organization and its workload

The [trace](https://huggingface.co/datasets/UW-SyFI/TraceLab) comes from a systems laboratory at the University of Washington. It is made from the logs that two coding agents, Claude Code and OpenAI's Codex, write on their users' own machines. All text was removed. The [paper](https://arxiv.org/abs/2606.30560) of June 2026 covers 43 people. A later release has 52 people and 8,041 usable sessions. We counted that one.

| Our count | Middle | One in ten above | Average |
|---|---|---|---|
| Calls in a session | 16 | 146 | 83 |
| Tokens read in a call | 132,140 | 338,782 | 171,645 |
| Of these, new | 1,045 | 6,965 | 7,526 |
| Tokens written in a call | 249 | 1,332 | 589 |

As a check, we first repeated the paper's own numbers on the older part of the data. We get 95.8% from the cache, against 95.7% printed.

**Who are these people?** The paper says only that the data comes from "our own day-to-day use". We take them to be mostly researchers who build such systems, not average developers.

## The constraint

![Diagram. An agent on a laptop sends the whole history to the seller's model and gets a few words back. The seller stores notes that are thrown away after 5 or 30 minutes. After a tool, the next call comes in 1.1 seconds. After a person, it may come after 2 or 20 minutes.](../../assets/svg/traffic-loop.svg)

**Figure 1. Every call sends the whole history. A clock decides what it costs.** Source: TraceLab v0.0.2, July 2026, our count.

The seller keeps *notes* on what it has read, the [KV cache](../../part-1-foundations/1.3-kv-cache.md). They take much memory, so they are thrown away after a while. Anthropic keeps them for 5 minutes, or for one hour at a higher price. OpenAI has promised at least 30 minutes for its newer models since July 2026, and nothing for the older ones.

A tool answers in about a second. A person takes two minutes in the middle case, and one time in ten almost 17 or more. That is where the notes get lost.

## What they changed

Nobody changed anything here. The laboratory measured. So we did the changing: we replayed the same sessions under different rules. The rule is simple. After a pause longer than the limit, everything is read again. Otherwise only the new part is.

![Bar chart in dollars for all sessions: no cache 232,269; notes for 1 minute 58,098; 5 minutes 33,457; cache hits as recorded 27,350; 30 minutes 23,222; one hour with dearer storing 25,995; forever 20,282.](../../assets/charts/traffic-bills.svg)

**Figure 2. What the lifetime of the notes is worth.** Source: `scripts/calc/agent_traffic.py`, December 2026, a replay in which every call goes to a model at $2.00 for a million new tokens and $0.10 for cached ones.

Even one minute saves three quarters. From 5 minutes to one hour, the bill falls by another 22%, although storing costs 60% more. But for four sessions in five the hour is *dearer*, because they are short. The long fifth carries the money.

## Techniques used

| Technique | Role here |
|---|---|
| [2.3 Prefix caching](../cards/2.03-prefix-caching.md) | The whole subject |
| [2.5 Offloading](../cards/2.05-kv-cache-offloading.md) | What lets a seller keep notes for longer |
| [2.11 Cache-aware routing](../cards/2.11-scheduling-routing.md) | Sends the next call to the server that holds the notes |
| [2.12 Model routing](../cards/2.12-model-routing-cascades.md) | A change of model in mid-session loses all notes |

## Results

| Claim | Conditions | Grade |
|---|---|---|
| 95.6% of all input came from the cache | 52 people, two tools, September 2025 to July 2026, as recorded in the logs | A |
| 8.5 times lower cost over all sessions, 4.8 times for the middle one | As if all calls had used one model at $2.00; December 2026 | A for tokens; the cost is a model |
| 6.2 times lower cost over all sessions | List prices, December 2026, of the models used; surcharges for long prompts left out | A for tokens; the cost is a model |
| Cost under five lifetimes | Our replay with one simple rule | Model |
| 56% of new tokens after 3% of the calls | Pauses above five minutes | A |

**One data set, many hit rates.**

![Bar chart of hit rates in one data set: the middle call 99%, all tokens after a tool 98%, all tokens 96%, the average call 94%, the middle session 91%, the average session 84%, all tokens after a person 83%.](../../assets/charts/traffic-rates.svg)

**Figure 3. The definition alone moves the number from 83% to 99%.** Source: TraceLab v0.0.2, July 2026, our count, grade A.

This explains most of the disagreement in print. Microsoft's study of GitHub Copilot says 90%, which is an average of calls within one turn. The same paper gives 98% for the middle call. Another service says 97%, but counts only requests that report their cache at all.

**The misses come from a few long pauses.**

![Pairs of bars by the pause before a call. First call: 1% of calls, 2% of new tokens. Up to one minute: 89% and 36%. One to five minutes: 7% and 6%. Over five minutes: 3% and 56%.](../../assets/charts/traffic-pauses.svg)

**Figure 4. A few long pauses cause most of the new reading.** Source: TraceLab v0.0.2, July 2026, our count, grade A.

A pause runs from the end of one answer to the start of the next call. One forgotten loop, described below, is part of this. Without it the share after long pauses is 51%, not 56%.

**The clock is visible from outside.**

![Line chart of the share of calls that lose more than half of their notes. Claude Code: about 2% to 4% until five minutes, then 32% and more. Codex: 7% to 10%, rising slowly to 16%.](../../assets/charts/traffic-cliff.svg)

**Figure 5. One seller's clock is visible from outside.** Source: TraceLab v0.0.2, July 2026, our count, grade A.

With Claude Code there is a cliff at five minutes. With Codex there is a slope. Four fifths of its tokens went to models older than GPT-5.6, for which OpenAI promised no lifetime at all.

**One session shows the mechanism.** It had 44 calls in 29 minutes. At $2.00 for a million tokens it costs $1.26 instead of $7.04. In the middle the person paused for 17 minutes. The next call cost 19 cents, not 2.

**And one loop shows the danger.** One session sent one of two short messages about every nine and a half minutes, for almost ten days. That is just too late for a five-minute clock. At $2.00 for a million tokens it would cost **$1,436**. Had the notes lived, the calls after those pauses would have cost $68 instead of $1,323. At today's price of the model it used, Claude Opus 4.8, the loop costs about $3,800. That it was a forgotten loop is our reading of the timing.

## Checking the arithmetic

**A second data set agrees.** SemiAnalysis, an analyst firm, [published](https://inferencex.semianalysis.com/) 393 recorded sessions of its own staff. Under the same five rules, the two sets give the same reuse within one point. The people differ, and so does the method. But both contain Claude Code, and the replay rule is ours in both cases.

**What carries the result?**

- *The lifetime.* It moves the bill from $58,000 to $20,000.
- *The price of cached text.* The models in the trace ask a tenth of the normal price for it. Newer ones ask a twentieth, and Claude Fable 5.2 a fortieth.

![Stacked bars of the bill. Models in the trace: new 31%, cached 59%, written 11%. Newer models at a twentieth: 46%, 40%, 14%. At a fortieth: 57%, 25%, 18%.](../../assets/charts/traffic-parts.svg)

**Figure 6. Cheaper reuse made the misses the expensive part.** Source: `scripts/calc/agent_traffic.py`, December 2026.

The paper's headline was that *cached* text makes up about 60% of the cost. For the models in the trace that still holds at today's prices. On the newer models, which ask a twentieth, *new* text becomes the largest part.

- *A few people.* The record holds 665,186 calls of 52 people in ten months, about 1,300 for each person and month. But five of the 52 make 60% of the bill. The top 1% of sessions make 46%.

**These are not real invoices.** Most such tools are sold as flat plans. The dollar figures show what the tokens would cost at list price.

## What was not disclosed

- Who the people are, beyond a hint in the paper, and how many shared a project.
- What they paid, and whether a flat plan changed their habits.
- Whether the work was any good.
- Which sessions used the one-hour option.
- No seller publishes whole sessions of its own coding agent. Moonshot, Alibaba and Microsoft have published lists of single requests ([case 2.19.3](03-moonshot-mooncake.md)).

## What others could and could not copy

**Could copy,** with the logs on their own machines:

- *Look at pauses, not at averages.* The table behind Figure 4 takes an afternoon.
- *Choose the lifetime by the kind of session.* Long work deserves the hour. Short work does not.
- *Keep loops inside the limit.* A program that waits for something should call every four minutes, or not at all.
- *Keep the notes warm.* A tiny call every few minutes costs little. In our replay it does slightly better than the paid hour. Sellers may change their rules, so test it.

**Could not copy:** the seller's clock, and the habits of people.

## The lesson

Ask for the *miss* rate, and for the reason. From 96% to 98% sounds small. It cuts the new reading in half.

The nearest semiconductor comparison is the refresh of a memory chip. A DRAM cell forgets unless it is refreshed in time, and refreshing is cheap next to losing the data. It breaks twice. A chip refreshes itself, while here each refresh is a paid call. And lost notes can be rebuilt, at a price.

## Related pages

- [2.3 Prefix caching](../cards/2.03-prefix-caching.md)
- [Prompt caching at API providers](05-prompt-caching-pricing.md), on the price lists
- [1.5 Workloads](../../part-1-foundations/1.5-workloads.md)
- [Reasoning models and agents](../breakthroughs/11-reasoning-agents.md)

## Sources

- [A] TraceLab v0.0.2 (2026-07-24), CC BY 4.0. <https://huggingface.co/datasets/UW-SyFI/TraceLab>
- [B] Zhu et al. (2026-06-29). TraceLab. <https://arxiv.org/abs/2606.30560>
- [A] AgentX v1.0, SemiAnalysis (2026-06-21), Apache 2.0. <https://inferencex.semianalysis.com/>
- [B] Microsoft Research (2026-08). GitHub Copilot traces. <https://www.microsoft.com/en-us/research/wp-content/uploads/2026/08/ghcp_traces-6.pdf>
- [B] Anthropic. How long Claude Code keeps its cache. <https://code.claude.com/docs/en/prompt-caching>
- Arithmetic: `scripts/calc/agent_traffic.py` with `data/calc/agent_traffic.json`
