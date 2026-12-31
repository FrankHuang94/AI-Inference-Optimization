# Conversation guide

**Type:** reference · **Checked:** 2026-12-31 · **Question:** how do I follow, and steer, a talk about AI inference with an engineer, a founder, a cloud seller, a buyer or an investor? · **Reading time:** 8 minutes

## The short version

- **One question opens nearly every door:** "At what speed for each user, and against what?" It sorts sellers from engineers in a minute.
- **Say the plain word, then the trade word.** "Reading, what you call prefill." Nobody minds, and everybody knows that you mean the same thing.
- **Numbers without a date are gossip.** Prices, ranks and speeds in this field are out of date within weeks.
- **Asking "what would make this fail?" shows more knowledge than any term of art.**

(Conflict note: Anthropic made the author of this page. Its tool Claude Code is behind number 3 below.)

## Two minutes, in plain words

This is the whole field, short enough to say aloud.

> A language model does two jobs. It reads your text, then it writes the answer, a word at a time. Reading needs arithmetic. Writing needs fast memory. To avoid reading twice, the model keeps notes. The notes fill the chip.
>
> A chip is cheap for each answer only if many people share it. But sharing makes it slower for each of them. So there is a curve between speed and cost, and every seller picks a point on it.
>
> The best known tricks do one of four things. They reuse notes, use smaller numbers, guess ahead, or put each job on the right machine. Most are free in open programs such as vLLM and SGLang.
>
> So the technique alone is rarely the business. The business is running it well for customers, or owning the chip, the model or the customer.

![Three drawings for a napkin. One, a falling curve: fast for few on the left, cheap for many on the right. Two, reading and writing as two boxes with notes between them. Three, a chain of five sellers with what is left of 100 dollars of their own sales: application not published, one case from near zero to 58 before research and sales; host not published, cloud 6, chip maker 67, memory maker 72 to 83.](../assets/svg/talk-napkin.svg)

**Figure 1. Three drawings that carry most conversations.** The third shows operating margins of autumn 2026. Only the application is a gross margin, by its own count. Source: this repo, after pages 1.1, 1.4 and 5.3, December 2026.

## Twelve sentences you will hear

| Someone says | What it means | Ask back | More |
|---|---|---|---|
| "We are three times faster." | At one point of a curve, against something | "At what speed for each user? Against which version, on how many chips?" | [0.3](../part-0-start-here/0.3-reading-performance-claims.md) |
| "Up to ten times cheaper." | The best of many tests, often where the old side breaks down | "What is the middle result? What does my kind of traffic get?" | [3.15](../part-3-frameworks/3.15-comparison-guide.md) |
| "Our cache hit rate is 95%." | Most text had been read before. Agents make that easy | "Counted by requests or by tokens? What do the misses cost?" | [2.19.6](../part-2-techniques/case-studies/06-coding-agent-traffic.md) |
| "We run in 4 bits without loss." | The short tests did not notice | "Which long tests? Was the model trained for 4 bits?" | [2.6](../part-2-techniques/cards/2.06-quantization.md) |
| "Speculative decoding doubles our speed." | True for few users and easy text | "And at full load?" | [2.7](../part-2-techniques/cards/2.07-speculative-decoding.md) |
| "We split prefill and decode." | Reading and writing on separate machines | "What happens on a day with unusually long prompts?" | [2.8](../part-2-techniques/cards/2.08-prefill-decode-split.md) |
| "Our kernels are our own." | Hand work, or by now machine work | "How long did the last lead hold before the open engines caught up?" | [4.5.4](../part-4-companies/comparisons/04-private-vs-open-engines.md) |
| "GPUs are at 90% use." | Something ran on them 90% of the time. It may have been waiting | "What share of paid hours produced tokens that somebody paid for?" | [5.1](../part-5-economics/5.1-cost-per-token.md) |
| "We are at a billion in run rate." | One month or quarter, times twelve or four | "Which month? Contracts or use? Gross, or after the cloud's share?" | [4.6.1](../part-4-companies/case-studies/01-valuations.md) |
| "Our margin is 70%." | Of something | "After which costs? Free users, training, depreciation?" | [5.3](../part-5-economics/5.3-margins.md) |
| "We support every new model on day one." | A special package runs. Repairs follow for weeks | "When did the last repair that changed answers reach a stable release?" | [3.19.5](../part-3-frameworks/case-studies/05-day-zero-support.md) |
| "It is open source." | The code can be read. Perhaps not the best part of it | "Which license? What do you keep back? Who may merge changes?" | [4.6.2](../part-4-companies/case-studies/02-open-source-to-company.md) |

## Who cares about what

![Grid of five partners. Engineer: opens with the traffic, listen for a trade-off, worry if only one number comes. Founder: what customers replace, listen for renewals, worry if the answer is a benchmark. Seller of machines: hours that are paid, listen for contracts by length, worry if use is not defined. Buyer: what went wrong last time, listen for a date, worry if nobody checks answers. Investor: which cost is in the margin, listen for a definition, worry if run rate stands alone.](../assets/svg/talk-people.svg)

**Figure 2. The same subject, five different openings.** Source: this repo, our reading, December 2026.

**An engineer** likes problems, not praise. Good openings: "What does your traffic look like?" "What was the last fault that took you days?" "What did you try that did not work?" Real answers name a trade-off. If you hear only one number, the talk is about marketing.

