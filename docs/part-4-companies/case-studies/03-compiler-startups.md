# 4.6.3 The compiler startups

**Type:** business case 4.6.3 · **Checked:** 2026-12-31 · **Question:** four firms of compiler experts sold speed. Why did all four end up with a maker of chips? · **Reading time:** 9 minutes

## The short version

- **Four firms, one ending, and one exception.** OctoAI, Deci and CentML went to NVIDIA, Modular to Qualcomm. The exception is the buyer: Neural Magic went to a seller of software, [Red Hat](../deep-dives/red-hat.md). Its own engine and its older shrinking tools ended there too, in June 2025. The newer tool, LLM Compressor, goes on, for the chips of several makers. We found no firm of this kind that grew large on its own.
- **All four changed what they sold,** from a tool that makes models faster to the running of models.
- **Speed was hard to sell.** Remarks of the founders point to reasons: customers feel the cost late, and each one needs work by hand. The largest build the software themselves.
- **NVIDIA's own accounts put a limit on the famous prices.** For OctoAI the press gives up to $250 million. In that quarter NVIDIA paid $147 million in cash for all its purchases together.
- **The people live on in the buyer's software.** The services were closed within weeks or months, with Modular as the exception so far.

(Conflict note: Anthropic made the author of this page. NVIDIA, buyer of three of the four, has invested in Anthropic. So have Insight Partners, an investor in Deci, and General Catalyst, an investor in Modular. Google, which owns a part of Anthropic, backed two of the four through its funds. GV was the largest seller of Modular's shares, and Gradient [led a round](https://betakit.com/nvidia-acquires-canadian-ai-efficiency-startup-centml/) of CentML.)

A *compiler* turns a finished model into fast instructions for one chip. [Page 3.8](../../part-3-frameworks/layers/3.08-compilers.md) explains how.

**How the four were chosen.** They sold faster models as their main product, had raised at least $30 million, were bought by a maker of chips since 2020, and a price is known from filings or the press. So the question of this page starts from the ending. A fifth had the same ending, but we found no price: *Nod.ai*, which had raised about [$36.5 million](https://cyprus-mail.com/2023/10/15/amd-to-acquire-ai-software-startup-in-effort-to-catch-nvidia) and went to AMD in October 2023. Neural Magic had raised $50 million with a fast engine for ordinary processors.

## What happened

![Rows for four firms. OctoAI: a tool for faster models in 2020, hosting in 2023, a package for own machines in 2024, sold in 2024. Deci: a platform that designs models in 2021, own models in 2023, tokens in 2024, sold in 2024. CentML: a tool for training bills in 2023, a platform that runs models in 2024, sold in 2025. Modular: an engine for processors in 2023, language models on chips in 2024, tokens in 2026, sold in 2026.](../../assets/svg/speed-turns.svg)

**Figure 1. From the tool to the service, four times.** Source: company posts, package dates and press, 2020 to 2026, `data/milestones.csv`.

**OctoAI, first OctoML, Seattle, 2019.** Its founders had written TVM, a free compiler used widely. The plan was "TVM as a service". A customer sent in a model and got back a faster file. Two years later its chief executive Luis Ceze said that "AI/ML deployment is still too hard". The fast file was not what customers lacked. In June 2023 the firm began to run models itself. Fifteen months later it was sold.

**Deci, Tel Aviv, 2019.** Its software searched for a model shape that fits the customer's chip. In March 2024 it opened a service for language models. NVIDIA confirmed the purchase seven weeks later.

**CentML, Toronto, 2022.** It began with a tool that shows what slows a training run. Then it ran models for customers. NVIDIA, an early investor, took it over in June 2025.

**Modular, California, 2022,** has [a page of its own](../deep-dives/modular.md). It built the most: a language, a kernel library and an engine. In July 2026 it went to Qualcomm for shares.

## The numbers

| | OctoAI | Deci | CentML | Modular |
|---|---|---|---|---|
| Years from start to sale | 5.2 | About 4.4 | About 3 to 3.5 | 4.5 |
| Money raised | $131.9M (our sum) | $55.1M | $30.5M (press) | $380M |
| Last value before | $900M, 2021 (press) | $200M, 2022 (press estimate) | Not found | $1,600M, 2025 |
| Price | $165M to $250M (press) | About $300M (press estimate) | $300M to $400M (press) | $3,100M at closing, $2,615M in the books (filings) |
| Price divided by money raised | 1.3 to 1.9 | 5.4 | 9.8 to 13.1 | 6.9 to 8.2 |
| Grade of the price | E | E | E | A |
| Service after the first news | Closed after 36 days | Gone | Closed after 20 days | Goes on |

![Dots for the money raised and the price of four firms, in millions of dollars. OctoAI 132 and 165 to 250, Deci 55 and 300, CentML 30.5 and 300 to 400, Modular 380 and 2,615 to 3,100.](../../assets/charts/speed-prices.svg)

**Figure 2. The firm that raised little earned the most for each dollar, and the one that peaked in 2021 the least.** Source: `data/calc/raised_vs_sold.csv`, 2024 to 2026.

## Checking the arithmetic

**First check: can the press prices be right?** NVIDIA never named a price. But its results print one line for the cash that it paid for all purchases of a quarter.

![Bar chart of NVIDIA's cash for purchases by quarter in millions of dollars: 39, 279 with Deci, 147 with OctoAI, 542 with Run:ai, 383, 294 with CentML, 694, 165.](../../assets/charts/speed-cash.svg)

**Figure 3. The line leaves no room for the higher prices, unless part was paid in another way.** Source: NVIDIA's quarterly results, 2024 to 2026, grade A, `data/calc/nvidia_purchase_cash.csv`.

- *OctoAI.* It is the only purchase of that quarter which we know. $147 million fits the lower report of $165 million, if the firm still held some cash of its own.
- *Deci.* The same quarter holds two more purchases, one of them for about $100 million by the press. If that figure is right, less than $200 million in cash was left for Deci, not 300.
- *CentML.* $294 million is close to the lower report.

The line does not contain shares, pay for staying or later payments. So the press can be right about a total that counts these too.

**Second check: what is speed worth to a customer?** An example with round numbers of ours (`scripts/calc/speed_sale.py`). A tool saves 30% of the machine time, and the customer pays a third of the saving. The seller must send an engineer for four weeks. We count $300,000 a year for an engineer, so $23,000 for the four weeks and $1.8 million a year for a team of six.

| Customer's bill for machines | $10,000 a month | $200,000 a month | $5 million a month |
|---|---|---|---|
| Saved in a year | $36,000 | $720,000 | $18 million |
| Fee for the seller | $12,000 | $240,000 | $6 million |
| Months until the engineer is paid for | 23 | 1.2 | Days |
| Would a team of six engineers of its own be cheaper? | No | No | **Yes** |

At the small customer the work costs more than it brings for two years. The large one can hire its own team. Only the middle is a good customer. From 2020 to 2024 there were probably few firms with such a bill for running models. Nobody has counted them, that we found.

## Why was it hard to sell?

![Four quotes on cards. Deci 2021: customers start to scale and see the costs. OctoML 2022: deployment is still too hard. CentML 2024: very important not to become another service company. Modular 2025: CUDA is already free.](../../assets/svg/speed-quotes.svg)

**Figure 4. Four remarks, read as parts of one wall.** The sorting is ours. Source: interviews, 2021 to 2025, grades C and E; links under Sources.

Each names another part. Customers notice the bill [late](https://practicalai.show/148) (Deci). The faster file does not solve the customer's problem (OctoML). Every customer needs hands (CentML). And Modular gives its tools away on NVIDIA's chips, because the software of the chip maker is [free](https://www.latent.space/p/modular-2025), too.

An investor that counted such sales found that 15 of 17 went to a chip maker or a firm close to one. Its sentence on the reason: ["none of these vendors reached scale as a standalone software business first"](https://activantcapital.com/research/pytorch-runs-everywhere-who-gets-paid) (grade E).

**We add a second reason, and it is our reading.** A saved chip is worth more to its maker than to its user. If software makes a chip do 30% more, the maker sells a better product a million times.

## What became of them

![Table of what is left. OctoAI: service closed in October 2024, founders lead software teams at NVIDIA. Deci: platform gone, its method Puzzle shapes NVIDIA's own models. CentML: service closed in July 2025, its platform came back as the free NVIDIA CCluster. Modular: goes on, BentoCloud to be phased out.](../../assets/svg/speed-after.svg)

**Figure 5. The customers lost the service, the buyer kept the method.** Source: papers, code and staff pages, 2024 to 2026. That CCluster is CentML's platform is our reading of a renamed program.

## What was not disclosed

- What NVIDIA paid for each of the three, and how much of it was pay for staying.
- Sales. For OctoAI the press speaks of a few million dollars in 2023. The others gave nothing.
- How many customers had to move, and what that cost them.

## The lesson

A firm that sells speed competes with the free compiler of the chip maker, the free engine, and the customer's own engineers. It wins only if it also takes over the running. Then it is a host and needs chips and money. [Fireworks](../deep-dives/fireworks-ai.md) also began with engine know-how. It has sold the running of models since 2023, and by its last round it is worth several times the four prices above together.

The nearest semiconductor comparison is a design-software house, whose tools make every chip better. Two such houses became large and stayed independent. The comparison breaks there. Chip designers cannot get such tools free. Engineers of AI models can.

## Related pages

- [Modular](../deep-dives/modular.md) · [why chip makers buy software companies](04-chip-makers-buy-software.md) · [NVIDIA](../deep-dives/nvidia.md)
- [Compilers](../../part-3-frameworks/layers/3.08-compilers.md) · [kernels and compilers](../../part-2-techniques/cards/2.01-kernels-compilers-graph.md)

## Sources

- [A] NVIDIA, results of eight quarters, 2024 to 2026. Links in `data/calc/nvidia_purchase_cash.csv`.
- [A] Qualcomm, annual report for the year to September 2026. <https://s204.q4cdn.com/645488518/files/content_files/QCOM-09-27-26-10-K_Final-v2-IR.pdf>
- [C] Yonatan Geifman (2021-09-07). <https://practicalai.show/148>
- [C] Chris Lattner (2025-06). <https://www.latent.space/p/modular-2025>
- [C] Gennady Pekhimenko (2024-11-13), between 1:17:37 and 1:22:32, by the machine-made transcript of the show. <https://podcasts.apple.com/us/podcast/why-your-gpus-are-underutilised-for-ai-centml-ceo-explains/id1510472996?i=1000676823065>
- [E] Luis Ceze (June 2022). <https://www.yahoo.com/news/octoml-makes-easier-put-ai-203004191.html>
- [E] Activant Capital (2026-11-10). <https://activantcapital.com/research/pytorch-runs-everywhere-who-gets-paid>
- [E] BetaKit (2025-06-30). CentML. <https://betakit.com/nvidia-acquires-canadian-ai-efficiency-startup-centml/>
