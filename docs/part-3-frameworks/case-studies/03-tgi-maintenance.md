# 3.19.3 Guarding the door while the house emptied: Hugging Face's TGI

**Type:** case study 3.19.3 · **Checked:** 2026-12-30 · **Main sources:** TGI's code, license and history, grade A; statements by Hugging Face, grade B to D · **Reading time:** 9 minutes

## The short version

- *Text Generation Inference*, or TGI, was one of the first engines for language models that could serve many users. In July 2023 Hugging Face put it under a license that forbade above all one thing: selling it as a hosted service.
- **Eight months later it took the license back.** By its own word it had brought no business.
- We see no clear loss of contributors under the license, and no gain after it. TGI had always been one company's engine.
- **In 2025 one engineer of Hugging Face made more changes to vLLM than everybody together made to TGI.** In December 2025 TGI went into maintenance.
- Today none of the 125 ready-made models that write text in Hugging Face's paid service runs on TGI. **In our reading the scarce thing was the shelf of models, not the engine.**

## The organization and its workload

Hugging Face runs the place where most open models are published. It lives from companies that pay for private storage, for help and for running models. TGI was the engine behind its own paid service.

It appeared in October 2022, eight months before vLLM. For a while it was the engine that people compared others with.

## The constraint

Hosting is a business of size. Large clouds could take the free engine and sell the same service cheaper. Julien Chaumond, one of the founders, later [described the fear](https://simonwillison.net/2024/Apr/8/julien-chaumond/): companies "with bigger means than we do" would offer an exact copy.

And there was a second limit that nobody named at the time. **83% of all 1,450 changes to TGI came from Hugging Face's own staff.** Two people made half of them. The whole weight of a fast-moving field lay on a handful of employees.

## What they changed

**First change: close one door.** On 28 July 2023 version 1.0 came with a [new license](https://github.com/huggingface/text-generation-inference/blob/bde25e62b33b05113519e5dbf75abda06a03328e/LICENSE). Nearly everything stayed allowed, except to "distribute the Software as a hosted or managed, and paid service". The company said itself that this was not true open source.

**The answer came within two weeks.** Two users of TGI announced free copies of the last open version, Scale AI after six days and DeepInfra after twelve. DeepInfra's stopped after two months. Scale's we could not open. The real rival was another project. vLLM had appeared five weeks earlier, under a free license.

**Second change: open it again,** on 8 April 2024. Chaumond gave the reason openly. The experiment ["wasn't successful"](https://simonwillison.net/2024/Apr/8/julien-chaumond/). It had brought no additional business, and legal doubt had made contributing harder. The license had been in force for 255 days.

**Third change: rebuild.** Version 2 brought recorded launches, version 2.3 switched on the memory for known text, and version 3 of December 2024 came with a famous claim, which is taken apart below. All of it was the work of a few people, who also had to add every new model. In January 2025 TGI was to become a shell around the engines of others. The part for vLLM never got beyond a side branch.

**Fourth change: move into the rivals.** Since version 0.7.2 of February 2025 vLLM can run compatible models with the code from Hugging Face's library. That made the library useful in the engine that had overtaken TGI. SGLang falls back on [the same code](https://github.com/sgl-project/sglang/blob/48602b700b00aab999a28a1925c8012bec4c604a/python/sglang/srt/arg_groups/fields/model.py#L155-L169).

![Two bars for 2025. One engineer of Hugging Face made 359 changes to vLLM. Everybody together made 256 to TGI.](../../assets/charts/tgi-moved.svg)

**Figure 1. The work had already moved.** Source: git histories, 2025, our count.

On 11 December 2025 a notice in TGI announced maintenance only. It names vLLM and SGLang as engines that Hugging Face contributes to and recommends. The manual of its paid service gives new customers the same advice. In March 2026 the project was closed for changes.

## Techniques used

| Technique | In TGI |
|---|---|
| [Continuous batching](../../part-2-techniques/breakthroughs/02-continuous-batching.md) | From the start; its great merit |
| [2.1 Kernels](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md) | Taken from vLLM in 2023, later from FlashInfer |
| [2.3 Prefix caching](../../part-2-techniques/cards/2.03-prefix-caching.md) | On since September 2024 |
| [2.7 Speculation](../../part-2-techniques/cards/2.07-speculative-decoding.md) | Yes |

## Results

![Bars for people from outside in each month from January 2023 to June 2025. Before the license 1 to 10, under it 0 to 9, after it 2 to 10.](../../assets/charts/tgi-people.svg)

**Figure 2. The number of outside helpers shows no clear dent, and no recovery.** Source: TGI git history, our count, 2023 to 2025.

Under the license between nobody and nine outsiders a month worked on TGI. Afterward it was between two and ten. In the same eight months the number of people at vLLM grew from 26 to 81. **The number does not show that nobody left.** The strongest helper from outside, an engineer of IBM with 13 changes, made the last one three weeks before the license and none after. That is our reading of a small count.

![Bars. Of 125 text models in the catalog 97 can run on vLLM, 22 on llama.cpp, 6 on SGLang and none on TGI.](../../assets/charts/tgi-shelf.svg)

**Figure 3. The own engine is no longer on offer for new models.** Source: catalog of Inference Endpoints, 30 December 2026, our count.

The rest of the year continued the pattern. The router went to OpenRouter in November 2026, and NVIDIA has agreed to buy the firm ([Hugging Face in short](../../part-4-companies/profiles/03-platforms.md)).

| Test | Conditions | Result for TGI | Grade |
|---|---|---|---|
| [Hugging Face, TGI 3](https://github.com/huggingface/text-generation-inference/blob/v3.0.0/docs/source/conceptual/chunking.md) | Twelve pairs, Llama 3.1, L4 and H100; version of vLLM not stated | 0.97 to 13.75 times faster than vLLM, **1.12 in the middle** | D |
| [Study of November 2025](https://arxiv.org/abs/2511.17593) | TGI 2.3 against vLLM 0.6.1 | vLLM had 2.1 to 3.7 times the output. TGI was quicker with the first word at low load | C |
| [InferenceBench](https://arxiv.org/html/2607.20468), 2026 | TGI 3.3.6 against vLLM 0.11, both after tuning, one old 7B model | TGI won two tests of four: with 64 users 89.0 against 46.7 times plain PyTorch, and with four users and mixed goals 6.1 against 5.7, which is within the error. Over all four vLLM led, 11.5 against 9.7 | B |

**We cannot say that TGI died of slowness, and we cannot rule it out.** It was close to vLLM in its maker's own table. In both outside tests it was behind overall. It led with 64 users and, narrowly, in one mixed test. In our reading what it lacked most was breadth. In the summer of 2024 vLLM had five to fourteen times as many active people, and many of them brought a chip, a model or a feature that their own employer needed.

## Checking the arithmetic

![Twelve dots. In the first run between 0.97 and 2.34 times vLLM. In the second run between 1.08 and 13.75. The middle of all twelve is 1.12.](../../assets/charts/tgi-dots.svg)

**Figure 4. One dot made the headline "13x faster than vLLM".** Source: TGI 3.0.0 documentation, December 2024.

The table behind it has twelve pairs. The headline is one of them: 20 long prompts, sent a *second* time to a model with 70 billion weights. TGI remembered them and fell from 12.1 seconds to 2. vLLM fell only from 28.3 to 27.5, although its memory for known text was switched on. In that setup it did not work, and the page does not say why. On four small cards it did.

So the number shows that one feature failed in one setup of the rival. The first run of the same prompts gives 2.3 times. The middle of all twelve gives 1.12.

## What was not disclosed

- Whether any company ever paid for a license.
- Why the part for vLLM was dropped.
- How many customers still run TGI, and what the paid service earns.
- A reason for the end beyond the short notice.

## What others could and could not copy

**They could copy the exit.** Hugging Face said publicly that it stopped, and it told users where to go. Several of the dead engines on [page 3.0](../3.00-history.md) gave no reason.

**They could not copy the shelf.** Only the owner of the common library can move that library into every engine, and only the place where models are found can send people to any of them.

![Two panels. In July 2023 the engine was guarded and the shelf open. In December 2026 the hosting of others is passed on at cost, and the shelf is part of what NVIDIA has agreed to buy.](../../assets/svg/tgi-scarce.svg)

**Figure 5. What was guarded had become a commodity.** Source: license, documentation and filings, 2023 and 2026; the reading is ours.

Today Hugging Face also passes requests to other companies' servers, and users pay those companies' price ["with no markup"](https://huggingface.co/docs/inference-providers/pricing). In 2023 it guarded the act of hosting. In 2026 it also sells the hosting of others and adds nothing to the price. Since [16 November](https://openrouter.ai/blog/announcements/hugging-face-inference-providers/) OpenRouter does the sending. NVIDIA has agreed to buy the company for $11.9 billion; the deal has not closed.

## The lesson

**A license can keep a rival from copying your engine. It cannot keep customers from choosing another engine.** Before you guard something, ask whether it is the scarce part.

A second lesson is about people. An engine that lives from one company's staff must win against projects with hundreds of helpers. TGI needed either many more employees or many friends. It chose the friends of others.

The nearest semiconductor comparison is a maker that closes its own fab, buys wafers from the leading foundry, and keeps its designs and customers. The comparison breaks on the price. The foundry in this story is free.

## Related pages

- [3.0 History of the engines](../3.00-history.md)
- [Case 3.19.1: vLLM](01-vllm-history.md) and [case 3.19.4: NVIDIA](04-nvidia-opens-software.md)
- [3.16 Measuring and debugging performance](../3.16-measuring-performance.md)

## Sources

- [A] TGI source code, license and history; counts in `data/calc/tgi_people.csv`
- [B] Hugging Face (2023-07-28). The new license, and the answers of users. <https://github.com/huggingface/text-generation-inference/issues/726>
- [C] Julien Chaumond, quoted by Simon Willison (2024-04-08). <https://simonwillison.net/2024/Apr/8/julien-chaumond/>
- [D] TGI 3.0.0 documentation (2024-12-09), test against vLLM, `data/calc/tgi_v3.csv`
- [A] Catalog of Inference Endpoints, read on 2026-12-30, `data/calc/hf_catalog_engines.csv`
