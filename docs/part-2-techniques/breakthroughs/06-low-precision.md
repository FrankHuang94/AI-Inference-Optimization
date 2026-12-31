# 2.18.6 Low-precision inference, from 8-bit to 4-bit

**Type:** breakthrough story 2.18.6 · **Checked:** 2026-12-30 · **Mechanism:** [card 2.6](../cards/2.06-quantization.md) · **Reading time:** 8 minutes

> **In one sentence:** students, hobbyists and chip makers wanted three different things from smaller numbers, and together they changed the form in which models are published.

## The problem before

In 2022 the largest open models had 175 billion *weights*, the numbers that a model has learned. Stored in 16 bits, that is about 350 GB. NVIDIA's largest chip then had 80. Even a model with 70 billion weights needed servers that ["start at $150,000"](https://digital.lib.washington.edu/researchworks/bitstreams/63e54e0c-bcaa-42e8-b164-5a8e4db7a715/download), one researcher wrote in 2024.

Everyone knew that fewer bits would help. For small models it worked. For the giants it failed badly. A 175-billion model that answered 72% of a set of tests in 16 bits answered **32%** in plain 8 bits, close to guessing.

## Who solved it

![Table of three groups. Academics in Seattle, Vienna, Zurich and the Boston area wanted large models for people without a large machine. Hobbyists wanted a chat model on their own laptop. Chip makers wanted more speed from the same silicon.](../../assets/svg/bits-groups.svg)

**Figure 1. Three groups, three motives, one result.** Source: papers, code and interviews, 2022 to 2025.

