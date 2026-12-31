# 4.5.5 fal and other sellers of pictures and video

**Type:** comparison 4.5.5 · **Checked:** 2026-12-31 · **Question:** six shops sell the same models for pictures and clips. Where do they differ? · **Reading time:** 8 minutes

## The short version

- **For closed models the shops are middlemen.** We compared the eleven that most of the six shops sell. Runware sells nine of them at the maker's price. fal sells seven dearer than the maker, 25% in the middle of the seven and up to twice as much.
- **For open models the price list is wild.** The same small picture costs 0.1 cent at one shop and 1.4 cents at another.
- **The widest shops are the slowest.** In the neutral test two small shops come first: Nunchux, with about 110 entries and its own faster versions of the models, and Prodia, with 72.
- **Most video models in these shops run somewhere else.** At fal it is 80% of the entries, at Runware 97%.
- **So the choice depends on the kind of model,** not on the best shop.

(Conflict note: Anthropic made the author of this page. Bessemer, Sequoia and NVIDIA have invested in Anthropic and in fal. Google, one of the makers here, owns a part of Anthropic. fal, Runware, WaveSpeedAI and DeepInfra also resell Claude. Insight Partners has invested in Runware and Anthropic, NVIDIA and Samsung in DeepInfra and Anthropic. The pages of the firms name more shared investors.)

## Side by side

