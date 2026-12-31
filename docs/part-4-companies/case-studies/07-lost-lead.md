# 4.6.7 A lost lead

**Type:** business case 4.6.7 · **Checked:** 2026-12-31 · **Question:** Replicate was the first place where anybody could run an open model with one line of code. Why did fal overtake it? · **Reading time:** 7 minutes

## The short version

- **The lead was large.** In December 2023 programmers loaded Replicate's client program 139,000 times a month, fal's 11,000 times.
- **It ended in March 2026.** By then fal's was loaded more often. In sales fal had probably passed much earlier (our reading; Replicate never gave a figure).
- **Replicate was sold in December 2025 for $57 million,** about what investors had put in and a sixth of its last value.
- **A year after the sale it is quick, but its chips are dear.** It is ahead of fal on five of six open picture models that both sell, and behind on two of three video models. How it stood at the sale we do not know.
- **Our reading:** Replicate sold a shelf with every model from anybody. fal sold chosen models for pictures and clips, tuned by its own engineers. Customers with heavy traffic paid for the second.

(Conflict note: Anthropic made the author of this page. Sequoia and NVIDIA have invested in [Replicate](https://replicate.com/blog/series-b), [fal](../deep-dives/fal.md) and Anthropic, Google in fal and Anthropic. Cloudflare, owner of Replicate, resells Claude.)

## What happened

![Timeline of Replicate from November 2020 to April 2026: first tool for experiments, private test, breakout with Stable Diffusion, two rounds of money, prices cut in half, two million sign-ups, always-on official models, H100 chips for everybody, sale to Cloudflare, fal loaded more often, last entry in the change log.](../../assets/svg/lost-timeline.svg)

**Figure 1. Three good years, then two quiet ones.** Source: filings, posts and change logs, 2020 to 2026, rows in `data/milestones.csv`, grades A to E.

**The idea.** Ben Firshman had made Docker Compose, a well-known tool that starts several programs in boxes at once. Andreas Jansson had worked on machine learning at Spotify. Their first product, version control for experiments, failed: ["other people didn't really want this"](https://latent.space/p/replicate). The second was Cog, a free program that packs a model with all it needs. On top came a website: any packed model runs with one line, and nobody pays while it sleeps.

**The break.** In August 2022 the picture model Stable Diffusion came out. Suddenly thousands of programmers wanted to run an open model. In December 2023 Replicate counted [2 million sign-ups and 30,000 paying customers](https://replicate.com/blog/series-b) (its own figures, grade D). It had sold [$32.4 million of shares](https://www.sec.gov/Archives/edgar/data/1984806/000198480623000001/xslFormDX01/primary_doc.xml) by 12 July (filing, grade A) and announced $40 million in December.

**The cracks.** A packed model of a stranger sleeps until somebody calls it. "Yeah, our cold boots suck", Firshman [wrote](https://news.ycombinator.com/item?id=39414222) in February 2024. [A user](https://news.ycombinator.com/item?id=39413466) told of 2 to 3 minutes for a start, at worst 30, and said, from [Replicate's own documents](https://news.ycombinator.com/item?id=39414420), that all of it was billed. Firshman [answered](https://news.ycombinator.com/item?id=39414241) that only a part is, the setup, and had the documents [corrected](https://news.ycombinator.com/item?id=39414648). Many models on the shelf had ["not been optimized very well"](https://latent.space/p/replicate), Firshman said the same month. Tuning of language models ended in December 2024. In January 2025 came ["official models"](https://replicate.com/changelog/2025-01-29-official-models), always on and paid by the picture. That was a year after the admission.

**The end.** On 1 December 2025 Cloudflare bought the firm. The founders gave this reason: ["AI apps are no longer just about running models."](https://blog.cloudflare.com/why-replicate-joining-cloudflare/)

## The numbers

![Two lines of monthly downloads of the client programs from 2023 to December 2026. Replicate 139,000 in December 2023, 773,000 in October 2024, 808,000 in November 2025, 3.0 million in December 2026. fal 11,000, 107,000, 693,000 and 9.5 million. The lines cross in March 2026.](../../assets/charts/lost-downloads.svg)

**Figure 2. fal passed four months after the sale, and Replicate kept growing.** Source: npm, the package store for JavaScript, monthly counts to December 2026, grade A. Machines count as well as people. Python is not in the count.

| | Replicate | fal |
|---|---|---|
| Money raised after summer 2023 | None that we found, for 29 months | $49M, $125M and $140M in 2025 alone |
| Sales | Only outside estimates, and they contradict each other | [Above $95M](https://techcrunch.com/2025/10/21/sources-multimodal-ai-startup-fal-ai-already-raised-at-4b-valuation) a year in July 2025 (an investor, grade E) |
| Shelf | About 50,000 models (Cloudflare, November 2025) | Selected models |
| People | 37 (outside estimate, end of 2024) | Over 150, two years later (December 2026) |

![Bars of the price of a chip hour in December 2026: A100 at Replicate 5.04 dollars, unchanged since August 2023, Modal 2.69, Runware 2.50, DeepInfra 1.49.](../../assets/charts/lost-price.svg)

**Figure 3. One price has not moved for forty months.** Source: price lists of [Replicate](https://replicate.com/pricing), Modal, Runware and DeepInfra, 30 and 31 December 2026, one A100 with 80 gigabytes, grade B. Modal charges the processor on top. fal lists no A100. For an H100 it asks $4.50, Replicate $5.49.

Finished models are another matter. They cost about the same at both. Of 29 models that both sell, Replicate was cheaper on 11 and fal on 3 ([an outside list](https://www.teamday.ai/blog/fal-ai-vs-replicate-comparison), December 2026, grade E).

## Checking the arithmetic

- **Downloads.** December 2023: 139,000 / 11,000 = 13 times as many for Replicate. December 2026: 9.49 million / 3.00 million = 3.2 times as many for fal.
- **The sale.** The $57.4 million has three parts: $44.4 million at the closing, after $3.6 million of the firm's own cash, $9.5 million held back for 5 to 36 months, and $3.5 million of unpaid bills. So the owners got about $48 million at once, and about $57.5 million if the rest is paid. Investors had put in $57.8 million. Founders and staff held shares, too. Against the last value of $350 million (press, grade E) it is 16%, about a sixth.
- **The wait for money.** The last round began on 28 June 2023. The sale came on 1 December 2025. That is 29 months.

![Bars in millions of dollars: last value 350 in 2023, money put in 57.8, price of the sale 57.4.](../../assets/charts/lost-sale.svg)

**Figure 4. Sold for what had been put in.** Source: Cloudflare's [annual report](https://d18rn0p25nwr6d.cloudfront.net/CIK-0001477333/21022618-435a-4199-bb2f-ae4ff7bd8f78.html) for the year to December 2025, grade A; rounds of 2021 to 2023, grades A and E; value by press, grade E.

## What was not disclosed

- Sales, losses, and the share of language models.
- Whether anybody else wanted to buy.
- Customers who left. We found private voices in a forum, no firm by name.

## The lesson

![Two columns. Replicate: every model from anybody, asleep until called, paid by the second, no engine of its own, chips by the hour. fal: chosen models, tuned by its own engineers, paid by the picture, an engine of its own, pictures and clips only.](../../assets/svg/lost-models.svg)

**Figure 5. Breadth against depth.** Source: our reading of both firms' posts and talks, 2023 to 2026.

**Ease of use is a door, not a wall.** One line of code brought two million sign-ups. By our reading it did not keep the customers with heavy traffic, who need a model that is awake, quick and cared for. No firm has said by name that it left for this reason.

**Focus paid.** The founders of fal [refused](https://latent.space/p/fal) to host language models: "not a good business". Replicate saw its strongest week with Llama 2 in 2023, sold language models by the token months after its rivals, and gave up tuning them a year later.

**What speaks against this story.** Replicate's use kept growing, also after the sale. The sale may have been a choice, not a defeat. The founders name neither fal nor money. And in December 2026 it is quicker than fal on five of six open picture models in the tests of Artificial Analysis, partly with changed versions of the models (`data/calc/media_seller_ranks.csv`, places only). With video it is behind on two of three.

**The test for the next leader:** what does the customer with the largest bill need, and does the easy product give it?

## Related pages

- [fal](../deep-dives/fal.md) · [fal and other media-inference providers](../comparisons/05-media-inference.md) · [Modal and other serverless platforms](../comparisons/02-serverless-platforms.md)
- [Deals](../4.08-deals.md) · [how inference clouds reached very high valuations](01-valuations.md)

## Sources

- [A] Replicate (2023-07). Form D. <https://www.sec.gov/Archives/edgar/data/1984806/000198480623000001/xslFormDX01/primary_doc.xml>
- [A] Cloudflare, annual report for 2025. <https://d18rn0p25nwr6d.cloudfront.net/CIK-0001477333/21022618-435a-4199-bb2f-ae4ff7bd8f78.html>
- [A] npm, monthly downloads of the client programs: `data/calc/npm_downloads.csv`
- [C] Latent Space (2024-02-28). Interview with Ben Firshman. <https://latent.space/p/replicate>
- [C] Cloudflare (2025-12-01). Why Replicate is joining. <https://blog.cloudflare.com/why-replicate-joining-cloudflare/>
- [D] Replicate (2023-12-05). Series B. <https://replicate.com/blog/series-b>