**A founder** knows the market story by heart. Ask what customers used before, and what they would use if the firm closed tomorrow. Ask which part of the work could be copied by a free engine within half a year. A strong founder names the part without being pressed.

**Somebody who rents out machines** thinks in paid hours. Ask how many of the hours are sold for a year or longer, what an hour of an older chip brings today, and who bears the empty nights.

**A buyer** of inference has been hurt before. Ask what went wrong, who noticed, and how long it took. Ask how they would find out if the answers became slightly worse.

**An investor** compares firms. Ask which costs are inside the margin, and which month stands behind the run rate.

## Words with two meanings

| Word | Meaning one | Meaning two |
|---|---|---|
| Kernel | A small program for one calculation on a chip | The core of an operating system |
| Router | Sends a request to a server that has its notes | Chooses which model shall answer. Or, inside a model, picks the experts for a word |
| Throughput | Work of a whole server | Speed of one user's text, used wrongly |
| Latency | Time to the first word | Time between two words, or of the whole answer |
| Utilization | Share of time in which anything runs | Share of the arithmetic that is really used |
| Triton | OpenAI's language for kernels | NVIDIA's model server |
| Foundry | A chip factory | Microsoft's shop for models |
| Open | You can download the weights | You can also read the code and the training data |
| Revenue | Earned in the period, by accounting rules | One good month times twelve |

## Ten numbers worth knowing

They are easier to remember as a story: how a request spends its time, what sharing brings, and what the tricks add. All are the state of December 2026, from tests of 2025 and 2026.

1. **96%.** The share of time that writing takes for one long question on an idle server ([0.2](../part-0-start-here/0.2-life-of-one-request.md)).
2. **21 and 12.** On one measured machine 256 users at once brought 21 times the work, and each stream was 12 times slower ([1.4](../part-1-foundations/1.4-batching-speed-cost.md)).
3. **291 to 1.** What a coding agent reads for each token that it writes, in a public trace of Claude Code and Codex of September 2025 to July 2026 ([2.19.6](../part-2-techniques/case-studies/06-coding-agent-traffic.md)). On the marketplace OpenRouter it is 94 to 1 ([1.5](../part-1-foundations/1.5-workloads.md)).
4. **2% to 50%.** What a cached token costs, compared with a new one, at the sellers that give a discount ([2.19.5](../part-2-techniques/case-studies/05-prompt-caching-pricing.md)).
5. **1.2 to 2 times.** The usual gain from guessing ahead under load. Famous figures are higher ([2.7](../part-2-techniques/cards/2.07-speculative-decoding.md)).
6. **1.6 to 2 times.** The usual gain from half the bits, when half the chips are enough as well ([2.6](../part-2-techniques/cards/2.06-quantization.md)).
7. **1.5 times.** The typical gap between vLLM and SGLang on one server. Either can win ([3.15](../part-3-frameworks/3.15-comparison-guide.md)).
8. **1.46 times.** What a newer version of the same engine brought on the same chip after 7 to 14 months ([3.15](../part-3-frameworks/3.15-comparison-guide.md)).
9. **47 sellers.** So many offered one open model 16 days after its release. Among ordinary offers the dearest asked 23 times the price of the cheapest for new text. A fast one asked 32 times ([4.1](../part-4-companies/4.01-market-map.md)).
10. **One in seventeen.** The share of machine-written kernels that passed their tests and were still unsafe, in a study by NVIDIA ([2.16](../part-2-techniques/cards/2.16-ai-written-inference.md)).

## Eight things better not said

- **"The cost of a token is…"** There is a curve, not a cost.
- **"Two times and three times make six."** Gains that attack the same delay overlap ([2.17](../part-2-techniques/2.17-how-techniques-combine.md)).
- **"vLLM invented continuous batching."** A Korean team did, with Orca. A paper on older networks had the idea four years earlier ([2.18.2](../part-2-techniques/breakthroughs/02-continuous-batching.md)).
- **"NVIDIA bought Groq."** It paid for a license and hired people. The company stayed behind ([4.8](../part-4-companies/4.08-deals.md)).
- **"NVIDIA owns Hugging Face."** It has agreed to buy it. The deal was not closed on 31 December 2026 ([4.8](../part-4-companies/4.08-deals.md)).
- **"Prices only fall."** In 2026 chip rents rose, and some old models became dearer ([5.2](../part-5-economics/5.2-prices.md)).
- **"DeepSeek earns 545%."** That was profit divided by the rent of chips, for one day. It counted every token at the list price of the dearer model, free use included. DeepSeek itself said that real sales were much lower ([2.19.2](../part-2-techniques/case-studies/02-deepseek-inference-system.md)).
- **"AI writes all that now."** It writes kernels that run in real services, and it still loses where experts have polished for years. The largest claim, GPT-Ada, has no public code ([6.2](../part-6-synthesis/6.2-ai-written-optimization.md)).

## If you are lost

Three sentences help at any point. "Where does the time go in your case?" "Which of these did you measure yourselves?" And: "Suppose that it stops working on Friday night. Who notices, and how?"

## Related pages

- [One hundred diligence questions](../part-6-synthesis/6.4-diligence-questions.md), by type of company, with strong and evasive answers
- [Glossary](glossary.md) · [fast path](fast-path.md) · [the nine answers on one page](../part-6-synthesis/6.5-nine-answers.md)

## Sources

- The pages linked in each line, with their own sources and grades
- The advice on how to talk is this repo's own, without a source
