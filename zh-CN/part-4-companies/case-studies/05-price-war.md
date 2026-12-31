# 4.6.5 一场价格战

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/case-studies/05-price-war.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/case-studies/05-price-war.md sha256:62418a582006f04b -->

**类型：** 商业案例 4.6.5 · **核对日期：** 2026-12-31 · **问题：** 几十家公司出售同一个开放模型时，这些公司会怎样？ · **阅读时间：** 9 分钟

## 要点

- **2023 年的十四家卖家中，有三家一直不间断地独立做着同一件事：** Fireworks、Together 和 DeepInfra。五家被收购，或因一份许可而被掏空，第六家本来就属于 Databricks。两家离开这一行，又在 2026 年回来。
- **我们没有找到任何人把价格称为原因。** 收费的 Mixtral 卖家中最便宜的 DeepInfra 还在，最贵的、即其制作者 Mistral 也还在。
- **四家中国卖家公开了账目，而它们说法不一。** 智谱*通过接口*取得的每 100 元销售额，2022 年留下 76 元，2024 年降价后亏 12 元，2026 年上半年留下 25 元。硅基流动的云在 2025 年每收入 100 元就花掉 219 元。MiniMax 的平台在 2025 年的九个月里留下 69 元。
- **最新一轮规模最大：** 2026 年 12 月有 48 家卖家出售同一个模型，对智能体的一次调用，价格相差 44 倍。
- **决定谁赚钱的不是价目表，而是芯片。** 按我们的计算，较新的芯片满载一小时，按厂商价格在低价时段带来 17 美元，在高价时段带来 34 美元。较旧的芯片在用户感受到的速度相同时，带来 1.40 和 2.81 美元。

（利益冲突说明：Anthropic 是本页作者的开发者。它自己的模型是闭源的，不在这场价格战之中。它与这里提到的几家卖家有共同的投资者。十四家卖家之一的所有者 Amazon，持有 Anthropic 的一部分，并转售 Claude。DeepInfra 也[转售 Claude](../deep-dives/deepinfra.md)。下文使用的基准测试 InferenceX，其编程会话录制自 Anthropic 的工具 Claude Code。作答的是另一个模型。）

## 事情经过

