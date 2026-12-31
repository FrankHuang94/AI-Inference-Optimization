# 4.6.7 丢掉的领先

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/case-studies/07-lost-lead.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/case-studies/07-lost-lead.md sha256:5ed47b6acb748f47 -->

**类型：** 商业案例 4.6.7 · **核对日期：** 2026-12-31 · **问题：** Replicate 是第一个让任何人用一行代码运行开放模型的地方。为什么 fal 超过了它？ · **阅读时间：** 7 分钟

## 要点

- **领先曾经很大。** 2023 年 12 月，程序员每月下载 Replicate 的客户端程序 139,000 次，fal 的 11,000 次。
- **它在 2026 年 3 月结束。** 到那时 fal 的下载次数更多。在销售额上，fal 大概早已超过（我们的解读；Replicate 从未给出数字）。
- **Replicate 于 2025 年 12 月以 5,700 万美元出售，** 大约等于投资者投入的钱，是其最近一次估值的六分之一。
- **出售一年后，它很快，但芯片贵。** 两家都出售的六个开放图片模型中，它有五个领先于 fal；三个视频模型中有两个落后。出售时它的情况如何，我们不知道。
- **我们的解读：** Replicate 出售一个摆满任何人的每个模型的货架。fal 出售由自己工程师调优、经过挑选的图片和视频模型。流量大的客户为后者付钱。