**Academics.** Tim Dettmers of the University of Washington led [LLM.int8()](https://arxiv.org/abs/2208.07339) in August 2022, as a visitor at Facebook. Elias Frantar and Dan Alistarh, near Vienna, and colleagues in Zurich published [GPTQ](https://arxiv.org/abs/2210.17323) in October. Guangxuan Xiao, Ji Lin and Song Han at MIT followed with SmoothQuant and AWQ.

**Hobbyists.** Georgi Gerganov put [llama.cpp](https://changelog.com/podcast/532) online on 10 March 2023. The first note said that it "was hacked in an evening". The goal was to run a model in 4 bits on a MacBook.

**Chip makers.** IBM had proposed an 8-bit number with a floating point, one that can stand for very large and very small values. NVIDIA announced the H100 with such numbers in March 2022. Later that year Graphcore published its own version, and NVIDIA, Arm and Intel a joint one.

## The insight

![Before: one giant value stretches the scale, and the ordinary values share two or three steps. After: the giants stay in 16 bits and the rest use the full scale.](../../assets/svg/bits-before-after.svg)

**Figure 2. A few giant values ruined the scale for all the others.** Source: LLM.int8(), August 2022, simplified.

Eight bits give 256 steps. The largest value sets how far apart the steps are. While a large model reads, a few of the values it works out are far bigger than the rest. With them on the scale, everything else falls on two or three steps.

**So deal with the giants separately.** LLM.int8() keeps them in 16 bits. SmoothQuant moves them into the weights beforehand. AWQ finds the 1% of weights that matter most and protects them.

The later step to 4 bits uses the same thought in another form. **Give each small block of numbers its own scale.** Then a giant harms only its neighbors.

## Why others had missed it

**The models were too small.** The LLM.int8() paper says that earlier methods had been studied on models below 350 million weights. The giants become regular only near 6.7 *billion*. On small models they did little harm.

One team had come close. In May 2021 [BERT Busters](../cards/2.06-quantization.md) found that a handful of channels with extreme values carry a language model. It was about damage, not about saving memory.

**And the topic seemed dull,** in the view of one author. Dettmers [describes](https://timdettmers.com/2022/08/17/llm-int8-and-emergent-features/) testing two ways to present the work at a conference. Quantization was like printers: "Nobody cares about printers." The odd giants made people listen.

## The original result

| Number that is repeated | What it really is | Grade |
|---|---|---|
| "No loss" in 8 bits, LLM.int8() | True for the tests in the paper. It was 6% *slower* on the same chips. The gain was 3 chips, not 8 | C |
| "3.25 times faster", GPTQ | A **3-bit** model, one user, one chip against five | C |
| 71.2% against 71.6%, SmoothQuant | 175 billion weights in 8 bits, average of four tests | B |

The first two are about *fitting*, not about speed. That was the point. A model that fits on one chip needs no others.

## How it spread

![Timeline from BERT Busters in May 2021 and the H100 in March 2022 over LLM.int8(), GPTQ, llama.cpp, AWQ and the block standard of September 2023 to NVFP4 in 2025, OpenAI's and Moonshot's 4-bit models, DeepSeek V4 and the count of December 2026.](../../assets/svg/bits-timeline.svg)

**Figure 3. From a workaround to the way models are shipped.** Source: `data/milestones.csv`, 2021 to 2026.

LLM.int8() was in Hugging Face's library two days after the paper. llama.cpp took its 4 bits from Gerganov's earlier work on speech, *not* from GPTQ, as many accounts say. It stored blocks of 32 values with one scale. Half a year later seven companies made blocks of 32 a [standard](../cards/2.06-quantization.md).

Then the makers of models took over. OpenAI shipped gpt-oss in 4 bits in August 2025. Moonshot trained Kimi K2 Thinking for it.

![Twenty squares for the most used open models: 10 ship in 4 bits, 3 in 8 bits, 7 in 16 bits.](../../assets/svg/bits-native.svg)

**Figure 4. Half of the most used open models now ship in 4 bits.** Source: our reading of model files, December 2026, in `data/native_formats.csv`.

The seven in 16 bits all have an official smaller version, too.

## What it made obsolete

**The rule that a model is made in 16 bits and shrunk by its users.** Shrinking became part of making it.

**Whole numbers in 8 bits**, once chips could calculate with 8-bit floating point. Dettmers had called the older format "a terrible data type" for this work. It was used because the chips had nothing else.

GPTQ and AWQ live on for older chips and home use. None of the ten 4-bit models in Figure 4 names them.

## Who made money

![Five boxes. NVIDIA: each halving of bits doubled the printed speed. Neural Magic: bought by Red Hat. Eigen AI: bought by Nebius, announced at 643 million dollars and counted at 331 million. ggml.ai joined Hugging Face. Free tools earned nothing.](../../assets/svg/bits-money.svg)

**Figure 5. The papers were free. Their authors' companies were bought.** Source: company statements and filings, 2024 to 2026, in `data/deals.csv`.

**NVIDIA gained most.** Its chief scientist, Bill Dally, split a thousandfold gain over ten years into its parts.

![Bar chart of factors: simpler numbers 16, special instructions 12.5, smaller transistors 2.5, skipping zeros 2.](../../assets/charts/bits-thousand.svg)

**Figure 6. The chip maker's own account: numbers beat transistors.** Source: [NVIDIA](https://blogs.nvidia.com/blog/huangs-law-dally-hot-chips/), September 2023, grade D: peak speed of one chip.

**The companies beside the papers were sold.** Alistarh's name on the GPTQ paper already carries a second address, Neural Magic. Red Hat bought it in January 2025 and gave no price. An author of AWQ helped to found Eigen AI. [Nebius](https://nebius.com/newsroom/nebius-agrees-to-acquire-eigen-ai-strengthening-nebius-token-factory-as-a-frontier-inference-platform) announced its purchase at about $643 million, and shows $331 million in its accounts.

**The free tools stayed free.** Dettmers' library is downloaded about four million times a month, much of it by machines. We found no income from it.

## What replaced or improved it

Clever conversion gave way to training for few bits. The question moved, too. The first papers asked: *can* a model work in 4 bits? Today the open question is what is lost in long work, which short tests do not see ([card 2.6](../cards/2.06-quantization.md)).

Below about 3 bits, quality falls off a cliff.

## The semiconductor comparison

Here it is not a comparison. It is the thing itself. A multiplier shrinks roughly with the square of the width of its numbers. Half the bits leave room for many more units on the same silicon. That is Dally's factor of 16.

It ends sooner than the other one. Transistors may shrink again in the next process. Numbers cannot go on to zero bits.

## Related pages

- [2.6 Quantization](../cards/2.06-quantization.md)
- [Same model, different answers](../case-studies/10-same-model-different-answers.md)
- [2.4 KV cache compression](../cards/2.04-kv-cache-compression.md)
- [Serving giant expert models](10-giant-moe.md)

## Sources

- [B] Dettmers et al. (2022-08-15). LLM.int8(). <https://arxiv.org/abs/2208.07339>
- [B] Frantar et al. (2022-10-31). GPTQ. <https://arxiv.org/abs/2210.17323>
- [B] Xiao et al. (2022-11-18). SmoothQuant. <https://arxiv.org/abs/2211.10438>
- [C] Gerganov, podcast (2023-03). <https://changelog.com/podcast/532>
- [D] NVIDIA (2023-09-29). Dally at Hot Chips. <https://blogs.nvidia.com/blog/huangs-law-dally-hot-chips/>
- [B] Dettmers, thesis (2024). <https://digital.lib.washington.edu/researchworks/bitstreams/63e54e0c-bcaa-42e8-b164-5a8e4db7a715/download>
