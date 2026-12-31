# 4.5.5 fal 与其他图片和视频卖家

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/comparisons/05-media-inference.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/comparisons/05-media-inference.md sha256:6fc38afbc185be8a -->

**类型：** 比较 4.5.5 · **核对日期：** 2026-12-31 · **问题：** 六家商店出售同样的图片和视频模型。它们有什么不同？ · **阅读时间：** 8 分钟

## 要点

- **对闭源模型来说，商店是中间商。** 我们比较了六家商店中多数都出售的十一个模型。Runware 以厂商价格出售其中九个。fal 有七个卖得比厂商贵，七个的中间值为 25%，最高达两倍。
- **对开放模型来说，价目表一片混乱。** 同样一张小图片，一家要 0.1 美分，另一家要 1.4 美分。
- **货架最宽的商店最慢。** 在中立测试中，两家小商店排在最前：Nunchux 约有 110 个条目，并有自己更快的模型版本；Prodia 有 72 个。
- **这些商店里的大多数视频模型，在别的地方运行。** 在 fal 占条目的 80%，在 Runware 占 97%。
- **所以选择取决于模型的种类，** 而不是哪家商店最好。

（利益冲突说明：Anthropic 是本页作者的开发者。Bessemer、Sequoia 和 NVIDIA 投资了 Anthropic 和 fal。这里的厂商之一 Google 持有 Anthropic 的一部分。fal、Runware、WaveSpeedAI 和 DeepInfra 也转售 Claude。Insight Partners 投资了 Runware 和 Anthropic，NVIDIA 和三星投资了 DeepInfra 和 Anthropic。各公司的页面列出了更多共同的投资者。）

## 并列比较

