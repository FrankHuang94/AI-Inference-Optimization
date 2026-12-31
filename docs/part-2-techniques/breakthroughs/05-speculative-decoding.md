# 2.18.5 Speculative decoding, from first papers to multi-token prediction

**Type:** breakthrough story 2.18.5 · **Checked:** 2026-12-30 · **Mechanism:** [card 2.7](../cards/2.07-speculative-decoding.md) · **Reading time:** 8 minutes

> **In one sentence:** a way to write several words in the time of one was published with open code in 2018, lay almost unused for four years, and is now built into the largest models.

## The problem before

A language model writes one word at a time, and for each word it must read all its weights from memory. For a large model that can mean ["a tera-byte of data for each word"](https://research.google/blog/looking-back-at-speculative-decoding/), Google wrote later. The chip spends its time waiting, not calculating.

More chips hardly help. The next word depends on the last, so the words cannot be written side by side.

## Who solved it

![Table. November 2018: Google Brain and Berkeley check several words in one run, with a retrained model. 2021 and 2022: Peking University and Microsoft let the guess come from anywhere. November 2022: Google Research finds a rule with odds that keeps the output unchanged.](../../assets/svg/guess-three.svg)

**Figure 1. One idea, found in three pieces by three groups.** Source: first versions on arXiv, 2018 to 2022.

**2018.** Mitchell Stern, an intern from Berkeley at Google Brain, with Noam Shazeer and Jakob Uszkoreit, two of the authors of the Transformer. Their [paper](https://arxiv.org/abs/1811.03115) wrote translations three times faster. The code went into an open library a month later.

**2021 and 2022.** Xin Sun, Heming Xia and Tao Ge, at Peking University and Microsoft. They wanted grammar correction while you type.

**2022.** Yaniv Leviathan, Matan Kalman and Yossi Matias at Google. They had built *Duplex*, the assistant that makes phone calls. A post about it from 2018 says that when an answer cannot wait, the system uses ["faster approximations"](https://research.google/blog/google-duplex-an-ai-system-for-accomplishing-real-world-tasks-over-the-phone/). We found no source that links that to the later idea. The authors themselves name another model: processors that run ahead on a guess.

**2023.** Charlie Chen and colleagues at DeepMind found the same rule on their own and published it two months later.

## The insight

![Before: six words need six runs of the large model. After: a small model guesses, and the large one checks all guesses in one run, keeps four and corrects the fifth.](../../assets/svg/guess-before-after.svg)

**Figure 2. Checking several words costs about as much as writing one.** Source: schematic after Leviathan et al., November 2022.

**Checking is cheaper than writing.** If someone hands the model five words, it can check all five in one run. The memory is read once, not five times. So let a small, quick guesser run ahead.

The last piece was the *exact rule*. Models choose words by chance, with odds. The rule of 2022 says when to keep a guess and what to write instead, so that the odds of the final text do not change at all. With it, no training is needed, and even a poor guesser does no harm to the answer.

## Why others had missed it

They had it in their hands.

![Bar chart of citations of the 2018 paper by year in two databases: 19 and 16 in 2019, 4 and 5 in 2021, 27 and 21 in 2023, 107 and 92 in 2024, 210 and 255 in 2026.](../../assets/charts/guess-citations.svg)

**Figure 3. Five years early: how often the paper of 2018 was cited.** Source: `data/citations.csv`, read in December 2026.

**Google's second paper did not cite its first.** The first version of the 2022 work names only the grammar paper. The 2018 work from Google Brain is missing. It was added in the second version, in May 2023.

**It asked for a sacrifice.** In 2018 the speed needed a retrained model and cost some quality. With the model left alone, each run kept fewer than two words on average.

**The gains looked small.** The second group later wrote that modest speedups had left the approach dormant for years.

**Even in September 2023** the team behind Medusa, a well-known variant, [noted](https://www.together.ai/blog/medusa) that the method was not widely used, and called the 2018 paper an "underrated gem".

Our reading, not proven: in 2018 models were small. The pain was small, too.

## The original result

Google's test used a model with 11 billion weights on one chip, for one user. Twelve settings gave **1.4 to 3.4 times**. When the model always took its top word, it was 1.7 to 3.4. When it chose by odds, the case that needs the new rule, it was 1.4 to 2.6. DeepMind's, with 70 billion weights on 16 chips, gave 1.9 to 2.5 times. Both are grade C, because conditions are missing.

The catch was printed in the same paper. The method does [not help](https://arxiv.org/abs/2211.17192) when no spare computing power is available. A busy server has none. An outside test of a newer kind of guesser, with 128 requests at once on one H100, found 1.2 times ([card 2.7](../cards/2.07-speculative-decoding.md), grade A).

## How it spread

![Timeline: 2018 paper, grammar in June 2021, a separate guesser in March 2022, Google in November 2022, DeepMind in February 2023, Hugging Face in May 2023, Together AI in November 2023, vLLM in April 2024, Google's AI Overviews and DeepSeek V3 in December 2024, and Inco AI's money in December 2026.](../../assets/svg/guess-timeline.svg)

**Figure 4. Four quiet years, then most engines within about two years.** Source: `data/milestones.csv`, 2018 to 2026.

**Which product had it first?** Nobody can say. In December 2024 Google wrote that it had used it in a number of products, without dates. The first dated service that we found and that names its method is Together AI's, in November 2023.

**Then came a twist.** In April 2024 Meta trained a model to predict [several words at once](https://arxiv.org/abs/2404.19737). The aim was a *smarter* model. Speed was an extra. DeepSeek V3, in December 2024, says the same of its built-in guesser: it ["mainly aims to improve the performance"](https://arxiv.org/abs/2412.19437) of the model. The trick of 2018 came back as a method of training, and the speed came free.

## What it made obsolete

**Trading quality for speed.** In 2018 the fashion was models that write all words at once and make more mistakes. The 2018 paper compares itself with them. Hardly any large model for text took that road.

**Extra heads bolted onto a finished model**, as in Medusa. vLLM [removed them](../cards/2.07-speculative-decoding.md) in October 2026. Models now bring their own guessers.

## Who made money

![Four boxes. Google saves machines, amount not public. Together AI, co-authors of Medusa, cut large models to 0.90 dollars in November 2023. Inco AI, founded by the DFlash team, raised a 45 million dollar seed in December 2026. Xiaomi asks ten times its normal price for a fast tier, others two to four.](../../assets/svg/guess-money.svg)

**Figure 5. The authors of the idea are not the ones who earned from it.** Source: company posts, 2023 to 2026, grade D.

We found no sign that any author of the papers from 2018 to 2022 earned directly from the idea. The clearest business today is the **fast tier**. Xiaomi asks ten times its normal price for its fast version, and says that an earlier one used guessing. OpenAI, Anthropic (which made the author of this page), Moonshot and Fireworks ask two to four times. Their price pages do not say how they reach the speed.

## What replaced or improved it

- **Better guessers.** New ones propose a whole block of words at once ([card 2.7](../cards/2.07-speculative-decoding.md)).
- **Guessing by load.** The engine guesses more when the server is quiet and stops when it is full.
- **The input as the guesser**, when text is mostly copied. [Case 2.19.4](../case-studies/04-cursor-fireworks-speculative-edits.md) tells how that won, and why it is needed less today.

## The semiconductor comparison

It is the authors' own source. A processor guesses which way a program will go and works ahead. If the guess was wrong, it throws the work away.

It breaks on who pays. In a processor the units that work ahead would otherwise be idle. On a shared server they belong to the next customer. That is why speculation shines for one user and fades in a crowd.

## Related pages

- [2.7 Speculative decoding](../cards/2.07-speculative-decoding.md)
- [Cursor and Fireworks: speculative edits](../case-studies/04-cursor-fireworks-speculative-edits.md)
- [DeepSeek's inference system](../case-studies/02-deepseek-inference-system.md)
- [2.0 How inference got fast](../2.00-history.md)

## Sources

- [B] Stern, Shazeer and Uszkoreit (2018-11-07). <https://arxiv.org/abs/1811.03115>
- [B] Leviathan, Kalman and Matias (2022-11-30). <https://arxiv.org/abs/2211.17192>
- [B] Chen et al. (2023-02-02). <https://arxiv.org/abs/2302.01318>
- [C] Google (2024-12-06). Looking back at speculative decoding. <https://research.google/blog/looking-back-at-speculative-decoding/>
- [B] Gloeckle et al. (2024-04-30). <https://arxiv.org/abs/2404.19737>
- [B] DeepSeek-AI (2024-12-27). <https://arxiv.org/abs/2412.19437>
