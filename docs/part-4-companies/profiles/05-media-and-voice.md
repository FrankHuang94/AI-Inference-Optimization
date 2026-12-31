# 4.4.5 Pictures, video and voice: five short profiles

**Type:** short profiles 4.4.5 · **Checked:** 2026-12-31 · **Question:** who sells pictures, moving pictures and voices made by models, and with what software? · **Reading time:** 10 minutes

## How to read these profiles

This page covers Runware, WaveSpeedAI, Decart, Deepgram and ElevenLabs. The first two sell other firms' models, the last two their own. Decart does something of both. Each profile has the same order: the firm, the offer and its price, the software, outside evidence, trouble, our judgment.

- **Places** such as "28th of 65" are our count in the lists of Artificial Analysis on 31 December 2026 (grade B). The site sends one request at a time, so its times say nothing about heavy load.
- A *kernel* is a small program for one calculation on one chip.
- **All five keep their engines closed.** Only pieces around them are open.
- **Four of the five move toward the machine.** Runware builds containers full of chips, Decart writes kernels for three makers, Deepgram and ElevenLabs run machines of their own. Only WaveSpeedAI wants to own nothing. That is our reading.
- The largest seller of this trade, [fal](../deep-dives/fal.md), has its own page. Six shops for pictures are [compared here](../comparisons/05-media-inference.md).

