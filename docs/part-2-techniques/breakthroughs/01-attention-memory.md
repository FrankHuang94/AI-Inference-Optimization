# 2.18.1 Shrinking attention memory

**Type:** breakthrough story 2.18.1 · **Checked:** 2026-12-30 · **Mechanism:** [card 2.2](../cards/2.02-efficient-attention.md) · **Reading time:** 8 minutes

> **In one sentence:** a model writes slowly because it must reread its notes for every word. Sharing the notes, then compressing them, then storing them in only a few layers made them a hundred times smaller.

## The problem before

A language model writes one token at a time. For each token it looks back at the whole text through *attention*, with several *heads* that each ask a different question. Every head kept its own notes on every earlier token. These notes are the [KV cache](../../part-1-foundations/1.3-kv-cache.md).

In 2019 one test showed the price. A small translation model needed **222 milliseconds to read** its whole input. Then it needed **47 milliseconds for each word** it wrote. The arithmetic was trivial. The time went into fetching notes from memory.

## Who solved it

**Noam Shazeer**, then at Google, wrote the [paper](https://arxiv.org/abs/1911.02150) of 6 November 2019 alone. Shazeer is one of the authors of the Transformer, the design whose cost it cuts.

**Joshua Ainslie** and colleagues at Google Research found the [middle way](https://arxiv.org/abs/2305.13245) in May 2023. The makers of the Falcon models reached it on their own at about the same time.

**DeepSeek** took another road in [May 2024](https://arxiv.org/abs/2405.04434). The paper credits Huazuo Gao and Wangding Zeng with the key ideas. The company's founder, Liang Wenfeng, said in an [interview](https://www.chinatalk.media/p/deepseek-ceo-interview-with-chinas) that a young researcher had looked at how attention designs evolved and wanted an alternative. A team then worked on it for months.

## The insight

![Before: eight heads and eight sets of notes, 47 milliseconds for each step. After: eight heads and one shared set, 3.9 milliseconds.](../../assets/svg/mem-before-after.svg)

**Figure 1. Many questions do not need many sets of notes.** Source: Shazeer, November 2019.

**2019: share.** The heads need different *questions*. They do not need different *notes*. Let all of them read one set. With eight heads, the notes shrink to an eighth, and each step took 3.9 milliseconds, not 47.

**2023: share in groups.** One set for all can hurt quality. One set for every four or eight heads keeps most of the gain and nearly all of the quality.

**2024: compress.** Do not make heads share. Store one short summary that all of them can unfold, each in its own way. DeepSeek calls it *latent attention*.

## Why others had missed it

The paper was public. For 27 months we find no large model that used it. Nobody wrote down why. Later papers and code show four obstacles. That they explain the delay is our reading.

**With short texts it hardly matters.** Google's own engineers wrote in [2022](https://arxiv.org/abs/2211.05102) that the gain did not show in one benchmark because the texts were too short.

**On many chips the saving disappeared.** Large models are cut over chips by head. With one shared set there is nothing to cut, so every chip kept a copy.

![Bar chart of the longest text for each request on 64 chips: 1,320 tokens with notes for each head, 660 with one shared set split the usual way, 43,000 with one shared set split a new way.](../../assets/charts/mem-split.svg)

**Figure 2. On many chips the saving vanished, until the work was split anew.** Source: Pope et al., November 2022, grade C.

**Nobody agreed on the loss of quality.**

![Pairs of bars for four tests. Google 2019: 27.7 and 27.5. AlphaCode 2022: 17 and 17.3. Meta 2023: 28 and 26.5. DeepSeek 2024: 45.2 and 37.9.](../../assets/charts/mem-quality.svg)

**Figure 3. Four makers, four answers.** Source: four papers, 2019 to 2024, grade C.

Google's first test found a small loss, AlphaCode none, Meta a clear one and DeepSeek a large one. Our reading: the harder the test and the smaller the shared set, the larger the loss.

**The software was not ready.** In July 2023 Fireworks, a seller of model access, wrote that fast versions were ["hard to find"](https://fireworks.ai/blog/multi-query-attention-is-all-you-need) in public engines. The code confirms it. vLLM 0.3, of January 2024, still copied shared notes out to all heads before it read a prompt.

## The original result

| Number | What it is | Grade |
|---|---|---|
| **12 times** faster writing, 2019 | A small model, 1,024 texts at once, one Google TPU v2 board with 8 cores. For the whole job 9 times | C |
| **12.8 times**, AlphaCode, 2022 | A code model that tried up to a million programs for each problem | C |
| **93% less cache**, DeepSeek-V2, 2024 | Against its previous large model. Compression gave 82%, storing in 6 bits the rest | C |

A warning about the last one. It is often quoted as the effect of latent attention alone ([card 2.2](../cards/2.02-efficient-attention.md)).

## How it spread

![Timeline from the paper of November 2019 over AlphaCode, PaLM, groups, Falcon and Llama 2 to DeepSeek-V2 in May 2024, the price war, Kimi K2 in 2025 and DeepSeek V4.1 Flash in September 2026.](../../assets/svg/mem-timeline.svg)

**Figure 4. Ignored for two years, common in four, squeezed again in 2024.** Source: `data/milestones.csv`, 2019 to 2026.

DeepMind's AlphaCode and Google's PaLM used it in early 2022. Open models followed in 2023: SantaCoder in January, [StarCoder](https://huggingface.co/blog/starcoder) with 15.5 billion weights on 4 May, and Falcon with 40 billion three weeks later.

**Where did it appear first?** Where writing was the whole cost. DeepMind's AlphaCode drew huge numbers of programs and kept the best. A model that writes a million drafts feels every millisecond.

## What it made obsolete

A full set of notes for each head. Epoch AI counted [open models](../cards/2.02-efficient-attention.md) in December 2026, and none of the new leading ones has it.

## Who made money

Nobody sold the idea. We found no license fee and no company built on it. **Buyers gained**, through prices.

DeepSeek-V2 went on sale in May 2024 at 1 yuan for a million tokens in and 2 yuan out. Fifteen days later Alibaba cut one price [by 97%](https://kr-asia.com/llm-prices-hit-rock-bottom-in-china-as-alibaba-cloud-enters-the-fray) (press, grade E). Many accounts credit latent attention for this price war. The founder's own words are more general: costs had fallen while the company explored new designs. V2 also had [experts](10-giant-moe.md), blocks of which each token uses only a few, and 8-bit weights, all at once.

**The clean link came in August 2024.** DeepSeek cut the price of text it had seen before from $0.14 to $0.014. Its [page](https://api-docs.deepseek.com/news/news0802/) gives the reason by name: ["the MLA architecture in DeepSeek V2"](https://api-docs.deepseek.com/news/news0802/). Small notes can be kept on cheap disks.

Shazeer's path crossed large sums, but not because of this paper. The company that Shazeer co-founded, Character.AI, licensed its technology to Google in 2024 for ["approximately $2.7 billion"](../case-studies/01-character-ai.md), and Shazeer went back to Google. In June 2026 Shazeer [said](https://www.thestar.com.my/tech/tech-news/2026/06/18/google-gemini-co-lead-noam-shazeer-to-join-ipo-bound-openai) that the next employer is OpenAI (press, grade E).

## What replaced or improved it

![Bar chart of numbers stored for each token: Llama 3.1 70B 163,840, DeepSeek-V2 34,560, DeepSeek V4.1 Flash 1,600.](../../assets/charts/mem-sizes.svg)

**Figure 5. A hundredfold in two years, most of it from storing notes in 4 layers of 40.** Source: published model settings, 2024 to 2026.

The first step in this picture is compression: 4.7 times. The second step, 22 times, comes from another idea. DeepSeek V4.1 Flash keeps growing notes in only 4 of its 40 layers. Each request also needs a fixed amount of short-range notes, which the picture leaves out.

**Reading only what matters.** The newest designs add one more idea: look up a chosen part of the notes, not all of them. None of the 20 most used open models of December 2026 uses latent attention alone. Several keep it as the storage under such a selection.

**The first idea came back.** DeepSeek V4, Mistral 5 and MiniMax M4 again use one shared set, but a wider one. MiniMax found that one head of 256 numbers does as well as two of 128. The 2019 design had been right, and too narrow.

## The semiconductor comparison

It resembles several processing units that share one register file, so that each does not carry its own copy. There is less wiring and less traffic, and now and then a conflict.

It breaks on one point. In hardware, sharing changes only the timing. Here the model must be trained again, and its answers change.

## Related pages

- [2.2 Efficient attention](../cards/2.02-efficient-attention.md)
- [1.3 The KV cache](../../part-1-foundations/1.3-kv-cache.md)
- [2.5 KV cache offloading](../cards/2.05-kv-cache-offloading.md), which small notes made cheap
- [Character.AI](../case-studies/01-character-ai.md), an early user

## Sources

- [B] Shazeer (2019-11-06). <https://arxiv.org/abs/1911.02150>
- [B] Pope et al. (2022-11-09). <https://arxiv.org/abs/2211.05102>
- [B] Ainslie et al. (2023-05-22). GQA. <https://arxiv.org/abs/2305.13245>
- [B] DeepSeek-AI (2024-05-07). DeepSeek-V2. <https://arxiv.org/abs/2405.04434>
- [C] Liang Wenfeng, interview of July 2024, in translation. <https://www.chinatalk.media/p/deepseek-ceo-interview-with-chinas>
- [B] DeepSeek (2024-08-02). Price note. <https://api-docs.deepseek.com/news/news0802/>