| | [fal](../deep-dives/fal.md) | Replicate (Cloudflare) | Runware | WaveSpeedAI | Prodia | [DeepInfra](../deep-dives/deepinfra.md) |
|---|---|---|---|---|---|---|
| Entries for sale | 1,457 | 401 official, thousands from users | 532 official, many more from users | 1,252 | 72 | 71 |
| Marks who runs a model | Yes | No | Yes | No | Partly | Yes |
| New account may run at once | 2 | 600 requests a minute | No fixed limit | 2 | Not found | 200 for each model |
| Keeps finished files | 7 days or more | 1 hour | 7 days | Up to 7 days | Not found | A short time |
| Trouble notices, October to December 2026 | 1 | None of its own; eight days with trouble on [Cloudflare's page](https://www.replicatestatus.com/) | 19 | 2 | Not found | 41, written by its own probes |
| Money raised | $1.65B in 2026 alone | $58M, then sold for $57M | $66M | One small round | $15M | $133M, for all its business |

Each shop counts its shelf in another way, and each decides itself what to report as trouble. Together AI is missing here. Since the end of December 2026 it sells [no picture or video model](https://docs.together.ai/docs/serverless-models) any more.

![Dot chart of eleven closed models at six shops. At the maker's price: Runware 9, Replicate 7 of 10, WaveSpeedAI 6, DeepInfra 4 of 7, Prodia 3 of 7, fal 4. fal is dearer for seven, 1.25 times in the middle of the seven and 2.05 at most; 1.18 in the middle of all eleven.](../../assets/charts/media-ratio.svg)

**Figure 1. Whoever passes a model on can add a surcharge, or not.** Source: price pages, 31 December 2026, `data/calc/media_seller_ratio.csv`. On a longer list of twenty closed models fal is dearer for eleven, up to 2.4 times ([its page](../deep-dives/fal.md)).

The surcharge sits on the models of ByteDance and Google. For Seedance 2.5 fal asks 47 cents a second, ByteDance itself 23. For Veo 3.1 all six ask what Google asks. What large customers pay is not public anywhere.

Two smaller shops go below the maker even with closed models. Nunchux takes 10% less for two of the seven that it sells, MachGen asks 50% to 60% of Google's price for pictures, but 18% more than Google for clips (`data/calc/media_two_more_sellers.csv`). How they do that is not told.

![Bar chart of the price of one small picture with an open model. Replicate 0.1 cent, Runware 0.11, Prodia 0.3, fal 0.5, WaveSpeedAI 0.8, the maker and DeepInfra 1.4.](../../assets/charts/media-open.svg)

**Figure 2. Open weights bring real competition. The maker is among the dearest.** Source: price pages, 31 December 2026, `data/calc/media_seller_ratio.csv`.

![Stacked bars of who runs the models. fal, video: 55 itself, 249 partners. fal, pictures: 332 and 200. Runware, video: 4 and 136; pictures: 88 and 136. DeepInfra, video: 2 and 30; pictures: 6 and 33.](../../assets/charts/media-runs.svg)

**Figure 3. The shop window is wider than the kitchen.** Source: the shops' own catalogs, 31 December 2026, `data/calc/media_who_runs.csv`, our count.

The shops also buy from each other. Replicate lists models that WaveSpeedAI runs. MiniMax, Runware and Runway resell fal's H3 Max.

**Being first is no longer an advantage.** We followed five new models of the second half of 2026. All five stood at fal and at Runware on the same day, and three of them on the day of their release. The general cloud DeepInfra lists one of the five, and that one came 112 days later (`data/calc/media_listing_days.csv`).

## What the tests say

![Bar chart. Share of rivals that are faster, middle of all models: Nunchux 0%, Prodia 14%, MachGen 20%, DeepInfra 25%, Replicate 40%, fal 75%, Runware 80%, WaveSpeedAI 100%.](../../assets/charts/media-speed.svg)

**Figure 4. A short list beats a list of a thousand.** The test measures time. It does not say whether the pictures of altered models are as good. Source: [Artificial Analysis](https://artificialanalysis.ai/video/models), 31 December 2026, our count of places, `data/calc/media_seller_ranks.csv`.

| Seller | Models measured | First | Last | Who runs them | Grade |
|---|---|---|---|---|---|
| Nunchux | 10 | 10 | 0 | Its [price list](https://www.nunchux.ai/pricing) calls them "Nunchux Optimized": versions that it has altered itself | B |
| Prodia | 3 | 0 | 0 | Its two picture models itself. Of the video model H3 it runs a faster version of its own, 4th of 9 offers; the plain one, 7th, goes to a partner | B |
| MachGen | 5 | 1 | 0 | Not marked. Three of the five are altered versions | B |
| DeepInfra | 6 | 0 | 1 | It runs all six itself | B |
| Replicate | 10 | 0 | 1 | Not marked. Six of its thirteen offers are altered versions | B |
| fal | 12 | 1 | 4 | It runs the six picture models itself. There 69% of the rivals are faster, in the middle | B |
| Runware | 12 | 2 | 3 | Plain versions only. Its two first places are models that it passes on | B |
| WaveSpeedAI | 8 | 0 | 5 | Not marked. Its fast version of H3 is not measured | B |

**What the test cannot show.** It sends one request at a time, so it says nothing about heavy load. And it compares unlike things: Nunchux with altered versions, Runware with plain ones, the others with a mix. Some shops' fast versions are missing, for example fal's H3 Max. fal's one first place is a model that it switches off on 4 January 2027.

## Which one for which job

Our reading of the facts above. List prices only.

| The job | Look first at | Because |
|---|---|---|
| Many closed models, one bill | Runware | Of the six the nearest to the makers' prices. Against it: 19 notices of trouble in three months |
| The widest choice, and fast versions that nobody else has made | fal | 1,457 entries, and H3 Max. You pay for it with closed models |
| One open model, as fast as possible | Nunchux, then MachGen and Prodia | Nunchux is first with all ten that were measured. Compare the pictures first: its versions are altered |
| A model of your own | Replicate, or the machines that fal and Runware rent by the second | They bill computing time, not pictures. Runware first wants a request |
| Files that must disappear soon | Replicate | It deletes them after one hour |
| Two sellers at once | Any pair | Figma names fal and Replicate in its [list of suppliers](https://www.figma.com/sub-processors/), and so do five more of the eleven firms that name Replicate |

## What would change this answer

- **A test of the fast versions.** If H3 Max were measured by a neutral party, fal could move from the back to the front in one day, or not.
- **An end of the surcharge.** fal could sell at the makers' prices tomorrow. Then the widest shop would also be a cheap one.
- **A maker that sells to one shop only.** So far makers sell to all.
- **More good open models.** They take the pricing power from the makers and give the work to firms with fast engines.

The nearest semiconductor comparison is the trade in chips through catalog houses. For a branded part the houses differ in service, and one of them adds more on top. For a standard part made by many the price is a fight. The comparison breaks on time. A chip stays in the catalog for ten years, and half of these models are gone after weeks.

## Related pages

- [fal](../deep-dives/fal.md) and [DeepInfra](../deep-dives/deepinfra.md)
- [Runware, WaveSpeedAI and Decart in short](../profiles/05-media-and-voice.md)
- [A lost lead](../case-studies/07-lost-lead.md), the story of Replicate
- [Media frameworks](../../part-3-frameworks/layers/3.13-media-frameworks.md) and [pictures, video and sound](../../part-2-techniques/cards/2.14-multimodal-media.md)

## Sources

- [B] Price pages and catalogs of the six shops and the makers, 31 December 2026. A link for each price stands in `data/media_prices.csv`.
- [B] fal, catalog. <https://fal.ai/api/models>
- [B] Runware, models and rules on data. <https://runware.ai/models>
- [B] Artificial Analysis, pictures and video, 31 December 2026; places are our count. <https://artificialanalysis.ai/image/models>
- [B] Together AI, list of models, changed on 30 December 2026. <https://docs.together.ai/docs/serverless-models>
- [B] Third Party Index, trouble notices and suppliers. <https://thirdpartyindex.com/vendors/runware>
- [A] Cloudflare, annual report for 2025, on Replicate. <https://d18rn0p25nwr6d.cloudfront.net/CIK-0001477333/21022618-435a-4199-bb2f-ae4ff7bd8f78.html>
