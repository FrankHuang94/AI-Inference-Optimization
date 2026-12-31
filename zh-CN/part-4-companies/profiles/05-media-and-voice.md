# 4.4.5 图片、视频与语音：五家短简介

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/profiles/05-media-and-voice.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/profiles/05-media-and-voice.md sha256:7a680682b95cebb3 -->

**类型：** 短简介 4.4.5 · **核对日期：** 2026-12-31 · **问题：** 谁出售由模型制作的图片、活动影像和声音，用的是什么软件？ · **阅读时间：** 10 分钟

## 如何阅读这些简介

本页涵盖 Runware、WaveSpeedAI、Decart、Deepgram 和 ElevenLabs。前两家出售其他公司的模型，后两家出售自己的，Decart 两者都做一些。每篇简介次序相同：公司、产品与价格、软件、外部证据、麻烦、我们的判断。

- **名次**（如“65 个中第 28”）由我们于 2026 年 12 月 31 日在 Artificial Analysis 的榜单中统计（等级 B）。该网站一次只发一个请求，所以它的时间说明不了重负载下的情形。
- *内核*是在一种芯片上完成一项计算的小程序。
- **五家的引擎都不公开。** 只有引擎周围的一些部件是开源的。
- **五家中有四家在向机器靠拢。** Runware 建造装满芯片的集装箱，Decart 为三家厂商编写内核，Deepgram 和 ElevenLabs 运行自己的机器。只有 WaveSpeedAI 什么都不想拥有。这是我们的解读。
- 这一行最大的卖家 [fal](../deep-dives/fal.md) 有自己的一页。六家图片商店的[比较在这里](../comparisons/05-media-inference.md)。