**第一轮，2023 年 12 月。** 12 月 11 日，法国公司 Mistral 发布开放模型 Mixtral。一周后，八家卖家提供它，每百万写出词元从 1.96 美元一直到免费（图见[第 4.0 页](../4.00-history.md)）。我们查了它们后来怎样，也查了据三份清单之一向公众出售最大 Llama 2 模型的所有其他卖家：2023 年 10 月的一份[价格比较](https://arjunbansal.substack.com/p/which-llama-2-inference-api-should-i-use)、12 月的一项[速度测试](https://raw.githubusercontent.com/ray-project/llmperf-leaderboard/main/README.md)，以及 2024 年 1 月的一份[价格文件](https://raw.githubusercontent.com/BerriAI/litellm/cc873ba9385c06c53b38492483e296e6895ba6f1/model_prices_and_context_window.json)。

![图 1. 十四家中，单是 NVIDIA 就拿走了三家。](../../../docs/assets/svg/pricewar-sellers.svg)

**图 1. 十四家中，单是 NVIDIA 就拿走了三家。** 来源：`data/calc/price_war_sellers.csv`，取自 2023 年 10 月至 2024 年 1 月的三份清单。

留下来的三家此后合计融资 31 亿美元。Fireworks 增加了训练，Together 增加了芯片集群，DeepInfra 增加了自有机器。在 OpenRouter 上，已没有人再出售 2023 年的那两个模型。

**第二轮，中国，2024 年 5 月。** 5 月 6 日，厂商 DeepSeek 对读取一百万词元要价 1 元，约 14 美分。十六天之内，智谱把一项价格降低 80%，阿里云降低 97%，百度把小模型免费送出（[新闻报道](https://kr-asia.com/llm-prices-hit-rock-bottom-in-china-as-alibaba-cloud-enters-the-fray)，等级 E）。有一家起初拒绝：零一万物在 5 月仍要价 20 元。10 月，它的新顶级模型要价 [0.99 元](https://www.bjnews.com.cn/detail/1729084422168236.html)（等级 E）。

![图 2. 毛利率回到零以上，但没有回到原来的水平。](../../../docs/assets/charts/pricewar-margin.svg)

**图 2. 毛利率回到零以上，但没有回到原来的水平。** 来源：智谱（今 Z.ai）的[招股书](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1230/2025123000017.pdf)和[年度业绩](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0331/2026033101549.pdf)，2025 和 2026 年，等级 A。

公司[自己说明了原因](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1230/2025123000017.pdf)：竞争，以及自己的降价。对于回升，它举出更好的软件、更大的规模和更高的价格。

**另外三套账目讲的是不同的故事。** 毛利率是 100 元销售额扣除直接成本后剩下的部分（`data/calc/market_margins.csv`）：

| 卖家 | 谁的模型 | 当时 | 后来 | 等级 |
|---|---|---|---|---|
| 智谱，接口 | 自有 | 2023 年 31.0 | 2026 年上半年 24.6 | A |
| MiniMax，开放平台（文字、语音和视频） | 自有 | 2024 年九个月 62.3 | 2025 年九个月 69.4 | A |
| 硅基流动，公有云 | 别人的 | 2024 年 -271.6 | 2025 年 -119.0 | A |
| PPIO，建在闲置芯片上的云 | 别人的 | 未给出 | 2025 年 -10.7 | E |

本页讲的就是出售别人模型的公司，这里的两家为计算付出的钱多于收入。两家制作者在扣除研究和人员费用之前还留下一部分。MiniMax 较新的报告只给出整个公司的数字：2026 年上半年为 17.9。作为整个公司，[智谱](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0831/2026083101539.pdf)和 [MiniMax](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0826/2026082600680.pdf) 在 2026 年上半年的亏损是其销售额的 2.2 倍和 3.1 倍。

**第三轮，2026 年 12 月。** 12 月 14 日，DeepSeek 公布其小模型的新版本 V4.1 Flash 1214。十七天后，48 家卖家提供它。为了比较，我们给编程智能体的一次调用定价：读取 94,000 词元，其中 91% 已存储，写出 1,000 词元。

![图 3. 大多数卖家的价格低于厂商。](../../../docs/assets/charts/pricewar-offers.svg)

**图 3. 大多数卖家的价格低于厂商。** 来源：[OpenRouter](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214)，2026 年 12 月 31 日，`data/calc/price_round_offers.csv` 和 `price_round_summary.csv`。有两家在那里的要价低于自己的价目表：对智能体的一次调用，Perplexity 为 0.35 倍，Cloudflare 为 0.4 倍（`price_two_doors.csv`）。

## 数字

|  | 2023 年 12 月，Mixtral | 2026 年 12 月，V4.1 Flash 1214 |
|---|---|---|
| 找到的卖家 | 一周后 8 家 | 17 天后 48 家 |
| 最贵除以最便宜 | 7.3，按写出的词元计，免费的报价不计 | 智能体的一次调用为 44；不算快速通道为 22 |
| 谁的价格低于厂商 | 其余七家全部 | 71 个报价中，在其高价时段有 55 个，在低价时段有 43 个 |
| 折扣 | 一家卖家白送 | 13 个报价，减价 20% 至 80% |

全部请求的一半流向每次调用 0.14 美分或更低的报价。最贵的四分之一只得到 3.5%。71 个报价中有 30 个，卖家没有说明模型以哪种数字格式运行。

![图 4. 四个模型中有三个在几周内变便宜。最新的那个一开始就便宜。](../../../docs/assets/charts/pricewar-weekly.svg)

**图 4. 四个模型中有三个在几周内变便宜。最新的那个一开始就便宜。** 它的中间报价起步于厂商高价时段价格的 40%，至今仍在原处。来源：OpenRouter 上的价格历史，2026 年 10 月至 12 月，`data/calc/price_weekly.csv`。

## 复算

**这样的价格下有人能赚钱吗？** 我们把三样公开的东西放在一起。第一是那天早上货架上 72 个报价各自的标价，不论有没有流量。第二是一块芯片在基准测试 [InferenceX](https://inferencex.semianalysis.com) 中的工作量，使用录制的编程会话和免费引擎 vLLM。第三是该芯片在一家卖家 [DeepInfra](../deep-dives/deepinfra.md) 的租金。

![图 5. 价格相同、写出速度相同时，较新的芯片赚的钱是十二倍。](../../../docs/assets/charts/pricewar-income.svg)

**图 5. 价格相同、写出速度相同时，较新的芯片赚的钱是十二倍。** 来源：我们的计算，`scripts/calc/price_war.py`，2026 年 12 月。

六天后，另一些免费程序在同样的 B200 上完成的工作略多一些（[第 5.1 页](../../../docs/part-5-economics/5.1-cost-per-token.md)）。

| 一块芯片的一小时。十分之九的用户得到约每秒 150 词元或更多 | B200 | H200 |
|---|---|---|
| 测试 | 8 块芯片，vLLM 的测试版本，12 月 17 日 | 8 块芯片，vLLM 0.35.0，12 月 12 日 |
| 第一个词，中间用户 | 1.7 秒 | 0.14 秒 |
| 每秒处理的词元，含缓存的 | 374,000 | 30,000 |
| 按厂商低价时段价格的收入 | $17.25 | $1.40 |
| 同上，按高价时段价格，为两倍 | $34.50 | $2.81 |
| 租金 | $4.89 | $3.49 |
| 芯片必须忙碌的时间占一小时的比例，低价时段 | 28% | 超过 100% |

两款芯片都用同一种文字定价，即 B200 测试中的组合。（较旧的那款测试时，已存储的文字略多。按那样计算它会带来 1.07 美元。）较新的芯片租金是 1.4 倍，完成的工作是 12 倍。它能用 4 位数字计算，较旧的不能。差距取决于速度。如果慢三分之一也够用，即每秒 104 词元（4 块芯片），较旧的芯片完成近两倍的工作，带来 2.61 和 5.22 美元。那样它在高价时段就能抵消租金。

**这道算术没有计入什么：** 空闲时间、人员、网络、失败的请求、折扣，以及市场平台的费用。测试使芯片保持满载，缓存文字也多于真实流量。而较旧的芯片调优大概更少。所以 17 美元不是利润。但拥有满载新芯片的卖家，可以在足以拖垮旧芯片或闲置芯片卖家的价格下赚钱。

## 未披露的内容

- 任何一家美国卖家的词元成本。没有一家公布过。
- Anyscale 为什么在 2024 年年中停止，Perplexity 为什么在 2024 年 5 月至 2025 年 8 月之间停止，两家又为什么在 2026 年回来。
- 折扣会持续多久。

## 启示

**坚持下来的，在词元之外还有别的东西。**（我们的解读。）Fireworks 训练模型，Together 出租集群，DeepInfra 自有机器。Groq 有自己的芯片，却照样被掏空。

第二个启示关于时间（我们的解读）。在 2023 年，单靠价格并没有决定谁能坚持下来。卖家需要最新的芯片、好的引擎和满座的生意，而且每换一代都要把三样重新赢回来。

半导体行业最接近的类比是存储芯片。许多工厂制造同样的商品，差的年份价格跌破成本，拥有最新工厂的厂商存活下来。这个类比在进入门槛上不成立：一座存储芯片工厂要花几十亿和几年时间，词元卖家明天就能租到最新的芯片，下个月又可以退掉。

## 相关页面

- [4.0 这个行业如何形成](../4.00-history.md), with the price chart of 2023
- [4.3.16 OpenRouter（外卡）](../deep-dives/openrouter.md), the shop of the third round
- [4.3.6 DeepInfra](../deep-dives/deepinfra.md) 与 [4.5.1 Baseten、Fireworks 与 Together](../comparisons/01-baseten-fireworks-together.md)
- [4.3.15 硅基流动（SiliconFlow）](../deep-dives/siliconflow.md), with public books
- [5.2 价格的变迁](../../../docs/part-5-economics/5.2-prices.md)

## 来源（保留原文）

- [A] Zhipu, prospectus (2025-12-30), pages 254 to 266. <https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1230/2025123000017.pdf>
- [A] Zhipu, annual results (2026-03-31). <https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0331/2026033101549.pdf>
- [A] OpenRouter, page of the model (2026-12-31). <https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214>
- [A] InferenceX, runs of 12 and 17 December 2026; rows in `data/curves.csv`. <https://inferencex.semianalysis.com>
- [E] SemiAnalysis (2023-12-18). Prices of Mixtral. <https://newsletter.semianalysis.com/p/inference-race-to-the-bottom-make>
- [E] KrASIA (2024-05). The price cuts in China. <https://kr-asia.com/llm-prices-hit-rock-bottom-in-china-as-alibaba-cloud-enters-the-fray>
- The fourteen sellers, with a link for each: `data/calc/price_war_sellers.csv`
