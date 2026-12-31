# 2.18.7 RadixAttention and the price of a cached token

**Type:** breakthrough story 2.18.7 · **Checked:** 2026-12-30 · **Mechanism:** [card 2.3](../cards/2.03-prefix-caching.md) · **Reading time:** 8 minutes

> **In one sentence:** in December 2023 one engine stopped throwing its notes away, and within a year text that a model had seen before had its own line on the price list.

## The problem before

A business assistant starts every conversation with the same instructions, often thousands of words. A model reads them and takes notes, the [KV cache](../../part-1-foundations/1.3-kv-cache.md). When the answer was done, engines threw the notes away. The next customer paid for reading the same text again.

The most telling sentence stands in the PagedAttention paper of September 2023, from the same laboratory that would solve the problem. It says that vLLM does *not* keep notes between the rounds of a chat. They would take room from other requests.

## Who solved it

**Lianmin Zheng**, **Liangsheng Yin**, **Ying Sheng** and nine colleagues, most of them at Stanford, Berkeley and Shanghai Jiao Tong University. Their engine is SGLang. The [paper](https://arxiv.org/abs/2312.07104) is of 12 December 2023. Five of the authors had also signed the vLLM paper three months before.

Sheng came from another field, the checking of programs by proof. In early 2023 Sheng had led FlexGen, which ran a giant model on a single small chip by moving its parts to ordinary memory and disk. In a 2026 [interview](https://www.36kr.com/p/3926152549029761) Sheng calls FlexGen the first study and SGLang a kind of closing work (our translation).

Cheaper chat was not the stated aim. They were building a *language* for programs that call a model many times. Such programs repeat themselves constantly. The reuse turned up while they built the engine for it, they [wrote](https://www.lmsys.org/blog/2024-01-17-sglang/).

## The insight

![Before: three requests read the same instructions three times. After: the instructions are read once, kept in a tree, and three questions branch off.](../../assets/svg/radix-before-after.svg)

**Figure 1. Do not throw the notes away. Someone will ask the same thing again.** Source: schematic after SGLang, December 2023.

**Free memory can be lent.** Keep all notes in a tree that branches where texts differ. When a request comes, walk down the tree and reuse whatever matches. When room runs short, drop the oldest leaf. Nobody has to declare anything. If nothing repeats, it costs almost nothing: 0.2 of 74 seconds in one test.

## Why others had missed it

![Table. llama.cpp in June 2023 served one user. The PagedAttention paper of September 2023 shared only declared openings. Prompt Cache of November 2023 needed marks. Pensieve of 9 December 2023 kept one conversation. SGLang of 12 December 2023 found every match by itself.](../../assets/svg/radix-near-misses.svg)

**Figure 2. Five systems in seven months. Only the last found every match without being told.** Source: first versions and code history, 2023; the reading is ours.

**Others asked the caller to help.** One system wanted the operator to name the shared text. Another wanted marks in the prompt. Each request for help is a reason not to use it.

**Others kept too little.** llama.cpp compared a prompt only with the one before. Pensieve, three days earlier than SGLang, kept a single conversation.

## The original result

![Range of gains on eleven tests: 1.01 for long answers, 2.8 in the middle, 6.4 in the headline, one outlier at 30.](../../assets/charts/radix-result.svg)

**Figure 3. "Up to 6.4 times" is the good end of eleven tests.** Source: SGLang, version of June 2024, read from its figure, grade C.

Four conditions go with it.

- **The model was small:** 7 billion weights on one A10G chip.
- **The rival was an older vLLM**, 0.2.5. The authors chose it openly, because newer versions had begun to include the idea.
- **Not all of the gain is reuse.** The paper names two more causes: calls that run side by side, and forced text for fixed formats.
- **The 6.4 is a multiple-choice test**, with worked examples in front and one token as the answer. With long answers the gain was 1%. There is little to reuse when nearly all the time goes into writing.

In live use at Chatbot Arena, 52% of the input of one model and 74% of another was found in the tree, at low traffic.

## How it spread

![Timeline: paper in December 2023, SGLang in January 2024, vLLM's option in March, Google's price in May, DeepSeek and Anthropic in August, OpenAI in October 2024, Google's automatic version in May 2025, Groq and Fireworks in 2025, RadixArk's money in May 2026 and a consortium in November 2026.](../../assets/svg/radix-timeline.svg)

**Figure 4. The engines and the price lists moved side by side.** Source: `data/milestones.csv`, 2023 to 2026.

**In engines** it went fast. vLLM had it as an option after four months and as the default after fifteen.

**On price lists** it went even faster.

![Bar chart of launch prices for text seen before. Google 50% as announced, plus rent for storage. Moonshot by time and by call. DeepSeek 10%, automatic. Anthropic 10%, with 1.25 times for writing. OpenAI 50%, automatic.](../../assets/charts/radix-prices.svg)

**Figure 5. Five sellers in twenty weeks, with five different ideas of a price.** Source: price notes of 2024, in `data/prices.csv`. (Anthropic, one of the five, made the author of this page.)

**Who was first?** Google announced the first price and opened the first service. DeepSeek is often named instead. It was third. It was the first to make it automatic and free of storage fees.

**Did the prices come from this paper?** Many accounts say so, and we found no evidence. None of the five launch notes names SGLang. DeepSeek credits its own small notes ([story 2.18.1](01-attention-memory.md)). Moonshot had published its own store one week before its price. Google's first version had to be set up by hand, like the older vLLM design. A fair reading: the paper gave the method to the *open* engines, and the sellers got there in parallel.

## What it made obsolete

**Reading the same instructions for every customer.** Also a piece of the PagedAttention paper: vLLM once had its own way to share notes between branches of one request. The general method took over.

It changed how people write prompts, too. Fixed text goes first, and anything that changes goes last. A date at the top of the instructions, once harmless, can now make every request pay the full price.

## Who made money

**Buyers, above all.** A token seen before costs between 2% and half of the normal price at most sellers today. [Case 2.19.5](../case-studies/05-prompt-caching-pricing.md) does the arithmetic.

**The makers waited two years.** SGLang is hosted by LMSYS, a nonprofit. Some of its creators founded **RadixArk**, which carries the idea in its name. It raised $100 million at $400 million in May 2026. We found no revenue figure.

## What replaced or improved it

- **Room outside the chip.** Notes now go to ordinary memory and to disks, so they live for hours and not for minutes ([card 2.5](../cards/2.05-kv-cache-offloading.md)).
- **Routers that know who holds what** ([card 2.11](../cards/2.11-scheduling-routing.md)).
- **Saved states** for new models whose notes cannot be cut back to an earlier point.
- **Walls between customers.** A shared tree can reveal, by its speed, what others have asked. In 2025 a Stanford team published a test that found caches shared between customers at 7 of 17 sellers ([card 2.3](../cards/2.03-prefix-caching.md)).

One detail is open. The paper reports that a tree beats a simple table. A [test of 2026](https://arxiv.org/abs/2609.19657) with two other engines, vLLM and TensorRT-LLM, found the same share of reused text while everything fitted in memory, and 47% against 53% when it did not (grade C). SGLang was not in it.

## The semiconductor comparison

A set of masks costs a great deal to make once, and almost nothing to use again. But it serves only exactly the same design. One changed line, and a new set is needed. Prompts behave alike: change one word near the top, and everything after it must be read again.

It breaks on time. Masks last for years. These notes live for minutes, unless someone pays for more.

## Related pages

- [3.2 SGLang](../../part-3-frameworks/deep-dives/3.02-sglang.md), the engine today
- [2.3 Prefix caching](../cards/2.03-prefix-caching.md)
- [Prompt caching at API providers](../case-studies/05-prompt-caching-pricing.md)
- [PagedAttention and the birth of vLLM](04-pagedattention.md)
- [The cache as the center of the system](09-mooncake.md)

## Sources

- [B] Zheng et al. (2023-12-12, version of 2024-06). SGLang. <https://arxiv.org/abs/2312.07104>
- [C] LMSYS (2024-01-17). <https://www.lmsys.org/blog/2024-01-17-sglang/>
- [B] Kwon et al. (2023-09-12). <https://arxiv.org/abs/2309.06180>
- [A to E] Price notes of 2024: rows `b07-pr-…` in `data/prices.csv`
- [D] RadixArk (2026-05-05). <https://www.radixark.com/blog/radixark-launches-100m-seed>