（利益冲突说明：Anthropic 是本页作者的开发者。Sequoia 和 NVIDIA 投资了 [Replicate](https://replicate.com/blog/series-b)、[fal](../deep-dives/fal.md) 和 Anthropic，Google 投资了 fal 和 Anthropic。Replicate 的所有者 Cloudflare 转售 Claude。）

## 事情经过

![图 1. 三个好年头，然后是两个安静的年头。](../../../docs/assets/svg/lost-timeline.svg)

**图 1. 三个好年头，然后是两个安静的年头。** 来源：申报文件、博文和更新日志，2020 至 2026 年，见 `data/milestones.csv` 中的各行，等级 A 至 E。

**想法。** Ben Firshman 做过 Docker Compose，一个能同时启动装在盒子里的几个程序的知名工具。Andreas Jansson 曾在 Spotify 从事机器学习。他们的第一个产品是实验的版本控制，失败了：[“其他人并不真的想要这个”](https://latent.space/p/replicate)。第二个是 Cog，一个把模型和它所需的一切打包在一起的免费程序。上面再加一个网站：任何打包好的模型都能用一行代码运行，它睡着时没有人付钱。

**转机。** 2022 年 8 月，图片模型 Stable Diffusion 问世。突然间，成千上万的程序员想运行一个开放模型。2023 年 12 月，Replicate 统计有 [200 万注册用户和 30,000 名付费客户](https://replicate.com/blog/series-b)（自己的数字，等级 D）。到 7 月 12 日，它已出售 [3,240 万美元的股份](https://www.sec.gov/Archives/edgar/data/1984806/000198480623000001/xslFormDX01/primary_doc.xml)（申报文件，等级 A），12 月宣布 4,000 万美元。

**裂缝。** 陌生人打包的模型会一直睡着，直到有人调用它。“是的，我们的冷启动很糟糕”，Firshman 在 2024 年 2 月[写道](https://news.ycombinator.com/item?id=39414222)。[一位用户](https://news.ycombinator.com/item?id=39413466)说启动要 2 至 3 分钟，最差 30 分钟，并根据 [Replicate 自己的文档](https://news.ycombinator.com/item?id=39414420)说这些时间全部计费。Firshman [回答](https://news.ycombinator.com/item?id=39414241)说只有一部分，即设置阶段计费，并让人[更正](https://news.ycombinator.com/item?id=39414648)了文档。货架上的许多模型[“没有很好地优化”](https://latent.space/p/replicate)，Firshman 同月说道。语言模型的调优在 2024 年 12 月终止。2025 年 1 月出现了[“官方模型”](https://replicate.com/changelog/2025-01-29-official-models)，始终在线，按图片付费。这时距承认问题已有一年。

**结局。** 2025 年 12 月 1 日，Cloudflare 买下该公司。创始人给出的理由是：[“AI 应用不再只是运行模型。”](https://blog.cloudflare.com/why-replicate-joining-cloudflare/)

## 数字

![图 2. fal 在出售四个月后超过，而 Replicate 继续增长。](../../../docs/assets/charts/lost-downloads.svg)

**图 2. fal 在出售四个月后超过，而 Replicate 继续增长。** 来源：npm，即 JavaScript 的软件包仓库，截至 2026 年 12 月的每月计数，等级 A。机器和人都计算在内。Python 不在计数之中。

|  | Replicate | fal |
|---|---|---|
| 2023 年夏天之后的融资 | 我们没有找到，长达 29 个月 | 仅 2025 年就有 4,900 万、1.25 亿和 1.4 亿美元 |
| 销售额 | 只有外部估计，而且互相矛盾 | 2025 年 7 月[每年超过 9,500 万美元](https://techcrunch.com/2025/10/21/sources-multimodal-ai-startup-fal-ai-already-raised-at-4b-valuation)（一位投资者，等级 E） |
| 货架 | 约 50,000 个模型（Cloudflare，2025 年 11 月） | 经过挑选的模型 |
| 人员 | 37 人（外部估计，2024 年底） | 超过 150 人，两年之后（2026 年 12 月） |

![图 3. 有一个价格四十个月没有动过。](../../../docs/assets/charts/lost-price.svg)

**图 3. 有一个价格四十个月没有动过。** 来源：[Replicate](https://replicate.com/pricing)、Modal、Runware 和 DeepInfra 的价目表，2026 年 12 月 30 日和 31 日，一块 80 GB 的 A100，等级 B。Modal 对处理器另外收费。fal 没有列出 A100。对 H100，它要价 4.50 美元，Replicate 为 5.49 美元。

现成的模型是另一回事。它们在两家价格差不多。在两家都出售的 29 个模型中，Replicate 有 11 个更便宜，fal 有 3 个（[一份外部清单](https://www.teamday.ai/blog/fal-ai-vs-replicate-comparison)，2026 年 12 月，等级 E）。

## 复算

- **下载。** 2023 年 12 月：139,000 / 11,000 = Replicate 为 13 倍。2026 年 12 月：949 万 / 300 万 = fal 为 3.2 倍。
- **出售。** 5,740 万美元有三部分：完成时的 4,440 万美元，已扣除公司自己的 360 万美元现金；扣留 5 至 36 个月的 950 万美元；以及 350 万美元的未付账单。所以股东立即得到约 4,800 万美元，如果其余部分也付清，则约为 5,750 万美元。投资者投入了 5,780 万美元。创始人和员工也持有股份。与最近一次估值 3.5 亿美元（新闻报道，等级 E）相比，这是 16%，约六分之一。
- **对资金的等待。** 最近一轮融资始于 2023 年 6 月 28 日。出售是在 2025 年 12 月 1 日。这是 29 个月。

![图 4. 卖得的钱等于投入的钱。](../../../docs/assets/charts/lost-sale.svg)

**图 4. 卖得的钱等于投入的钱。** 来源：Cloudflare 截至 2025 年 12 月的[年报](https://d18rn0p25nwr6d.cloudfront.net/CIK-0001477333/21022618-435a-4199-bb2f-ae4ff7bd8f78.html)，等级 A；2021 至 2023 年的各轮融资，等级 A 和 E；估值据新闻报道，等级 E。

## 未披露的内容

- 销售额、亏损，以及语言模型所占的比例。
- 是否还有别人想买。
- 离开的客户。我们在一个论坛上找到了个人的说法，没有具名的公司。

## 启示

![图 5. 广度对深度。](../../../docs/assets/svg/lost-models.svg)

**图 5. 广度对深度。** 来源：我们对两家公司博文和演讲的解读，2023 至 2026 年。

**易用是一扇门，不是一堵墙。** 一行代码带来了两百万注册用户。按我们的解读，它没有留住流量大的客户，他们需要的是清醒、快速、有人照料的模型。没有哪家公司具名说自己因此离开。

**专注有了回报。** fal 的创始人[拒绝](https://latent.space/p/fal)托管语言模型：“不是好生意”。Replicate 在 2023 年凭借 Llama 2 迎来最强的一周，比对手晚几个月才按词元出售语言模型，一年后又放弃了对它们的调优。

**有什么与这个故事相反。** Replicate 的使用量持续增长，出售之后也是如此。出售可能是一种选择，而不是失败。创始人既没有提到 fal，也没有提到钱。而且在 2026 年 12 月 Artificial Analysis 的测试中，六个开放图片模型里它有五个比 fal 快，部分使用了改动过的模型版本（`data/calc/media_seller_ranks.csv`，只有名次）。在视频上，三个中有两个落后。

**对下一位领先者的检验：** 账单最大的客户需要什么？那个易用的产品能给吗？

## 相关页面

- [4.3.5 fal](../deep-dives/fal.md) · [4.5.5 fal 与其他图片和视频卖家](../comparisons/05-media-inference.md) · [4.5.2 Modal 与其他无服务器平台](../comparisons/02-serverless-platforms.md)
- [4.8 交易](../4.08-deals.md) · [4.6.1 推理云的估值为何如此之高](01-valuations.md)

## 来源（保留原文）

- [A] Replicate (2023-07). Form D. <https://www.sec.gov/Archives/edgar/data/1984806/000198480623000001/xslFormDX01/primary_doc.xml>
- [A] Cloudflare, annual report for 2025. <https://d18rn0p25nwr6d.cloudfront.net/CIK-0001477333/21022618-435a-4199-bb2f-ae4ff7bd8f78.html>
- [A] npm, monthly downloads of the client programs: `data/calc/npm_downloads.csv`
- [C] Latent Space (2024-02-28). Interview with Ben Firshman. <https://latent.space/p/replicate>
- [C] Cloudflare (2025-12-01). Why Replicate is joining. <https://blog.cloudflare.com/why-replicate-joining-cloudflare/>
- [D] Replicate (2023-12-05). Series B. <https://replicate.com/blog/series-b>
