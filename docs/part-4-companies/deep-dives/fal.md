# 4.3.5 fal

**Type:** company deep dive 4.3.5 · **Checked:** 2026-12-31 · **Group:** media inference · **Sources:** company posts and prices, four interviews with the founders (most of them on the channels of investors), makers' price pages, two outside tests, press on money · **Reading time:** 15 minutes

## Snapshot

| | |
|---|---|
| What it does | Runs other people's models for pictures, clips and sound, and charges by the output |
| Founded | 2021, San Francisco |
| Latest round | Series F, $1.3B at $16B, [November 2026](https://siliconangle.com/2026/11/03/generative-media-inference-startup-fal-raises-1-3b-at-a-16b-valuation/) (press, grade E). [fal's own post](https://fal.ai/blog/series-e-f) gives no sum; the same article quotes the company with $1.65B for two rounds together |
| Revenue | Above $800M a year, run rate (one month times twelve), passed at some time in 2026, from an unnamed person to the press (grade E) |
| Chips | Rented. Since autumn 2026 fal also buys some |
| Verdict | **Temporary advantage.** Every new model at once, behind one interface. For closed models it is a shop at or above the maker's price |

(Conflict note: Anthropic made the author of this page. Bessemer, Sequoia and NVIDIA have invested [in both](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation), and so have [Salesforce Ventures, Sound Ventures](https://www.anthropic.com/news/anthropic-series-c), [T. Rowe Price](https://www.anthropic.com/news/series-h) and Google, through a [fund for startups](https://blog.fal.ai/series-c/). fal also resells Claude through a router.)

## Founding story

Burkay Gur had worked on machine learning at Coinbase, Gorkem Yurtseven was a developer at Amazon. In 2021 they built tools for data teams. The name stands for "features and labels", the two halves of a training example.

In 2023 fal also ran Python functions on rented machines. The founders saw that customer after customer used it for the same thing: Stable Diffusion, each in a slow version of their own. So fal ran one fast copy for all.

For some months it sold both products. An investor [asked](https://review.firstround.com/podcast/the-pivot-that-paid-off-how-fal-found-explosive-growth-in-generative-media-gorkem-yurtseven-co-founder-and-ceo/) which would reach $1 million first, and which $10 million. They guessed the data tool for one and the pictures for ten. In the end the pictures were first to both. In April 2024 the first product ended.

They also turned down text. ["Hosting language models is not a good business"](https://www.latent.space/p/fal), Yurtseven said later, for the rivals there would have been OpenAI and Anthropic.

## Timeline

![Timeline from March 2021 to November 2026: tools for data teams, the first picture service, FLUX.1 on release day, funding, an outage, H3 Max, FLUX 3 Max and the first chips of its own.](../../assets/svg/fal-timeline.svg)

**Figure 1. Five years, three businesses.** Source: `data/milestones.csv` and `data/funding.csv`, 2021 to 2026.

## What customers buy

![Four offers: models by the output, serverless by the second, compute by contract, and a shop window for makers of models.](../../assets/svg/fal-doors.svg)

**Figure 2. A slow engine costs fal, not the customer.** Source: fal.ai, December 2026.

Some models are not run by fal at all. Its documents call them "Partner API" and say that partners host them. By our count of its [catalog](https://fal.ai/api/models), 249 of 313 offers for clips are of this kind, and 200 of 558 for pictures (31 December 2026). How much of the revenue comes from them is the largest gap on this page.

## Software stack

![Three layers. Private: the engine Falcon, a scheduler, own versions of models. Open source: SGLang, PyTorch's compiler, FlashPack. Rented and partly bought: about 35 data centers with NVIDIA chips.](../../assets/svg/fal-stack.svg)

**Figure 3. fal says which parts it uses, and keeps the engine closed.** Source: fal posts and interviews, 2025 and 2026.

## Technical approach

| Technique | What it says it does | Its own number and what is missing | Grade |
|---|---|---|---|
| [2.13 Shorter models](../../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md) | Trains an open model further until it needs few steps | H3 Max: a 5-second clip in [under 3 seconds](https://blog.fal.ai/introducing-h3-max-by-fal/), time on a machine that is already running, without the queue | D |
| [2.6 Quantization](../../part-2-techniques/cards/2.06-quantization.md) | Serves a picture model in 4 bits | Ideogram V4: 2.75 s down to 0.44. [Four changes at once](https://blog.fal.ai/serving-sub-second-ideogram-v4-without-quality-loss/), chip missing | D |
| [2.10 Several GPUs](../../part-2-techniques/cards/2.10-parallelism-rack-scale.md) | Computes while chips exchange data | The exchange gets a quarter shorter, [the whole step 3%](https://blog.fal.ai/ulysses-unbound-experiments-in-communication-computation-overlap/) | C |

The last row is honest engineering. A quarter off one part is 3% off the whole. The post on Ideogram also says what failed: plain 4-bit numbers washed out the colors, and the model had to be trained again.

## The insight behind the company

![Bar chart: a text answer is 1 unit of work, a picture 100, a clip of 5 seconds 10,000.](../../assets/charts/fal-work.svg)

**Figure 4. Pictures and clips are bought singly, because each one is heavy.** Source: [Gorkem Yurtseven](https://sequoiacap.com/podcast/the-rise-of-generative-media-fals-bet-on-video-infrastructure-and-speed), December 2025, orders of magnitude.

**Models for pictures and clips do not last.** In the middle of 2025 fal counted that half of the models in its top five were gone after about 30 days. Whoever builds a service around one model must rebuild it every few weeks. So fal sells the change itself: new models, often on the day of their release, behind the same interface.

The company knows the limit. The lead of its engine lasts ["three months, six months ahead at most"](https://sequoiacap.com/podcast/the-rise-of-generative-media-fals-bet-on-video-infrastructure-and-speed), the head of engineering says.

Since August 2026 fal goes one step further. It trains other makers' models and sells versions of its own. In January 2027 it retires 42 offers of Alibaba's Wan, and 31 of them point customers to H3 Max.

## Contributions to open source

fal gives away [FlashPack](https://github.com/fal-ai/flashpack), a fast loader for weights, and its client programs. Earlier open models of its own, such as AuraFlow, are no longer cared for. Its kernel posts teach a lot. The engine itself is closed.

## Independent performance evidence

The best neutral tests that we found are by Artificial Analysis, for [clips](https://artificialanalysis.ai/video/models) and for [pictures](https://artificialanalysis.ai/image/models). They time twelve models that fal sells (31 December 2026, our count in `data/calc/media_seller_ranks.csv`, grade B). fal's own [catalog](https://fal.ai/api/models?keywords=minimax%20h3) shows who runs each one. We read "serverless" as fal and "proxy" as a partner:

| Model | fal's place for speed among the sellers | Run by |
|---|---|---|
| Clips: Wan 2.2 | 1st of 4 | Not in the catalog, probably fal |
| Pictures: FLUX.1 schnell | 3rd of 6 | fal |
| Pictures: FLUX.2 dev, klein 9B, klein 4B | 5th of 6, 5th of 8, 6th of 10 | fal |
| Pictures: Qwen Image, Z-Image Turbo | Last of 5, last of 4 | fal |
| Clips: Vidu Q3 Pro and Turbo | 3rd of 4, last of 2 | A partner |
| Clips: LTX-2.3 Fast and Pro | 4th of 5, both | A partner |
| Clips: MiniMax H3 | Last of 7 | A partner |

**With open models that it runs itself fal is first once and in the back half five times out of seven.** The test sends one request at a time. It says nothing about many users at once. fal's own version of H3, H3 Max, has not been measured there.

![Bar chart of seconds for a clip of 5 seconds of MiniMax H3. H3 Max: under 3 by fal's own figure, 23.5 through Runware. H3 as published: 111 at its maker, 4 at MachGen. Labeled as modified: 4 at Nunchux, 183 at fal, where a partner runs it.](../../assets/charts/fal-clip.svg)

**Figure 5. H3 bought at fal is the slowest of nine offers.** Two far smaller companies are first. Source: Artificial Analysis, 30 December 2026, grade B; Runware's example run and fal's own figure, grade D. The site labels an offer "modified" if it is a faster version, or if one setting of the test is missing or has no effect.

**Quality of H3 Max.** fal wrote in August 2026 that it ranked first in two outside votes. On the site's newer list of December it is 13th, level with the original within the error (grade B).

Lumenfall, a router that sends work to several sellers, [prints](https://lumenfall.ai/models/black-forest-labs/flux.1-schnell/providers) what its customers saw in 30 days. For one simple picture model fal took 3.7 seconds, Replicate 3.8 and Runware 4.5. All 1,031 requests to fal succeeded (grade C, not a controlled test).

**Reliability.** fal posted 18 notices of trouble in 2026, only one of them after September. The longest outage took more than four hours, on 8 April. The same page shows 100% for its main service in that month (`data/calc/status_pages.csv`).

## Customer case study

**Facetune.** The photo app moved nearly 70 features from its own machines to fal. The move took four weeks of groundwork.

![Pairs of bars for four features before and after. Object removal 1.00 to 0.91 seconds, skin 0.78 to 0.70, hair color 1.81 to 1.30, lighting 2.88 to 1.76.](../../assets/charts/fal-facetune.svg)

**Figure 6. Useful gains, but the conditions are missing.** Source: [fal](https://fal.ai/case-studies/facetune), read 30 December 2026, grade D.

**Checking the arithmetic.** The four times add up to 6.47 seconds before and 4.67 after, or 28% less. The page prints 9%, 10%, 28% and 39%, and that is right as time saved. Missing are the chips on both sides, the load, the price and the other 66 features. A newer chip alone could explain the gain.

**Two details that a sales page seldom tells.** Right after the move some features became slower. And Facetune's owner, Lightricks, sells its own video model LTX on fal. So the customer is a supplier as well.

## Customers

| Evidence level | Who |
|---|---|
| Customer's own words | [Prism](https://news.ycombinator.com/item?id=47338789), a small video company. We found no large one |
| Named in the customer's legal list of suppliers | 22 companies in [one index](https://thirdpartyindex.com/vendors/fal), on 31 December 2026, among them Adobe, Canva, ElevenLabs, Figma and Genspark |
| Joint case with numbers | Facetune, Dream Labs, Kotoba, Layer |
| Quoted by fal | Quora, Perplexity (its chief executive has invested in fal) and others |

One quote shows why this order matters. In 2025 fal printed that it ran [40% of the official picture and video bots](https://blog.fal.ai/fal-raises-49m-series-b-to-power-the-future-of-ai-video/) on Quora's Poe, signed by Quora's chief executive. The [case page](https://fal.ai/case-studies/quora) now has the same sentence with 50% and another name.

## Pricing

![Dot chart of fal's list price divided by the maker's. Eleven closed models lie above 1, up to 2.4; nine at 1. MiniMax H3 is at 0.75 and Z-Image Turbo at 0.33.](../../assets/charts/fal-ratio.svg)

**Figure 7. For closed models convenience costs extra, or nothing.** Source: list prices, 30 December 2026, `data/calc/fal_price_ratio.csv`. At list price fal was cheaper on none of the 20 closed models that we compared. Short offers, by fal or by the maker, can change that for weeks. What large customers pay is not public.

**A strange shelf.** MiniMax, the maker of H3, sells versions of its own model by four outside firms on [its price page](https://platform.minimax.io/docs/guides/pricing-paygo). For a clip with 768 lines fal's H3 Max costs 8 cents a second there and its Turbo version 4, MachGen's version 4 and Nunchux's 3. The maker has become a shop for faster versions of its own model.

## Revenue

| Figure | Type | Period | Who said it | Grade |
|---|---|---|---|---|
| About $2M | Run rate | August 2024 | Yurtseven, a year later | D |
| Above $100M | Run rate | October 2025 | Yurtseven | D |
| $200M | Run rate | October 2025 | Bloomberg, relayed | E |
| Above $800M | Run rate | Earlier in 2026; reported on 3 November | Unnamed person to Bloomberg, relayed | E |

For a resold model the whole price may count as revenue, while most of it goes on to the maker. Nobody says how fal books it. Margin is not disclosed.

![Line chart of the value after each round: $45M in June 2022, $97M, $332M, $1.5B, $4.5B, $8B and $16B in November 2026.](../../assets/charts/fal-rounds.svg)

**Figure 8. The value doubled between April and November 2026.** Source: `data/funding.csv`, 2022 to 2026; the first three values are estimates, grade E.

## Compute

fal rents. The list of suppliers that see customers' data, [read through an index](https://thirdpartyindex.com/vendors/fal), names Amazon, Google Cloud, Crusoe and Lambda. In late 2025 it worked with [about 35 data centers](https://sequoiacap.com/podcast/the-rise-of-generative-media-fals-bet-on-video-infrastructure-and-speed). In summer 2026 it had to limit customers, because machines were missing (its chief executive, relayed by the press, grade E). In November The Information reported, [relayed here](https://www.itiger.com/news/1154829327), that fal has begun to buy NVIDIA chips and wants to pay with debt. The number is not known.

## Competitors

| Rival | Why a customer might choose it | Why a customer might choose fal |
|---|---|---|
| Runware, Nunchux, MachGen | Cheaper or faster on open models | Hundreds more models |
| Replicate, now part of Cloudflare | A whole cloud around it | Help from kernel engineers |
| The makers themselves | Lower or equal prices | One contract for all |
| Routers such as Lumenfall | Switch sellers by themselves | One seller fewer in the chain |

**One rival leaves.** Together AI has announced the end of all its picture and video models for 4 January 2027. On 31 December 2026 its shop already offered none.

The shops for clips and pictures side by side are on [a page of their own](../comparisons/05-media-inference.md).

**Risks of the trade.** In September 2025 three film studios [sued](https://storage.courtlistener.com/recap/gov.uscourts.cacd.987146/gov.uscourts.cacd.987146.60.0.pdf) the companies behind MiniMax's video tool Hailuo. By the defense's paper of June 2026 the case is open against two of them. It is older than H3, on which fal builds its H3 Max. We found no suit that names fal. In December 2026 researchers found [files made to attack](https://research.jfrog.com/post/hf-commit-history-exposed-an-attackers-ai-infrastructure-testing-lab/) the way a media host loads its users' add-ons. They think that fal was the target. No break-in is reported.

## Advantage test

![Bar chart of nine scores from 0 to 5. Capital, neutrality, talent, customers and chips score 3. Open source and lock-in score 2. Speed and data score 1.](../../assets/charts/fal-advantage.svg)

**Figure 9. Good marks, no top mark.** Source: this repo's judgment, December 2026, by [one written rule](../../reference/evidence-rules.md#the-advantage-test-on-company-pages); evidence in `data/calc/advantage_scores.csv`.

| Factor | Score | What set the score |
|---|---|---|
| Speed or cost lead | 1 | First with one open model, in the back half with five of the seven that it runs; dearest of six sellers for closed models; H3 Max is not measured |
| Workflow lock-in | 2 | Wide range, easy to swap |
| Influence over open source | 2 | One useful tool |
| Access to chips | 3 | Many landlords, first chips of its own |
| Customer relationships | 3 | Cases with numbers, few independent voices |
| Proprietary workload data | 1 | Knows what sells. We found no sign that it learns from requests; its [terms](https://fal.ai/legal/terms-of-service) allow it with anonymous or summed data |
| Talent | 3 | A small, strong kernel team |
| Neutrality | 3 | Sells almost everybody, on NVIDIA only |
| Access to capital | 3 | $1.65B raised in 2026 |

**Could a well-funded rival copy this in 12 months?** The interface and the list of models, yes. To change the habit of developers who look at fal first would take longer.

**Verdict: temporary.** Of its technical lead the head of engineering says so: three to six months. The range of models and the habit of developers may last longer.

## Bull case, bear case

**Bull.** Clips need a hundred times the work of pictures, and demand grows faster than chips. fal has one of the widest lists, and with its own versions a product that even a maker resells.

**Bear.** Makers open shops of their own. On open models small rivals ask less within weeks. And the next great model may not be open at all, so that nothing is left to tune.

**The fact that would settle it:** how much of the revenue comes from models that fal runs itself.

The nearest semiconductor comparison is a catalog distributor, which has every maker's parts in stock and ships today. Engineers pay a little more for it. The comparison breaks where fal changes the parts. No distributor makes a faster version of a supplier's chip and then finds it on the supplier's own price list.

## Related pages

- [Pictures, video and sound](../../part-2-techniques/cards/2.14-multimodal-media.md) and [media frameworks](../../part-3-frameworks/layers/3.13-media-frameworks.md)
- [Modal](modal.md), [Together AI](together-ai.md)

## Sources

- [D] fal (2026-11-03). Series E and F. <https://fal.ai/blog/series-e-f>
- [E] SiliconANGLE (2026-11-03). <https://siliconangle.com/2026/11/03/generative-media-inference-startup-fal-raises-1-3b-at-a-16b-valuation/>
- [C] Founders and head of engineering, podcast of Sequoia, an investor (December 2025). <https://sequoiacap.com/podcast/the-rise-of-generative-media-fals-bet-on-video-infrastructure-and-speed>
- [C] Gorkem Yurtseven, podcast of First Round, an investor (2025-10-22). <https://review.firstround.com/podcast/the-pivot-that-paid-off-how-fal-found-explosive-growth-in-generative-media-gorkem-yurtseven-co-founder-and-ceo/>
- [C] fal (2026-09-17). H3 Max, built with fal. <https://blog.fal.ai/h3-max-built-with-fal-inference-and-training/>
- [D] fal, case Facetune, read 2026-12-30. <https://fal.ai/case-studies/facetune>
- [B] Price pages of fal and of the makers, 2026-12-30: `data/media_prices.csv`, one link for each row
- [B] Artificial Analysis, December 2026. <https://artificialanalysis.ai/video/models>
- [C] Lumenfall, read 2026-12-29. <https://lumenfall.ai/models/black-forest-labs/flux.1-schnell/providers>