（利益冲突说明：Anthropic 是本页作者的开发者。Insight Partners 投资了 Runware 和 [Anthropic](https://www.anthropic.com/news/series-h)，Sequoia 和 NVIDIA 投资了 Decart 和 Anthropic，NVIDIA 也投资了 Deepgram，至少十一位投资者同时投资了 ElevenLabs 和 Anthropic。据新闻报道，Anthropic 在 2026 年夏天[就收购 Decart 谈判](https://www.techtimes.com/articles/331388/20261124/amazon-decart-acquisition-reported-75b-buys-chip-software-founders-not-lucy-oasis-models.htm)，价格约 60 亿美元，后来退出（等级 E）。其买家 Amazon 持有 Anthropic 的一部分。ElevenLabs 向 Anthropic 提供语音，并购买 Claude。Runware 和 WaveSpeedAI 转售 Claude。）

<a id="runware"></a>

## Runware

**公司。** 2023 年成立，独立。融资 6,600 万美元。收入没有公开。

**产品与价格。** 通往许多厂商 532 个模型的一个接口，按图片或视频付费，价格等于或接近厂商价格。经申请后，可按秒租用芯片运行客户自己的代码。自 2026 年秋天起，还有装在集装箱里的整座计算中心。

**软件。** 一个闭源引擎，以及共用一个模型仓库的路由软件。对客户自己的语言模型，它使用开源的 vLLM。它的特别想法在芯片周围。同一型号的租用 GPU 结果差别很大，公司[查出原因](https://runware.ai/about)在旁边处理器的主频。于是它自己建造服务器（自述，等级 D）。开发者需要一把密钥，改一个名字就能更换模型。

![图 1. 2027 年的目标，是 Runware 原打算在 2026 年底建成的 24 倍。](../../../docs/assets/charts/voice-runware.svg)

**图 1. 2027 年的目标，是 Runware 原打算在 2026 年底建成的 24 倍。** 已完成多少集装箱并不清楚。来源：Runware 2026 年 10 月的[博文](https://runware.ai/blog/runware-factory-sonic-pods-nvidia-dsx-pod)及其关于集装箱的页面，等级 D。计划的七个地区中，12 月有一个已上线。

**外部证据。** 慢。它有十二个模型被测量。在三个上最后，在由合作伙伴代为运行的两个上第一。在它自己运行的九个上，五分之四的对手更快。我们没有找到对集装箱的测试。

**麻烦。** 九十天里十九起[事件](https://thirdpartyindex.com/vendors/runware)，其中八起按它自己的标记为重大（由 Third Party Index 统计）。它自己的页面对服务过多少请求说法不一：100 亿或 200 亿。

**判断。** 一家想成为建造者的商店。**2027 年留意：** 有多少集装箱建成并在工作。

<a id="wavespeedai"></a>

## WaveSpeedAI

**公司。** 2025 年成立，位于新加坡，独立，2025 年 11 月约十几人。创始人当时说[每年 1,000 万美元](https://uniqueresearch.substack.com/p/unique-research-2025-11-08-03)，为年化收入（新闻报道，等级 E）。

**产品与价格。** 通过一个接口提供一千多个图片、视频、声音和文字模型，使用预付额度。它的芯片全部是租的。创始人说，对年轻公司来说购买芯片“极其危险”。

**软件。** 引擎是闭源的。它最有名的想法则是免费的。*First Block Cache* 会问：自上一步以来，模型的第一部分是否几乎没有变化？如果是，就跳过其余部分。创始人在 2025 年 1 月、公司成立之前[发表了它](https://raw.githubusercontent.com/chengzeyi/ParaAttention/ab771b46e6fa25cbdb7654437533650608b093c4/README.md)。自 2025 年 8 月起，它是使用最多的图片模型开源库 Diffusers 的一部分。在一块小芯片上制作一张图片，不用它时 26.4 秒，用最大胆的设置时 13.8 秒（自己的测试，等级 C）。

![图 2. 同一个模型，一家店里三种价格。](../../../docs/assets/charts/voice-wavespeed.svg)

**图 2. 同一个模型，一家店里三种价格。** 来源：[WaveSpeedAI](https://wavespeed.ai/models/wavespeed-ai/minimax-h3/text-to-video)，2026 年 12 月 31 日，等级 B。

**外部证据。** 在八个受测模型中有五个最后。它自己的 MiniMax H3 版本不在测试中。

**麻烦。** 九十天里两起它称为重大的[事件](https://thirdpartyindex.com/vendors/wavespeedai)，最长 22 分钟（由 Third Party Index 统计）。它没有标明模型由谁运行。

**判断。** 一个好想法及早送出，带来了第一批客户。任何对手也都能使用它。**2027 年留意：** 对其自有 H3 版本的中立测试。

<a id="decart"></a>

## Decart

**公司。** 2023 年成立，位于特拉维夫和美国，据其页面一百多人。**它将被拆分。** 2026 年 11 月，Amazon 同意收购让芯片更快的软件及其团队。该出售[需要批准](https://www.aboutamazon.com/news/company-news/amazon-decart-ai-optimization)，到 12 月底尚未完成。实时视频模型不在其中。

**产品与价格。** 名为 DOS 的软件通过合同提供给云和实验室。视频模型实时改变正在播放的画面，[每秒 2 美分](https://docs.platform.decart.ai/getting-started/pricing)。

**软件。** DOS 同时改动内核、编译器及其周围的程序，适用于 NVIDIA、Google 和 Amazon 的芯片。它是闭源的。没有合同谁也无法试用。

![图 3. 部分的价格将高于整体。](../../../docs/assets/charts/voice-decart.svg)

**图 3. 部分的价格将高于整体。** 来源：新闻报道，2026 年，等级 E；出售尚未完成。价格的一部分是给留任五年的人的报酬。

**外部证据。** 我们没有找到。最好的数字来自买方：Decart 的视频在 Amazon 的芯片上[速度是 GPU 的四倍，成本为其一半](https://www.aboutamazon.com/news/aws/trainium-3-ultraserver-faster-ai-training-lower-cost)。没有写明模型和对比的芯片。

**麻烦。** 悬而未决的问题是，DOS 是否会继续支持 NVIDIA 和 Google 的芯片。Amazon 对此没有说法。

**判断。** 为一支让芯片多干活的小团队付出的年度最高价。支持它的理由建立在宣称之上。**2027 年留意：** 出售是否完成，之后谁可以使用 DOS。

<a id="deepgram"></a>

## Deepgram

**公司。** 2015 年由物理学家创立，位于旧金山，独立，280 人。最近一轮在 2026 年 1 月，以 13 亿美元的估值融资 1.3 亿美元。10 月，它同意收购开源语音框架 Pipecat 的制作者 Daily。

**产品与价格。** 主要是语音转文字；也有语音和完整的电话智能体。实时转写[每分钟 0.0077 美元](https://aws.amazon.com/marketplace/pp/prodview-3ol7xj7qom2nu)。它可以作为服务运行，在 Amazon 的云上运行，或作为容器在客户自己的芯片上运行。

**软件。** 自己的引擎和模型，都是闭源的。提供容器在这类公司中并不常见。它在[小而便宜的 NVIDIA 卡](https://developers.deepgram.com/docs/self-hosted-deployment-environments)上运行，但必须始终能连到 Deepgram 的许可服务器。

![图 4. 在会说话的机器的账单里，“听”占 1.5%。](../../../docs/assets/charts/voice-deepgram.svg)

**图 4. 在会说话的机器的账单里，“听”占 1.5%。** 来源：客户 [Meduzzen](https://meduzzen.com/blog/build-ai-voice-agent-backend/)，2026 年 4 月，等级 C。合计约每分钟 62 美分。

**外部证据。** 它的模型 Nova-3 在 65 个在售版本中最快，错误率第 28，价格第 41。它自己的语音在听众投票中 121 个中第 88。

**麻烦。** 九十天里[二十起事件](https://thirdpartyindex.com/vendors/deepgram)，其中四起按它自己的标记为重大（由 Third Party Index 统计）。有两起击中了弱点：2026 年 11 月 29 日，客户自己的机器有两小时连接许可服务器不正常；12 月 7 日有 14 分钟完全连不上。Amazon 曾写道，搬到它的芯片上，每一美元多得“11% 至 70%”的工作。11 月，该[博文](https://aws.amazon.com/blogs/machine-learning/how-deepgram-optimized-voice-ai-at-scale-with-aws-trainium/)“为求准确”作了修改，这个数字不见了。

**判断。** 在便宜的卡上跑得快，而这一行的开放模型正在追上来。**2027 年留意：** Daily 的收购是否完成，以及关于 Trainium 的数字会不会附带基线重新出现。

<a id="elevenlabs"></a>

## ElevenLabs

**公司。** 2022 年成立，位于伦敦、纽约和华沙，独立。2026 年 9 月，员工股份以 220 亿美元的估值转手。首席执行官给出的年化收入是 [6 亿美元](https://techcrunch.com/2026/09/24/twenty-minutes-with-the-ceo-of-elevenlabs-now-reportedly-valued-at-22-billion/)，4 月时为 5 亿美元。

**产品与价格。** 文字转语音、语音转文字、音乐和电话智能体。一千个字符约合一分钟语音，收费 [4 至 8 美分](https://elevenlabs.io/pricing/api)。2026 年 5 月，它降价最多 55%。

**软件。** 全部自有并且闭源。就我们所知，它没有公布过关于其引擎的任何内容。它在 Google 租用机器，并在增建自己的，计划再加 [15 兆瓦](https://elevenlabs.io/blog/nvidia)。

![图 5. 宣传的延迟与实测的延迟。](../../../docs/assets/charts/voice-elevenlabs.svg)

**图 5. 宣传的延迟与实测的延迟。** 来源：ElevenLabs 的价格页和文档；Artificial Analysis，2026 年 12 月，等级 B。公司自己的数字没有计入网络。

**外部证据。** 听众投票把它的两个语音排在 121 个中第 5 和第 6。它便宜而快速的 Flash v2.5 排第 71，第 3 版 Conversational 排第 22。没有别的在售版本能像它的 v4 Turbo 那样又好又快。它的转写错误在 65 个中第二少。

**麻烦。** 九十天里四十八起[事件](https://thirdpartyindex.com/vendors/elevenlabs)，其中十七起按它自己的标记为重大（由 Third Party Index 统计）。2026 年 5 月，记者、旁白员和配音演员在伊利诺伊州提起[拟议的集体诉讼](https://www.loevy.com/wp-content/uploads/2026/05/Eleven-Labs-BIPA-Complaint.pdf)，称 ElevenLabs 未经同意用他们的声音进行训练。类似的诉讼点名了 Amazon、Google 和 Microsoft（[新闻报道](https://capitolnewsillinois.com/news/tech-giants-sued-over-stealing-voices-of-well-known-journalists-voice-actors-to-train-ai/)，等级 E）。尚无任何裁定。

**判断。** 最受喜爱的声音，价格在下降，对手以一半的价格紧随其后。**2027 年留意：** 外部实测的延迟能否降到宣传的水平。

## 相关页面

- [4.4 三十五家公司短简介](README.md) · [4.3.5 fal](../deep-dives/fal.md) · [4.5.5 fal 与其他图片和视频卖家](../comparisons/05-media-inference.md)
- [3.13 媒体与多模态框架](../../part-3-frameworks/layers/3.13-media-frameworks.md) 与 [2.14 多模态与媒体生成](../../part-2-techniques/cards/2.14-multimodal-media.md)

## 来源（保留原文）

- [B] Artificial Analysis, pictures, video and speech, 31 December 2026; places are our count. <https://artificialanalysis.ai/image/models>
- [B] Price pages of the five firms, 31 December 2026. A link for each price stands in `data/media_prices.csv`.
- [C] Meduzzen (2026-04-13). A phone agent and its bill. <https://meduzzen.com/blog/build-ai-voice-agent-backend/>
- [C] WaveSpeedAI's founder, ParaAttention. <https://raw.githubusercontent.com/chengzeyi/ParaAttention/ab771b46e6fa25cbdb7654437533650608b093c4/README.md>
- [D] Amazon (2026-11-23). Agreement with Decart. <https://www.aboutamazon.com/news/company-news/amazon-decart-ai-optimization>
- [D] Runware (2026-10-30). Factory for containers. <https://runware.ai/blog/runware-factory-sonic-pods-nvidia-dsx-pod>