(Conflict note: Anthropic made the author of this page. Insight Partners has invested in Runware and [Anthropic](https://www.anthropic.com/news/series-h), Sequoia and NVIDIA in Decart and Anthropic, NVIDIA in Deepgram as well, and at least eleven investors in both ElevenLabs and Anthropic. By the press Anthropic [negotiated to buy Decart](https://www.techtimes.com/articles/331388/20261124/amazon-decart-acquisition-reported-75b-buys-chip-software-founders-not-lucy-oasis-models.htm) for about $6 billion in the summer of 2026 and withdrew (grade E). Amazon, its buyer, owns a part of Anthropic. ElevenLabs supplies voices to Anthropic and buys Claude. Runware and WaveSpeedAI resell Claude.)

## Runware

**The firm.** Founded 2023, independent. It has raised $66 million. Revenue is not public.

**Offer and price.** One interface to 532 models of many makers, paid by the picture or clip, at the makers' prices or close to them. Chips by the second for a customer's own code, after a request. And since autumn 2026 whole computing centers in containers.

**Software.** A closed engine and a router with one shared store of models. For customers' own language models it uses the open vLLM. Its special idea lies around the chip. Rented GPUs of the same type had given very different results, and the firm [traced it](https://runware.ai/about) to the clock of the processor beside them. So it built its own servers (its account, grade D). A developer needs a key and changes the model by changing a name.

![Bar chart in megawatts: goal for 2027 1,000, sites in talks 397, containers to be assembled by the end of 2026 41.](../../assets/charts/voice-runware.svg)

**Figure 1. The goal for 2027 is 24 times what Runware meant to have built by the end of 2026.** How many containers are finished is not known. Source: Runware's [post](https://runware.ai/blog/runware-factory-sonic-pods-nvidia-dsx-pod) of October 2026 and its page on the containers, grade D. One of seven planned regions was live in December.

**Outside evidence.** Slow. Twelve of its models are measured. It is last with three, and first with two that partners run for it. With the nine that it runs itself four fifths of the rivals are faster. We found no test of the containers.

**Trouble.** Nineteen [incidents](https://thirdpartyindex.com/vendors/runware) in ninety days, eight of them large by its own mark (count of Third Party Index). Its own pages disagree on how many requests it has served: 10 billion or 20.

**Judgment.** A shop that wants to become a builder. **To watch in 2027:** how many containers stand and work.

## WaveSpeedAI

**The firm.** Founded 2025, Singapore, independent, about a dozen people in November 2025. The founder then spoke of [$10 million a year](https://uniqueresearch.substack.com/p/unique-research-2025-11-08-03), a run rate (press, grade E).

**Offer and price.** More than a thousand models for pictures, clips, sound and text by one interface, with prepaid credit. It rents all its chips. The founder calls buying them "extremely dangerous" for a young firm.

**Software.** The engine is closed. Its best-known idea is free. *First Block Cache* asks whether the first part of a model hardly changed since the last step. If so, it skips the rest. The founder [published it](https://raw.githubusercontent.com/chengzeyi/ParaAttention/ab771b46e6fa25cbdb7654437533650608b093c4/README.md) in January 2025, before the firm. Since August 2025 it is part of Diffusers, the most used open library for picture models. One picture on a small chip took 26.4 seconds without it and 13.8 with its boldest setting (own test, grade C).

![Bar chart of the price of one second of MiniMax H3 at WaveSpeedAI: 10 cents through the maker, 8 cents on its own engine, 4 cents on sale.](../../assets/charts/voice-wavespeed.svg)

**Figure 2. The same model, three prices in one shop.** Source: [WaveSpeedAI](https://wavespeed.ai/models/wavespeed-ai/minimax-h3/text-to-video), 31 December 2026, grade B.

**Outside evidence.** Last with five of eight measured models. Its own version of MiniMax H3 is not in the test.

**Trouble.** Two [incidents](https://thirdpartyindex.com/vendors/wavespeedai) in ninety days that it calls large, of 22 minutes at most (count of Third Party Index). It does not mark who runs a model.

**Judgment.** A good idea, given away early, brought the first customers. Any rival can use it, too. **To watch in 2027:** a neutral test of its own version of H3.

## Decart

**The firm.** Founded 2023, Tel Aviv and the United States, a little over a hundred people by its own page. **It is to be split.** In November 2026 Amazon agreed to buy the software that speeds up chips, together with its team. The sale [needs approval](https://www.aboutamazon.com/news/company-news/amazon-decart-ai-optimization) and had not closed at the end of December. The live video models stay outside.

**Offer and price.** The software, named DOS, goes to clouds and labs by contract. The video models change a running picture live, for [2 cents a second](https://docs.platform.decart.ai/getting-started/pricing).

**Software.** DOS changes kernels, compiler and the program around them at once, for chips of NVIDIA, Google and Amazon. It is closed. Nobody can try it without a contract.

![Two bars: the whole company at about 4 billion dollars in May 2026, its software and team at about 7.5 billion in November 2026.](../../assets/charts/voice-decart.svg)

**Figure 3. The part is to cost more than the whole.** Source: press, 2026, grade E; the sale is not closed. A part of the price is pay for people who stay five years.

**Outside evidence.** None that we found. The best figure comes from the buyer: Decart's video ran [four times faster at half the cost of GPUs](https://www.aboutamazon.com/news/aws/trainium-3-ultraserver-faster-ai-training-lower-cost) on Amazon's chip. Model and rival chip are not named.

**Trouble.** The open question is whether DOS will go on working on the chips of NVIDIA and Google. Amazon says nothing about it.

**Judgment.** The highest price of the year for a small team that makes chips do more. The case for it rests on claims. **To watch in 2027:** whether the sale closes, and who may use DOS after it.

## Deepgram

**The firm.** Founded 2015 by physicists, San Francisco, independent, 280 people. Last round $130 million at $1.3 billion in January 2026. In October it agreed to buy Daily, the maker of the open voice framework Pipecat.

**Offer and price.** Text from speech above all; also voices and whole phone agents. Live transcription costs [$0.0077 a minute](https://aws.amazon.com/marketplace/pp/prodview-3ol7xj7qom2nu). It can run as a service, on Amazon's cloud, or as a container on the customer's own chips.

**Software.** An engine and models of its own, both closed. The container is unusual among such firms. It runs on [small, cheap NVIDIA cards](https://developers.deepgram.com/docs/self-hosted-deployment-environments), but it must always reach Deepgram's license server.

![One stacked bar for a minute of a phone agent: language models 31 cents, machines and phone line 20, voice 10, listening 0.92, a second transcript 0.35.](../../assets/charts/voice-deepgram.svg)

**Figure 4. Listening is 1.5% of the bill for a talking machine.** Source: [Meduzzen](https://meduzzen.com/blog/build-ai-voice-agent-backend/), a customer, April 2026, grade C. About 62 cents a minute in all.

**Outside evidence.** Its model Nova-3 is the fastest of 65 offers, 28th for errors and 41st for price. Its own voice stands 88th of 121 in the votes of listeners.

**Trouble.** [Twenty incidents](https://thirdpartyindex.com/vendors/deepgram) in ninety days, four of them large by its own mark (count of Third Party Index). Two hit the weak spot. Customers' own machines had trouble with the license server for two hours on 29 November 2026 and could not reach it for 14 minutes on 7 December. Amazon had written that moving to its chip gives "11 to 70 percent" more work for a dollar. In November the [post](https://aws.amazon.com/blogs/machine-learning/how-deepgram-optimized-voice-ai-at-scale-with-aws-trainium/) was changed "for accuracy", and the number is gone.

**Judgment.** Speed on cheap cards, in a trade in which open models catch up. **To watch in 2027:** whether Daily closes, and whether the Trainium number returns with a baseline.

## ElevenLabs

**The firm.** Founded 2022, London, New York and Warsaw, independent. Employees' shares changed hands at $22 billion in September 2026. The chief executive gave a run rate of [$600 million](https://techcrunch.com/2026/09/24/twenty-minutes-with-the-ceo-of-elevenlabs-now-reportedly-valued-at-22-billion/) a year, after $500 million in April.

**Offer and price.** Voices from text, text from speech, music and phone agents. A thousand characters, about a minute of speech, cost [4 to 8 cents](https://elevenlabs.io/pricing/api). In May 2026 it cut prices by up to 55%.

**Software.** All its own and closed. It has published nothing about its engine that we found. It rents machines at Google and builds up its own, with [15 megawatts](https://elevenlabs.io/blog/nvidia) more planned.

![Three lines in milliseconds. Flash: advertised 75 to 100, measured 170. Version 4 Turbo: advertised 100, measured 203. Version 3 Conversational: advertised 165 to 280, measured 315.](../../assets/charts/voice-elevenlabs.svg)

**Figure 5. Advertised delay and measured delay.** Source: ElevenLabs' price page and documentation; Artificial Analysis, December 2026, grade B. The firm's own figures leave out the network.

**Outside evidence.** Listeners voted two of its voices 5th and 6th of 121. Its cheap fast one, Flash v2.5, came 71st, and version 3 Conversational 22nd. No other offer was both as good and as fast as its v4 Turbo. Its transcription has the second-fewest errors of 65.

**Trouble.** Forty-eight [incidents](https://thirdpartyindex.com/vendors/elevenlabs) in ninety days, seventeen of them large by its own mark (count of Third Party Index). In May 2026 journalists, narrators and voice actors filed a [proposed class action](https://www.loevy.com/wp-content/uploads/2026/05/Eleven-Labs-BIPA-Complaint.pdf) in Illinois. They say that ElevenLabs used their voices for training without consent. Similar suits name Amazon, Google and Microsoft ([press](https://capitolnewsillinois.com/news/tech-giants-sued-over-stealing-voices-of-well-known-journalists-voice-actors-to-train-ai/), grade E). Nothing is decided.

**Judgment.** The best-loved voices, at falling prices, with rivals close behind at half the price. **To watch in 2027:** whether the outside delay comes down to the advertised one.

## Related pages

- [Thirty-five short profiles](README.md) · [fal](../deep-dives/fal.md) · [six media shops compared](../comparisons/05-media-inference.md)
- [Media frameworks](../../part-3-frameworks/layers/3.13-media-frameworks.md) and [pictures, video and sound](../../part-2-techniques/cards/2.14-multimodal-media.md)

## Sources

- [B] Artificial Analysis, pictures, video and speech, 31 December 2026; places are our count. <https://artificialanalysis.ai/image/models>
- [B] Price pages of the five firms, 31 December 2026. A link for each price stands in `data/media_prices.csv`.
- [C] Meduzzen (2026-04-13). A phone agent and its bill. <https://meduzzen.com/blog/build-ai-voice-agent-backend/>
- [C] WaveSpeedAI's founder, ParaAttention. <https://raw.githubusercontent.com/chengzeyi/ParaAttention/ab771b46e6fa25cbdb7654437533650608b093c4/README.md>
- [D] Amazon (2026-11-23). Agreement with Decart. <https://www.aboutamazon.com/news/company-news/amazon-decart-ai-optimization>
- [D] Runware (2026-10-30). Factory for containers. <https://runware.ai/blog/runware-factory-sonic-pods-nvidia-dsx-pod>
