# 2.19.1 Character.AI: redesigning the model and its cache

**Type:** case study 2.19.1 · **Checked:** 2026-12-30 · **Main sources:** the company's posts, grades C and D, and a sworn court filing, grade A · **Reading time:** 9 minutes

## The short version

- In June 2024 Character.AI told how it served more than 20,000 questions a second at **a 33rd of its cost of late 2022**. It designed the model, the cache and the product together.
- The parts add up. "More than 20 times" smaller notes is a floor for all but very short chats. For a long chat we get 50 to 75 times.
- Two later sources change the picture. In 2025 the company admitted a **measurable loss** on general tests. In 2026 a sworn filing showed that computing still cost more than the business earned.
- **Its lead over rivals was short.** Most of it, by our estimate, came from reusing old text. Two months later several rivals sold that, too.
- Google used the same ratio and the same window nine months later. The company itself gave the design up.

## The organization and its workload

Character.AI lets people chat with invented characters. Former Google researchers founded it in 2021. One of them, Noam Shazeer, had written the [2019 paper](../breakthroughs/01-attention-memory.md) on which the first step rests.

The [technical post](https://blog.character.ai/optimizing-ai-inference-at-character-ai-2/) of 20 June 2024 names two facts about the work. There were more than 20,000 questions a second. And the average message came with a history of **180 messages**. In ordinary chat traffic of the time, the middle conversation had two questions. The two figures are not counted the same way, but the distance is large.

(The post has moved, and its pictures are lost. A court approved the sale of the company's app in December 2026, so the address may disappear.)

## The constraint

A chat for fun has to be very cheap. A [second post](https://blog.character.ai/optimizing-ai-inference-at-character-ai/) of the same day claims that an hour of conversation cost the company less than one cent (company claim, grade D).

What fills the chip is not the model but the notes on each chat, the [KV cache](../../part-1-foundations/1.3-kv-cache.md). They decide how many people fit. And without a store of old notes, 180 messages would have to be read again for each new one.

## What they changed

![Diagram of six layers in four versions. The usual open model keeps eight sets of notes in each layer. Then one set in each layer, then five of six layers that forget early, then neighboring layers that share.](../../assets/svg/char-layers.svg)

**Figure 1. Three design choices, each on top of the one before.** Source: Character.AI, June 2024, simplified.

1. **One shared head.** Each layer keeps one set of notes, not eight.
2. **Windows.** Five layers in six look back only 1,024 tokens. Every sixth sees everything.
3. **Shared by neighbors.** Two to three layers use the same notes.
4. **Keep notes between messages** in ordinary memory, in a tree. A chat returns to the server that holds its notes. The company states a hit rate of 95%.
5. **Eight bits everywhere,** in weights, arithmetic and notes, trained that way from the start.

The first three had to be decided *before* the model was trained. That is the real point of the case. A finished model can be forced to forget, but then it answers worse on long texts. To work well, the window must be trained in.

## Techniques used

| Technique | Role here |
|---|---|
| [2.2 Efficient attention](../cards/2.02-efficient-attention.md) | Steps 1 to 3 |
| [2.3 Prefix caching](../cards/2.03-prefix-caching.md) and [2.5 Offloading](../cards/2.05-kv-cache-offloading.md) | Step 4 |
| [2.6 Quantization](../cards/2.06-quantization.md) | Step 5 |
| [2.11 Routing](../cards/2.11-scheduling-routing.md) | Each chat returns to its server |

## Results

| Claim | What is missing | Grade |
|---|---|---|
| Notes more than 20 times smaller | The model it is compared with, and the length of the chat | D |
| 95% found in the cache | Of tokens or of questions? | C |
| Cost down 33 times since late 2022 | How much is design, chips or prices | D |
| At least 13.5 times cheaper than leading services | Which ones | D |
| Less than one cent for an hour of conversation | How an hour is counted | D |
| Computing cost $13.8 million a month, late 2024 | Training and serving are not split | A, sworn |

**An outside team tested two of the three steps.** About three months later engineers, most of them at Databricks, trained [small models](https://arxiv.org/abs/2409.15012) with windows and shared layers. On long texts one was 1.95 times faster on the same chip (grade C). It equaled the plain model on common sense and knowledge, and lost on reading comprehension.

**The company corrected itself.** In June 2024 it wrote that the smaller notes came without a loss of quality. In [November 2025](https://blog.character.ai/inside-kaiju-building-conversational-models-at-scale/) it wrote that a single shared head has a "measurable, negative impact" on some general tests, and that its own team had seen it too. It had judged the saving worth it. For chats with invented characters that may well be right.

## Checking the arithmetic

**Does "more than 20 times" follow? Yes, as a floor.** One shared head gives 8 times. Sharing between layers gives 2 to 3 times. Eight times 2.5 is already 20, with nothing from the windows.

![Range chart of how many times smaller the notes become: 16 to 24 at 1,024 tokens, 43 to 64 at 4,096, 50 to 75 at 5,600, 59 to 89 at 8,192, 83 to 125 at 32,768.](../../assets/charts/char-size.svg)

**Figure 2. True for a short chat, and too modest for a long one.** Source: `scripts/calc/character_ai.py`, December 2026.

These factors may be multiplied, because each divides the same thing, the size of the notes. They say nothing about speed. The length of the chat carries the result.

**A fifth of Google Search?** The post compares its 20,000 questions a second with an outside estimate of 105,000 searches. That gives 19%. Google's own figure of March 2025, over 5 trillion a year, gives 13%. A search and a line of chat are different work in any case.

**The cost claims do not quite agree.** One post says 13.5 times cheaper. The example in the other gives 13.0. Rounding can explain it.

**How much of the 13.5 was reuse?** In June 2024 the large services charged the full price for text they had seen before, except for a new option at Google. In August DeepSeek and Anthropic began to sell it at about a tenth.

![Two bars. In June 2024, 13.5 times cheaper than a rival. With Anthropic's cached prices of August 2024, 3.6 times by our model.](../../assets/charts/char-cost.svg)

**Figure 3. Most of the lead over rivals could be bought two months later.** Source: Character.AI, June 2024, grade D; our model with a rival's prices of August 2024.

This is our estimate. The rival is Claude 3 Haiku, a small model made by Anthropic, which also made the author of this page. We assume that 95% of its input is found in the cache. The lengths, 5,600 tokens in and 140 out, come from a test of January 2026.

**Did it pay?** The company filed for bankruptcy on 12 October 2026. Its chief executive's [sworn declaration](https://cases.stretto.com/public/x936/14939/PLEADINGS/1493910132680000000119.pdf) gives figures that few AI companies ever show.

![Pairs of bars in million dollars a month. Second half of 2024: revenue 0.6, computing 13.8. 2025: 2.0 and 10.0. August 2026: 5.3 and 7.0.](../../assets/charts/char-bill.svg)

**Figure 4. Computing got cheaper, and still cost more than the business earned.** Source: sworn declaration, October 2026, grade A. Revenue of 2024 is the average of the year.

**It would be wrong to say that computing caused the bankruptcy.** The filing names several reasons: constant trouble with profitability, the price of talent and computing, lawsuits, an investigation by 46 states and territories, and investors who stayed away because of the legal risk.

## What was not disclosed

- The number of layers, and the chips.
- Whether 20,000 a second is an average or a peak.
- Which services the 13.5 refers to.
- How the 33 times divides between a better design, better chips and lower prices.
- Quality scores of the old model against the new one.

## What others could and could not copy

![Timeline: Shazeer's paper in 2019, Google's first cached price in May 2024, the company's post in June 2024, its own kernels in November 2024, Gemma 3 with the same ratio in March 2025, the switch to open models in August 2025, the description of the retired design in November 2025, AMD chips in January 2026, bankruptcy in October 2026.](../../assets/svg/char-life.svg)

**Figure 5. A design that others kept, and its owner gave up.** Source: `data/milestones.csv`, 2019 to 2026.

**Could copy: all of it.** Google's open model [Gemma 3](https://arxiv.org/abs/2503.19786), of March 2025, has five window layers for each full one, and a window of 1,024 tokens. Those are Character.AI's numbers. Google had licensed the technology and rehired the founders seven months before, for ["approximately $2.7 billion"](https://cases.stretto.com/public/x936/14939/PLEADINGS/1493910132680000000119.pdf). The report on Gemma does not mention the company. We state the match. We found no proof of a cause.

**Could not copy: the fit.** The model, the cache and the product suited each other. Long chats that return to one server are ideal for reuse. A company that rents a finished model gets the reuse, and not the rest.

**The company could not keep it either.** The design lived in its own training. The founders left in August 2024, and it stopped training large models of its own. From 2025 it tuned open ones. The filing counts this among its savings, next to cheaper chips. The company's [post](https://blog.character.ai/breaking-news-our-open-source-models-are-a-lot-of-fun/) gave another reason: users stayed 22% longer. The open models stored far more for each token than the old design.

## The lesson

An advantage in the design of a model leaves with the people who train models. And making an hour of chat cost a cent does not help if the hour earns less.

The nearest semiconductor comparison is a chip company with its own factory that goes fabless. It gains choice and loses the fit between product and process. The comparison breaks on time. A process takes years to rebuild. An outside team had a small model with two of the three ideas in three months.

## Related pages

- [Shrinking attention memory](../breakthroughs/01-attention-memory.md)
- [2.2 Efficient attention](../cards/2.02-efficient-attention.md)
- [Prompt caching at API providers](05-prompt-caching-pricing.md)
- [Moonshot and Mooncake](03-moonshot-mooncake.md), another chat service with long histories

## Sources

- [C] Character.AI (2024-06-20, moved 2025-08-07). <https://blog.character.ai/optimizing-ai-inference-at-character-ai-2/>
- [D] Character.AI (2024-06-20). Short version. <https://blog.character.ai/optimizing-ai-inference-at-character-ai/>
- [C] Character.AI (2025-11-07). Inside Kaiju. <https://blog.character.ai/inside-kaiju-building-conversational-models-at-scale/>
- [A] Declaration of the chief executive (2026-10-13), case 26-11603. <https://cases.stretto.com/public/x936/14939/PLEADINGS/1493910132680000000119.pdf>
- [C] Rajput et al. (2024-09-23). MixAttention. <https://arxiv.org/abs/2409.15012>
- [B] Google (2025-03-25). Gemma 3. <https://arxiv.org/abs/2503.19786>
