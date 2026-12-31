# 2.18.3 FlashAttention

**Type:** breakthrough story 2.18.3 · **Checked:** 2026-12-30 · **Mechanism:** [card 2.1](../cards/2.01-kernels-compilers-graph.md) · **Reading time:** 9 minutes

> **In one sentence:** in May 2022 a team around two doctoral students moved less data instead of calculating less, and made attention several times faster without changing its answer.

## The problem before

*Attention* compares every word of a text with every other. For 1,024 words that is a table of a million scores for each head. A chip can calculate them quickly. But it wrote the table to its large memory and read it back, again and again. One training step for 64 such texts, with 16 heads each, moved **40 GB** in this way. The new method moved 4.4.

An NVIDIA A100 has two kinds of memory. The large one moves 1.5 TB a second. A tiny one on the chip itself moves 19 TB. The usual software used the slow one.

## Who solved it

**Tri Dao** and **Daniel Y. Fu**, doctoral students at Stanford, with **Stefano Ermon** and **Christopher Ré** there and **Atri Rudra** at the University at Buffalo. The [paper](https://arxiv.org/abs/2205.14135) appeared on 27 May 2022, with working code.

They had tried the other way first. Seven months earlier, three of the five published [Scatterbrain](https://arxiv.org/abs/2110.15343), a method that *approximates* attention. In a [podcast](https://www.latent.space/p/flashattention) of 2023 Dao tells what changed. People who trained large models did not use such methods. They calculated less and were no faster, which "was surprising to me at the time". Dao credits long talks with systems engineers for the change of direction.

## The insight

![Before: the chip writes a full table of scores to its large memory and reads it back several times. After: it works tile by tile in a tiny fast memory and never writes the table.](../../assets/svg/flash-before-after.svg)

**Figure 1. The same answer, with far less carrying.** Source: FlashAttention paper, May 2022, simplified.

**Count the bytes that move, not the sums.** Cut the table into tiles that fit into the tiny memory. Finish one tile, keep a short running result, throw the tile away. The full table is never written down. The method even does slightly *more* arithmetic.

## Why others had missed it

![Table. Dozens of papers on shortcuts from 2019 to 2022. NVIDIA's trick of May 2018 works through a row of scores piece by piece. NVIDIA's joined kernel of April 2021 stopped at 512 tokens. Scatterbrain of October 2021 was still an approximation. Google's low-memory attention of December 2021 was not written for the tiny memory. FlashAttention joined the pieces.](../../assets/svg/flash-near-misses.svg)

**Figure 2. Two camps, each with half of the answer.** Source: papers and code, 2019 to 2022; the reading is ours.

**The AI side counted calculations.** The paper says that earlier work focused on them and tended to ignore the cost of memory. The warning was already in print. A Google [survey](https://arxiv.org/abs/2009.06732) had said that many "efficient" models can be slower on the clock.

**The systems side stopped one step short.** Engineers knew how to join several steps into one *kernel*, a small program that runs on the chip. But one step in attention needs a whole row of scores, and there most of them gave up. The key was four years old. In May 2018 two NVIDIA engineers, Maxim Milakov and Natalia Gimelshein, had shown how to [work through a row piece by piece](https://arxiv.org/abs/1805.02867). Dao says plainly that "a lot of the ideas were already there".

**The tools hid it.** PyTorch gave its users no say over which memory was used.

Shortcuts were not always slower or worse. In the paper's own test, one was 2.5 times faster than plain attention and lost quality. Another was 2.3 times faster and lost none. FlashAttention was 2.4 times faster with the exact answer. The authors' own shortcut, built on top of it, reached 2.8.

## The original result

![Bar chart of gains: 7.6 times for one attention step, 3.5 for training GPT-2 against Hugging Face code, 1.74 against NVIDIA's Megatron, 1.27 in a PyTorch test, 1.15 for BERT against NVIDIA's record.](../../assets/charts/flash-numbers.svg)

**Figure 3. One paper, one method, and gains from 1.15 to 7.6 times.** Source: FlashAttention, May 2022, grade C; PyTorch, April 2023, grade D.

All five are right, and they answer different questions. The 7.6 is one step of the work. The 3.5 is a whole training run against ordinary code. Against NVIDIA's best code it is 1.7. A year later the PyTorch team measured [1.27](https://pytorch.org/blog/accelerating-large-language-models/).

**All of these are about training.** The nearest thing to reading a prompt is the attention step alone, run forward. There the gain was 2 to 3.4 times. The paper did not time a whole prompt. For *writing* an answer, one token at a time, the first version did not apply at all. An older and smaller chip, the T4, gained less. The method lives from the tiny memory, and the T4 has little of it.

## How it spread

![Timeline from Scatterbrain in October 2021 and the paper in May 2022 over NVIDIA's record run, vLLM's adoption in March 2023, PyTorch 2.0, vLLM's removal in May 2023, version 2 in July 2023, vLLM's return in March 2024, version 3, version 4 in March 2026, and Meta's compiler in September 2026.](../../assets/svg/flash-timeline.svg)

**Figure 4. In PyTorch after ten months. In vLLM, out, and in again.** Source: `data/milestones.csv`, 2021 to 2026.

Dao had told an advisor that the code would matter more than the paper. People could install it on the first day. A month later the press reported that a graduate student had trimmed about a tenth off a cloud company's best training time in MLPerf, the industry benchmark. By November NVIDIA used a kernel modeled on it in its own record run. In March 2023 PyTorch 2.0 included it for everyone.

OpenAI names it in the report on its open model of August 2025.

**One famous engine went back and forth.** vLLM's code history shows it. The project added FlashAttention on 1 March 2023. On 5 May it changed to a library from Meta, and shipped its first version in June without FlashAttention. We found no stated reason. The install notes had warned that it could take ten minutes. It returned in version 0.4, in March 2024.

![Bar chart of the time of vLLM's own writing kernel against FlashAttention-2 in six cases: 1.5, 1.4, 2.4, 2.5, 2.5 and 2.8 times as long.](../../assets/charts/flash-writing.svg)

**Figure 5. What it cost vLLM to do without it.** Source: [Microsoft Research India](https://arxiv.org/abs/2405.04437), version of January 2025, grade C.

## What it made obsolete

**Most approximate attention, for about three years.** Texts of 32,000 tokens no longer needed a shortcut. Texts of a million tokens brought a new kind back in 2025 ([card 2.2](../cards/2.02-efficient-attention.md)). ChatGLM2, in June 2023, thanked FlashAttention for going from 2,000 to 32,000 tokens.

**vLLM's own first kernel**, called PagedAttention, was deleted in July 2026. [That story](04-pagedattention.md) tells why its *idea* survives.

## Who made money

![Three boxes. Everyone who trains gets it free. Together AI was co-founded by the senior author and joined by the first author in July 2023. NVIDIA's chips got faster with each version.](../../assets/svg/flash-money.svg)

**Figure 6. Free code, and still a company at its side.** Source: company posts and `data/funding.csv`, 2023 to 2026.

The code is free. **Together AI**, a cloud for AI models, has Christopher Ré among its founders. Dao joined as chief scientist on the day version 2 came out. The company calls the paper the foundation of its [kernel team](https://together.ai/blog/inside-the-together-ai-kernels-team). It has never tied a revenue figure to it. Dao also lists 15 companies as adviser or investor, and asks readers to assume a financial interest.

**NVIDIA** gained without paying. Each version made its chips faster, and it built the idea into its own libraries.

## What replaced or improved it

Every new chip needed a new version: the third for H100 in July 2024, the fourth for B200 in March 2026. [Card 2.1](../cards/2.01-kernels-compilers-graph.md) explains them.

It was absorbed more than replaced. In today's engines it is one of three or four kernels, and the software picks by chip. On a B200, vLLM tries NVIDIA's library first and FlashAttention second. In September 2026 Meta showed a tool that wrote an equal kernel from a short description. The craft that two students learned by hand is becoming a job for software.

## The semiconductor comparison

Mathematical libraries have cut their work into tiles since the 1980s, so that each tile fits into a processor's cache. FlashAttention brought this habit to AI chips.

It breaks in one way. An ordinary cache decides by itself what to keep. On these chips the programmer decides, line by line. That is why it took specialists, and why each new chip needs the work again.

## Related pages

- [2.1 Kernels, compilers and graph optimization](../cards/2.01-kernels-compilers-graph.md)
- [1.2 Memory bandwidth and the roofline](../../part-1-foundations/1.2-memory-bandwidth-roofline.md)
- [PagedAttention and the birth of vLLM](04-pagedattention.md)
- [AI systems that write inference code](12-ai-written-code.md)

## Sources

- [B] Dao, Fu, Ermon, Rudra and Ré (2022-05-27). FlashAttention. <https://arxiv.org/abs/2205.14135>
- [B] Chen et al. (2021-10-28). Scatterbrain. <https://arxiv.org/abs/2110.15343>
- [C] Dao, podcast (2023-07-26). <https://www.latent.space/p/flashattention>
- [D] PyTorch (2023-04-19). <https://pytorch.org/blog/accelerating-large-language-models/>
- [B] Prabhu et al. (2024-05). vAttention. <https://arxiv.org/abs/2405.04437>
- [C] Together AI (2026-04-01). <https://together.ai/blog/inside-the-together-ai-kernels-team>