|  | [fal](../deep-dives/fal.md) | Replicate（Cloudflare） | Runware | WaveSpeedAI | Prodia | [DeepInfra](../deep-dives/deepinfra.md) |
|---|---|---|---|---|---|---|
| 在售条目 | 1,457 | 官方 401 个，用户上传的数千个 | 官方 532 个，用户上传的更多 | 1,252 | 72 | 71 |
| 标明模型由谁运行 | 是 | 否 | 是 | 否 | 部分标明 | 是 |
| 新账户可以同时运行 | 2 | 每分钟 600 个请求 | 没有固定上限 | 2 | 未找到 | 每个模型 200 个 |
| 保留完成的文件 | 7 天或更久 | 1 小时 | 7 天 | 最多 7 天 | 未找到 | 很短的时间 |
| 故障通知，2026 年 10 月至 12 月 | 1 | 自己没有发布；[Cloudflare 的页面](https://www.replicatestatus.com/)上有八天出现故障 | 19 | 2 | 未找到 | 41 条，由它自己的探测程序写下 |
| 融资额 | 仅 2026 年就有 16.5 亿美元 | 5,800 万美元，随后以 5,700 万美元出售 | 6,600 万美元 | 一轮小额融资 | 1,500 万美元 | 1.33 亿美元，用于其全部业务 |

各家商店清点货架的方式不同，把什么算作故障也由自己决定。这里没有 Together AI。自 2026 年 12 月底起，它[不再出售图片或视频模型](https://docs.together.ai/docs/serverless-models)。

![图 1. 转手模型的人可以加价，也可以不加。](../../../docs/assets/charts/media-ratio.svg)

**图 1. 转手模型的人可以加价，也可以不加。** 来源：价格页，2026 年 12 月 31 日，`data/calc/media_seller_ratio.csv`。在一份二十个闭源模型的更长清单上，fal 有十一个更贵，最高 2.4 倍（[它的页面](../deep-dives/fal.md)）。

加价落在字节跳动和 Google 的模型上。对 Seedance 2.5，fal 每秒要价 47 美分，字节跳动自己是 23 美分。对 Veo 3.1，六家的要价都与 Google 相同。大客户付多少，任何地方都没有公开。

有两家较小的商店，连闭源模型也卖得比厂商便宜。Nunchux 出售的七个中有两个便宜 10%；MachGen 对图片的要价是 Google 的 50% 至 60%，对视频则比 Google 贵 18%（`data/calc/media_two_more_sellers.csv`）。它们没有说明是怎么做到的。

![图 2. 开放的权重带来真正的竞争。厂商自己属于最贵之列。](../../../docs/assets/charts/media-open.svg)

**图 2. 开放的权重带来真正的竞争。厂商自己属于最贵之列。** 来源：价格页，2026 年 12 月 31 日，`data/calc/media_seller_ratio.csv`。

![图 3. 橱窗比厨房宽。](../../../docs/assets/charts/media-runs.svg)

**图 3. 橱窗比厨房宽。** 来源：各商店自己的目录，2026 年 12 月 31 日，`data/calc/media_who_runs.csv`，我们的统计。

商店之间也互相采购。Replicate 列出由 WaveSpeedAI 运行的模型。MiniMax、Runware 和 Runway 转售 fal 的 H3 Max。

**抢先不再是优势。** 我们跟踪了 2026 年下半年的五个新模型。五个都在同一天出现在 fal 和 Runware，其中三个就在发布当天。综合云 DeepInfra 只列出五个中的一个，而且晚了 112 天（`data/calc/media_listing_days.csv`）。

## 测试怎么说

![图 4. 短清单胜过一千个的清单。](../../../docs/assets/charts/media-speed.svg)

**图 4. 短清单胜过一千个的清单。** 测试测量的是时间。它没有说明经过改动的模型画出的图片是否同样好。来源：[Artificial Analysis](https://artificialanalysis.ai/video/models)，2026 年 12 月 31 日，名次由我们统计，`data/calc/media_seller_ranks.csv`。

| 卖家 | 受测模型数 | 第一 | 最后 | 由谁运行 | 等级 |
|---|---|---|---|---|---|
| Nunchux | 10 | 10 | 0 | 它的[价目表](https://www.nunchux.ai/pricing)称之为“Nunchux Optimized”：由它自己改动过的版本 | B |
| Prodia | 3 | 0 | 0 | 两个图片模型由自己运行。对视频模型 H3，它运行自己的更快版本，9 个在售版本中第 4；普通版第 7，交给合作伙伴 | B |
| MachGen | 5 | 1 | 0 | 没有标明。五个中有三个是改动过的版本 | B |
| DeepInfra | 6 | 0 | 1 | 六个都由自己运行 | B |
| Replicate | 10 | 0 | 1 | 没有标明。十三个在售版本中有六个是改动过的 | B |
| fal | 12 | 1 | 4 | 六个图片模型由自己运行。在那里，按中间值计，69% 的对手更快 | B |
| Runware | 12 | 2 | 3 | 只有普通版本。它的两个第一名是由它转手的模型 | B |
| WaveSpeedAI | 8 | 0 | 5 | 没有标明。它的 H3 快速版没有被测量 | B |

**测试无法显示什么。** 它一次只发一个请求，所以说明不了重负载下的情形。而且它比较的东西并不相同：Nunchux 是改动过的版本，Runware 是普通版本，其他家两者都有。有些商店的快速版没有列入，例如 fal 的 H3 Max。fal 唯一的第一名，是它将在 2027 年 1 月 4 日关闭的一个模型。

## 什么任务选哪一个

我们对上述事实的解读。只涉及标价。

| 任务 | 先看 | 因为 |
|---|---|---|
| 许多闭源模型，一张账单 | Runware | 六家中最接近厂商价格。不利之处：三个月里 19 条故障通知 |
| 最宽的选择，以及别人没有做出的快速版本 | fal | 1,457 个条目，以及 H3 Max。代价体现在闭源模型的价格上 |
| 一个开放模型，越快越好 | Nunchux，其次是 MachGen 和 Prodia | 在全部十个受测模型上，Nunchux 都是第一。先比较图片：它的版本是改动过的 |
| 你自己的模型 | Replicate，或 fal 和 Runware 按秒出租的机器 | 它们按计算时间收费，而不是按图片。在 Runware 要先提出申请 |
| 必须尽快消失的文件 | Replicate | 它在一小时后删除文件 |
| 同时用两家卖家 | 任意两家 | Figma 在其[供应商清单](https://www.figma.com/sub-processors/)中列出 fal 和 Replicate，在列出 Replicate 的十一家公司中，另有五家也是如此 |

## 什么会改变这个答案

- **对快速版本的测试。** 如果由中立方测量 H3 Max，fal 可能一天之内从后面升到前面，也可能不会。
- **加价的终结。** fal 明天就可以按厂商价格出售。那样，货架最宽的商店也会是便宜的商店。
- **只卖给一家商店的厂商。** 到目前为止，厂商卖给所有人。
- **更多好的开放模型。** 它们从厂商手中拿走定价权，把工作交给拥有快速引擎的公司。

半导体行业最接近的类比是通过目录分销商进行的芯片贸易。对品牌件，各分销商的差别在服务上，其中一家加价更多。对多家都能制造的标准件，价格就是一场混战。这个类比在时间上不成立：一款芯片会在目录里保留十年，而这些模型有一半几周后就不见了。

## 相关页面

- [4.3.5 fal](../deep-dives/fal.md) 与 [4.3.6 DeepInfra](../deep-dives/deepinfra.md)
- [4.4.5 图片、视频与语音：五家短简介](../profiles/05-media-and-voice.md)
- [4.6.7 丢掉的领先](../case-studies/07-lost-lead.md)，Replicate 的故事
- [3.13 媒体与多模态框架](../../part-3-frameworks/layers/3.13-media-frameworks.md) 与 [2.14 多模态与媒体生成](../../part-2-techniques/cards/2.14-multimodal-media.md)

## 来源（保留原文）

- [B] Price pages and catalogs of the six shops and the makers, 31 December 2026. A link for each price stands in `data/media_prices.csv`.
- [B] fal, catalog. <https://fal.ai/api/models>
- [B] Runware, models and rules on data. <https://runware.ai/models>
- [B] Artificial Analysis, pictures and video, 31 December 2026; places are our count. <https://artificialanalysis.ai/image/models>
- [B] Together AI, list of models, changed on 30 December 2026. <https://docs.together.ai/docs/serverless-models>
- [B] Third Party Index, trouble notices and suppliers. <https://thirdpartyindex.com/vendors/runware>
- [A] Cloudflare, annual report for 2025, on Replicate. <https://d18rn0p25nwr6d.cloudfront.net/CIK-0001477333/21022618-435a-4199-bb2f-ae4ff7bd8f78.html>
