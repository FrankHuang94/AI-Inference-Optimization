# 4.3.16 OpenRouter（外卡）

> 仅供参考的中文译文，以[英文原文](../../../docs/part-4-companies/deep-dives/openrouter.md)为准。图中文字为英文。

<!-- source: docs/part-4-companies/deep-dives/openrouter.md sha256:2da2aa9db0bdc53b -->

**类型：** 公司深度解析 4.3.16 · **核对日期：** 2026-12-31 · **类别：** 路由 · **来源：** 它的博文、文档、公开统计和代码、对首席执行官的一次长篇访谈、Stripe、新闻报道 · **阅读时间：** 16 分钟

**为什么选这家公司？** 我们十六个位置中有一个留给意外之选。OpenRouter 不运行模型，也没有芯片。但它是唯一一家让本领域几乎所有卖家并排站在一起的商店，价格、速度和错误都公开。本库关于价格的知识很多出自那里。谁掌管这家商店，谁就对其他各家的存亡有发言权。

## 概况

| | |
|---|---|
| 作用 | 一个账户、一个地址、一张账单，几乎用遍所有 AI 模型。它把每个请求转给 109 家卖家之一，并在客户购买额度时加收 5.5% 的费用 |
| 成立 | 2023 年，纽约 |
| 状态 | [自 2026 年 11 月起](https://stripe.com/blog/analyzing-quadrillions-of-tokens-processed-on-openrouter-2026)属于支付公司 Stripe。价格没有公布。《纽约时报》写的是 75 亿美元，其他报纸写的是超过 70 亿和超过 80 亿美元（等级 E） |
| 收入 | 从未公布。一项外部估计为每年 1.4 亿美元（2026 年 7 月，等级 E），与 OpenRouter 自己的数字不符 |
| 芯片 | 没有，既不自有也不租用 |
| 结论 | **暂时的优势，领先之明显为十六家之最。** 不收费的对手远远落后，但其中一家没有放弃。这份领先赚多少钱，是另一个问题 |

（利益冲突说明：Anthropic 是本页作者的开发者。Menlo Ventures、Sequoia、AMP 和 NVIDIA [对两家都有投资](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation)，[Google](https://www.anthropic.com/news/anthropic-series-c) 也是如此，在这里是通过其基金 CapitalG。Anthropic 在 OpenRouter 出售自己的模型；自 10 月以来，客户每周在那里花在四家大型闭源实验室上的钱，有 42% 至 54% 归 Claude。）

## 创立故事

Alex Atallah 曾参与创办数字藏品市场 OpenSea。2023 年 3 月 18 日，[Window AI](https://github.com/alexanderatallah/window.ai) 的最早代码被保存下来。它是一个小小的浏览器扩展：用户选一次模型，每个网站都可以向它提问。那天夜里的第四次改动写着“add button for stripe”（添加 Stripe 按钮）。编写过这类扩展工具包的 Louis Vichy 提交了改动，两人由此相识。

扩展里没有地方显示哪个模型擅长什么。Atallah 后来说，它[“不是适合大语言模型的形态”](https://latent.space/p/openrouter)（文字记录把两位说话人弄混了）。2023 年 5 月，它背后的商店成了产品。

直到 2024 年，OpenRouter 也是卖家。它用 vLLM 在从 [Modal](modal.md) 租来的机器上自己运行少见的模型。

证明这个想法的是一场价格战。2023 年 12 月，[八家卖家](../case-studies/05-price-war.md)在一周之内对一个新模型竞相压价。需要有人来作比较。

## 时间线

![图 1. 三年增长，和一个考验信任的秋天。](../../../docs/assets/svg/openrouter-timeline.svg)

**图 1. 三年增长，和一个考验信任的秋天。** 来源：`data/milestones.csv`，`data/funding.csv`和`data/deals.csv`，2023 至 2026 年。

## 客户买的是什么

![图 2. 词元按卖家在那里的要价收费。OpenRouter 靠手续费维生。](../../../docs/assets/svg/openrouter-doors.svg)

**图 2. 词元按卖家在那里的要价收费。OpenRouter 靠手续费维生。** 卖家在自己网站上的要价可能不同：对一个模型，Perplexity 和 Cloudflare 在 OpenRouter 的要价不到自己网站的一半（[案例 4.6.5](../case-studies/05-price-war.md)）。来源：[价格页](https://openrouter.ai/pricing)，2026 年 12 月 31 日。

![图 3. 手续费在购买额度时收取，而不是在使用时。](../../../docs/assets/svg/openrouter-money.svg)

**图 3. 手续费在购买额度时收取，而不是在使用时。** 来源：价格页和[卖家规则](https://openrouter.ai/docs/guides/community/for-providers)，2026 年 12 月。

用户看到的折扣由卖家承担。我们没有找到对卖家的收费，也没有找到付费的排名位置。免费模型由其卖家赠送，有时以文字作交换：109 家卖家中有三家，即 DeepSeek、NVIDIA 和 Liquid，会用客户发送的内容进行训练。

## 软件栈

![图 4. 别人网络上的薄薄一层。它的两个房东出售与之竞争的网关。](../../../docs/assets/svg/openrouter-stack.svg)

**图 4. 别人网络上的薄薄一层。它的两个房东出售与之竞争的网关。** 来源：OpenRouter 的文档和博文，2026 年。

## 技术路线

| 技术 | 自称做什么 | 自报数字 | 等级 |
|---|---|---|---|
| [2.11 调度与缓存感知路由](../../part-2-techniques/cards/2.11-scheduling-routing.md) | 算出在每家卖家那里得到一个*好*答案的成本：实际支付的价格，加上等待，再加上失败 | 见图 5 | C |
| [2.3 前缀缓存与缓存复用](../../part-2-techniques/cards/2.03-prefix-caching.md) | 把一段对话留在以前读过它的卖家那里 | 2026 年 11 月，付费的提示词文字有 85% 来自缓存，1 月为 28%。据其报告，这是整个市场平台的数字，主要归功于智能体和卖家自己的工作 | C |
| [2.12 模型路由、级联与小模型](../../part-2-techniques/cards/2.12-model-routing-cascades.md) | 按问题挑选模型 | 采用竞争方法的研究人员发现，旧版本比最好的单个模型[准确率低 25%](https://arxiv.org/abs/2601.07206)。失败的调用算作错误，而且它是从别的模型中挑选的 | B |
| [2.15 结构化输出、工具调用与智能体](../../part-2-techniques/cards/2.15-structured-output-agents.md) | 统计每家卖家损坏的工具指令并公布出来 | 12 月 30 日，对一个模型的 2,280 万个请求中占 0.12% | A |

![图 5. 新规则买到速度，为此多付 6%。](../../../docs/assets/charts/openrouter-rule.svg)

**图 5. 新规则买到速度，为此多付 6%。** 来源：[OpenRouter](https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/)，2026 年 10 月，等级 C：一周，2,400 万个请求。

直到 2026 年 10 月，最便宜的卖家得到大部分工作。OpenRouter 承认，这导致了“不断消失的利润”和“价格游戏”。如今，出错或卡住的卖家即使便宜也会失去份额。客户仍可以要求最便宜的或最快的，或指定卖家。

## 公司背后的洞见

**模型不会自我说明。** 它没有标签说明自己擅长什么。所以开发者看别人用什么。OpenRouter 每天公布这份榜单，榜单带来客户。第二个洞见是商业上的：一个模型有几十家卖家时，必须有中立的人来选择。

![图 6. 从下跌的价格中抽取百分比。](../../../docs/assets/charts/openrouter-growth.svg)

**图 6. 从下跌的价格中抽取百分比。** 来源：[State of AI](https://openrouter.ai/state-of-ai)，2026 年 12 月，等级 C。

据它自己的报告，自 10 月以来支出增长急剧放缓。

## 对开源的贡献

只有小工具包。它[用于 Vercel AI 工具包的插件](https://github.com/OpenRouterTeam/ai-sdk-provider)在 30 天里下载 2,070 万次，包含机器下载。路由器本身是闭源的。我们在 vLLM 或 SGLang 中没有找到出自其地址的改动。

## 独立的性能证据

**对今天这样的服务，我们没有找到中立的测试。** [AIMultiple 的测试](https://aimultiple.com/ai-gateways)用一个旧模型，第一个词为 0.40 至 0.45 秒，与直接向 Together 购买持平。一个长答案用了 25 秒，直接向 Together 购买为 11 秒（等级 C）。在[一家对手的测试](https://dev.to/smakosh/openrouter-vs-vercel-vs-llmgateway-performance-1f6a)中，使用 Anthropic 的 Claude Haiku 4.5，第一个词用了 1.39 秒对 0.91 秒（等级 C）。对手直接连到 Anthropic，OpenRouter 至少有一次经过 Amazon。

别人信任它的数字。[据 OpenRouter 说](https://openrouter.ai/data)，美国政府的一家研究所引用它的计数，作为衡量哪些模型在被使用的标准。

**可靠性。** 2026 年 10 月至 12 月，它发布了九条故障通知。六条涉及某一家卖家或某一个模型，没有一条涉及整个服务。2026 年 2 月，它[两次中断，各约半小时](https://openrouter.ai/blog/announcements/openrouter-outages-on-february-17-and-19-2026/)，客户看到的消息是“user not found”（找不到用户）。

## 客户案例

**Sentry，2026 年 7 月至 10 月。** Sentry 出售查找软件缺陷的工具。它与 Anthropic 和 OpenAI 有合同，约 500 把密钥，账单上没有名字。一位工程师的扩展使每个请求都破坏了缓存，账单达到每天 3,000 美元。如今每个人都有一把密钥和每周 1,500 美元的预算（[联合讲述的故事](https://openrouter.ai/customers/sentry)，由 Sentry 的一位总监出面，等级 C）。

**核对算术。** 页面宣传“失控账单的上限降低约 93%”。七天每天 3,000 美元是 21,000 美元。与 1,500 美元相比少 92.9%。所以账是对的，但这不是节省。它把一次事故与一个上限相比。页面自己也说，搬过来“没有改变 Sentry 的支出规模”。

**另一个教训。** Sentry 的大部分文字仍用自己的密钥发往 Anthropic 和 OpenAI。对这部分，OpenRouter 的手续费在每月超过 25,000 美元后才开始收取。Sentry 想要的是控制，而控制带来的收入很少。缺少总账单、所付手续费，以及之前的任何数字。

## 客户

| 证据水平 | 谁 |
|---|---|
| 客户自己的说法，在 OpenRouter 的网站上 | Sentry、[Mercor](https://openrouter.ai/customers/mercor)、Descript、Prime Intellect（也是那里的卖家） |
| 把自己的用户送来的合作伙伴 | [Hugging Face](https://huggingface.co/changelog)。自 2026 年 11 月 16 日起，它出售其他公司模型的柜台经由 OpenRouter 运行 |
| 由 Stripe 提及 | NVIDIA、Zoom、Lovable |
| 由公司统计 | 超过 1,500 万用户 |

我们没有找到在自己的页面上带数字提到它的客户。Mercor 每百万词元的成本在五个月里下降 80%。它说，其中大部分来自选择更便宜的*模型*，而不是更便宜的卖家。

## 定价

| 网关 | 对词元的抽成，2026 年 12 月 31 日 |
|---|---|
| OpenRouter | 5.5%，企业版 8% |
| Cloudflare、Requesty | 5% |
| Vercel、Hugging Face | 无 |
| LiteLLM | 没有。由客户运行 |

据[它自己的表](https://openrouter.ai/blog/announcements/simplifying-our-platform-fee/)，2025 年 6 月之前的手续费是 5% 加 35 美分。这一改变使 10 至 100 美元的购买略微便宜，5 美元和 1,000 美元的更贵。所以在词元价格跌去大半的这些年里，手续费几乎没有动。

## 收入

我们没有找到公司给出的数字。研究公司 Sacra 的估计从 2025 年底的 5,000 万美元到 [2026 年 7 月的 1.4 亿美元](https://sacra.com/research/openrouter-growing-29-mom-at-140m-year/)（等级 E），而且 Sacra 的各页互相矛盾。

**按 OpenRouter 自己的数字，较高的估计偏高。** 它的[报告](https://openrouter.ai/state-of-ai)说，11 月最后一个完整的星期是全年支出最高的一周。有 250 万亿词元通过，付费词元平均每百万 0.14 美元。即最多 3,500 万美元。对这样的一周收 5.5% 的手续费，持续一整年，约为 1 亿美元（由我们计算；没有计入合同和客户自己的密钥）。较贵的 8% 方案[始于 9 月](https://www.usagepricing.com/blueprint/activity/openrouter-2026-09-07-business-tier-launch)，晚于估计所在的月份。如果人人都用它，总数会是 1.46 亿美元。

公司公布的是*客户的支出*：2025 年 5 月年化超过 1 亿美元。支出不是收入。每支出 100 美元，OpenRouter 留下约 5.50 美元，大客户自带密钥时则更少。

## 算力

没有。它也不存储对话的工作内存；由卖家存储。

## 竞争对手

| 对手 | 客户为何可能选它 | 客户为什么可能选择 OpenRouter |
|---|---|---|
| Vercel 的网关 | 不抽成，并且属于程序员已在使用的工具包 | 模型和卖家更多 |
| Cloudflare 的网关 | 已经站在许多网站的前面 | 自行在卖家之间切换 |
| [LiteLLM](../profiles/04-agents-gateways-local.md) | 请求留在公司自己的网络中 | 不需要有人运行它 |
| AWS、Google、Microsoft | 已有的合同 | 第一天就有新模型 |
| 卖家自己 | 没有手续费，但价格不一定相同 | 一张账单涵盖全部 |

OpenRouter 公布了自己的盈亏平衡点。服务器每月 200 美元时，[每月支出约超过 3,600 美元](https://openrouter.ai/blog/insights/openrouter-vs-litellm/)，LiteLLM 就更便宜。这算得通：200 ÷ 0.055 是 3,636。

**考验信任的秋天。** 2026 年 11 月，一家安全公司报告说，有[三家托管商](https://www.dragos.com/blog/ai-supply-chain-security-canary-tokens)的文字被盗，没有点名。三天后，OpenRouter [下架了三家卖家](https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/)，没有公布名字，并从 125 个报价上去掉了“不存储”标签。八家卖家（其中有 Together AI、Novita 和 Prime Intellect）发布了自己的通知。它说自己的系统没有被入侵。自 12 月起，它在发给每家卖家的请求中藏入诱饵。

![图 7. 承诺很便宜。到目前为止只有一家卖家通过了审计。](../../../docs/assets/charts/openrouter-sellers.svg)

**图 7. 承诺很便宜。到目前为止只有一家卖家通过了审计。** 来源：[卖家名单](https://openrouter.ai/providers)和[关于等级的博文](https://openrouter.ai/blog/announcements/securing-the-inference-supply-chain/)，2026 年 12 月。

卖家也可以通过 OpenRouter 所有者 Stripe 的核查达到最高等级。Google、Amazon 和 OpenAI 就是这样。用 OpenRouter 自己的话说，诱饵能抓住*使用*文字的卖家，却不能证明文字已被删除。

## 优势检验

![图 8. 我们的九个因素没有衡量它最好的一点：柜台两边都坐满了人。](../../../docs/assets/charts/openrouter-advantage.svg)

**图 8. 我们的九个因素没有衡量它最好的一点：柜台两边都坐满了人。** 来源：本库的判断，2026 年 12 月，依据[一条写下来的规则](../../reference/evidence-rules.md#the-advantage-test-on-company-pages)；证据见 `data/calc/advantage_scores.csv`。

| 因素 | 评分 | 评分依据 |
|---|---|---|
| 速度或成本领先 | 1 | 没有对今天服务的外部测试，而且在对手不收费的地方收费 |
| 流程锁定 | 2 | 密钥、预算和规则在一处，都在标准接口后面 |
| 对开源的影响力 | 2 | 一个下载量很大的插件；路由器闭源 |
| 获取芯片的能力 | 1 | 由卖家带来，而且没有人作过任何承诺 |
| 客户关系 | 3 | Sentry 和 Mercor 带数字发言，在 OpenRouter 的网站上 |
| 独有的负载数据 | 2 | 就我们所知，对这个市场的视野最广。只有 OpenRouter 自己测量过它带来什么 |
| 人才 | 2 | 擅长搭建市场平台，没有知名的引擎作者 |
| 中立性 | 4 | 几乎所有厂商和几种芯片。自 2026 年 11 月起，它有了一个有自身利益的所有者 |
| 融资能力 | 4 | 强大的母公司付钱 |

**资金充足的对手能在 12 个月内照搬吗？** 软件可以，Vercel 和 Cloudflare 就有。柜台两边的人群则没那么快。卖家去买家所在的地方，买家去看卖家最多的地方。

**结论：暂时的，领先之明显为十六家之最。** 我们的规则把“持久”一词留给对手尝试了一年并且失败的公司。在这里，一家放弃了，我们把它解读为失败；另一家没有。Hugging Face 在 2025 年 1 月开设了不收费的柜台，22 个月后[把路由交给了 OpenRouter](https://openrouter.ai/blog/announcements/hugging-face-inference-providers/)。Vercel 自 2025 年 8 月起提供[同样的服务，不抽成](https://vercel.com/blog/ai-gateway-is-now-generally-available)。2026 年夏天它说每月[“几十万亿”](https://vercel.com/blog/ai-gateway-production-index-july-2026)词元，11 月说[超过 100 万亿](https://vercel.com/i/what-is-an-ai-gateway)。OpenRouter 在那个月每*周*承载 182 至 250 万亿，而且全年近一半的词元是在最后八周到来的（全部据各自统计）。所以没有任何迹象表明差距在缩小。“暂时”一词出自规则，而不是因为丢了阵地。

支持持久领先的理由是手续费。在别人分文不取的地方，OpenRouter 仍收 5.5%，流量却没有离开。对自带密钥的客户，它作了让步：自 2025 年 10 月起，每月的第一部分免费。

## 看多与看空

**看多。** 模型每隔几周就变。企业希望对所有模型只有一份合同、一份预算和一套规则。看得到每个价格和每个错误的商店选得最好，而 Stripe 带来客户。

**看空。** OpenRouter 从下跌的价格中抽成，而对手分文不取。大客户自带密钥。一家卖家失窃，就会损害商店的名声。而且所有者从卖家那里赚钱，商店本应在这些卖家之间作选择。

**能一锤定音的事实：** 2027 年底其价格页上的手续费，与 Vercel 的流量以及 OpenRouter 自己报告中的每周支出放在一起看。

半导体行业最接近的类比是公布各厂商元件故障率的分销商。买家为那张表而来，为一张发票而留下。这个类比在库存上不成立：分销商买入元件并承担风险，OpenRouter 从不拥有任何词元。

## 相关页面

- [3.11 编排与路由](../../part-3-frameworks/layers/3.11-orchestration-routing.md) 与 [2.12 模型路由、级联与小模型](../../part-2-techniques/cards/2.12-model-routing-cascades.md)
- [4.6.5 一场价格战](../case-studies/05-price-war.md), with prices from its shelves
- [4.1 市场地图与十二个类别简介](../4.01-market-map.md#7-routing-and-orchestration)
- [5.5 需求：推理变便宜，账单会变大吗？](../../../docs/part-5-economics/5.5-demand.md)

## 来源（保留原文）

- [B] OpenRouter, price page, list of sellers and documentation, 31 December 2026. <https://openrouter.ai/pricing>
- [C] Alex Atallah, interview (2026-09-25). <https://latent.space/p/openrouter>
- [C] OpenRouter (2026-10-28). The new rule for sellers. <https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/>
- [C] OpenRouter (2026-12). State of AI. <https://openrouter.ai/state-of-ai>
- [C] OpenRouter (2026-12-21). Tests and audits of sellers. <https://openrouter.ai/blog/announcements/securing-the-inference-supply-chain/>
- [C] Dragos (2026-11-19). Prompts stolen at sellers. <https://www.dragos.com/blog/ai-supply-chain-security-canary-tokens>
- [C] Stripe (2026-12-08). On OpenRouter's data. <https://stripe.com/blog/analyzing-quadrillions-of-tokens-processed-on-openrouter-2026>
- [E] Press on the price of the sale, relayed by The Next Web. <https://thenextweb.com/news/stripe-openrouter-acquisition-confirmed>
- [A] First code of Window AI (2023-03-18). <https://github.com/alexanderatallah/window.ai>
