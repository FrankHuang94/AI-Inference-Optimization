# One customer moved in-house, one moved out

**Type:** business case 4.6.6 · **Checked:** 2026-12-31 · **Question:** when does it pay to run a model oneself, and when to give it away? · **Reading time:** 7 minutes

## The short version

- **In:** Intercom's service agent Fin moved one step from GPT-4.1 to a small model on its own rented machines. The bill of that step was about $250,000 a month. By its own study the new cost should be about a twentieth.
- **Out:** Salesforce moved small, tuned models to Amazon Bedrock. It reports up to 40% lower cost and new models live in 1 to 2 weeks instead of 6 to 8.
- **One rule explains both.** A machine of your own is paid for the peak. A bought one is paid for the use. Busy work comes in, idle work goes out.
- **The size of the model decides, too.** In Fin's study own serving of large models would have cost 1.7 to 2.2 times the bought service.
- **Neither published a full bill.** The dollar figures after the move are our arithmetic.

(Conflict note: Anthropic made the author of this page. Fin later moved its main step away from Claude Sonnet 4.0, so Anthropic lost this work. Amazon has invested in Anthropic and resells Claude on Bedrock. The interview with Intercom's Fergal Reid was led by an employee of Modular, which sells an engine.)

## What happened

![Two timelines. Fin: starts on GPT-4 in 2023, studies own serving in September 2025, moves one step by early 2026, the main step in March 2026, a model of its own from scratch in December 2026. Salesforce: runs tuned models itself before 2025, moves some to Bedrock by July 2025, joint post in October 2025, runs its busiest new models itself again in late 2026.](../../assets/svg/inout-times.svg)

**Figure 1. Neither move was the last one.** Source: posts and talks of both firms, 2025 and 2026, rows in `data/milestones.csv`, grades C to E.

**Fin, in.** The agent answers customers' questions for other firms. In 2023 it ran on reserved machines with GPT-4, ["at a loss!"](https://fin.ai/blog/apex-3), as the firm now writes. Each conversation needs several steps. One of them rewrites the question so that a search can find the answer. By early 2026 that step ran on Qwen 3 14B, trained further by Fin, on machines at AWS. On GPT-4.1 it ["could have been like a quarter million dollars a month"](https://chainofthought.show/podcast/49-how-intercom-cut-250k-month-by-ditching-gpt-for-qwen/), says Fergal Reid of Intercom. In March 2026 the main step followed: from Claude Sonnet 4.0 to a model of its own.

**Salesforce, out.** It trains many small models for special jobs. A team rented machines for each and chose the engine. The plan had to assume ["worst-case traffic scenarios, resulting in expensive over-provisioning"](https://engineering.salesforce.com/how-amazon-bedrock-cmi-cut-ai-model-onboarding-time-by-75/). In 2025 it moved some models to a service of Amazon Bedrock that runs a customer's own model and bills by the minute.

## The numbers

![Bars of the cost of own serving, with GPT-4.1 as 1: Gemma 4B 0.04, Llama 8B 0.05, Qwen 14B 0.05, Gemma 27B 0.34, Qwen 30B 0.42, Llama 70B 1.70, Qwen 235B 2.17.](../../assets/charts/inout-size.svg)

**Figure 2. Small models are far cheaper at home. Large ones are dearer.** Source: [Fin's study](https://fin.ai/research/cost-of-serving-llms/), September 2025, reserved AWS machines sized for the peak, grade C. The study used other prompts for each size, so read each bar alone.

| Salesforce | Own machines | Bedrock |
|---|---|---|
| A new model is live after | 6 to 8 weeks | 1 to 2 weeks |
| Slowest 5% of requests, one at a time | 12.9 seconds (our division) | [7.2 seconds](https://aws.amazon.com/blogs/machine-learning/how-amazon-bedrock-custom-model-import-streamlined-llm-deployment-for-salesforce/) |
| Slowest 5%, 32 at a time | Not given | 10.4 seconds |
| Cost | 1 | "Up to 40%" lower |

These numbers are for one model, a tuned Qwen 2.5 13B that reads program code. They come from a joint post with the seller (grade C).

## Checking the arithmetic

All sums are in `scripts/calc/inhouse_cases.py`.

**Fin.** $250,000 × 0.05 = about **$12,500 a month**. That saves $2.85 million a year, if this step is like the traffic in the study.

![Two bars: 250,000 dollars a month before, about 12,500 after by our arithmetic.](../../assets/charts/inout-fin.svg)

**Figure 3. A twentieth, if the study fits this step.** Source: interview of February 2026 (grade D) and study of September 2025 (grade C), our arithmetic.

$12,500 pays for nine A100 chips all month. At full load they could do 1.65 trillion tokens. The old bill bought far less text than that. So the own machines stood idle for 70% to 98% of the time, and were still cheaper by a factor of twenty (our estimate).

**Salesforce.** A bought hour costs $3.43, the own machine $2.61. The bought one is **1.32 times as dear**, but nothing is billed when nobody calls.

![Two lines of the monthly cost by the share of busy hours. The own machine costs the same always. The bought one rises with use and crosses it at 76% busy hours. At 46% busy it is 40% cheaper.](../../assets/charts/inout-break-even.svg)

**Figure 4. Buying pays below three quarters of busy hours.** Source: AWS price page and price list, December 2026, our arithmetic, grade A and B for the prices.

A saving of 40% fits a model that works 46% of the time. **The catch:** a model that sleeps needs up to minutes to wake. Salesforce calls it every 14 minutes to keep it awake. That costs at least 47% of the own machine, perhaps more than the whole of it. The rules do not say how the time between two calls is billed.

## What was not disclosed

- Fin: the bill after the move, the number of chips, the cost of training, and how good the small model is.
- Intercom's AI group grew from 10 to 80 people in a little over three years. How many run models is not said. Their pay may well exceed the saving of this one step (our reading).
- Salesforce: any amount in dollars, and how many of its 19 models moved.

## The lesson

![Table of what comes in and what goes out. Traffic: large and steady against small and uneven. Model: small, one task against tuned but seldom used. Price: list price of a closed model against an own machine sized for the peak. Cost of the move: a team and chips bought ahead against less control and slow waking.](../../assets/svg/inout-rule.svg)

**Figure 5. Both firms escaped a wrong unit of payment.** Source: our reading of both cases, December 2026.

**Two cases mark the limits of the rule.** Speechify ran up to 1,500 chips and was very busy. It still [moved out](https://www.baseten.co/resources/customers/speechify-real-time-text-to-speech/) to Baseten in 2026, because a new model cost its team days of work (grade D). Thinking Machines Lab is full of engine experts and pays Crusoe [$65 million a year](https://www.crusoe.ai/resources/newsroom/crusoe-thinking-machines-lab-inference-partnership). They bought relief from work, and chips.

**And nothing is final.** By a report on a talk of late 2026 Salesforce runs its busiest new models itself, on vLLM (grade E).

## Related pages

- [In-house teams](../4.07-in-house-teams.md) · [private engines against open ones](../comparisons/04-private-vs-open-engines.md)
- [Baseten](../deep-dives/baseten.md) · [AWS in short](../profiles/02-clouds.md)
- [The engine change](../../part-2-techniques/case-studies/08-engine-migration.md)

## Sources

- [C] Fin (2025-09-10). Cost of serving. <https://fin.ai/research/cost-of-serving-llms/>
- [C] Salesforce (2025-07-15). Bedrock. <https://engineering.salesforce.com/how-amazon-bedrock-cmi-cut-ai-model-onboarding-time-by-75/>
- [C] AWS and Salesforce (2025-10-14). <https://aws.amazon.com/blogs/machine-learning/how-amazon-bedrock-custom-model-import-streamlined-llm-deployment-for-salesforce/>
- [D] Interview with Fergal Reid (2026-02-26). <https://chainofthought.show/podcast/49-how-intercom-cut-250k-month-by-ditching-gpt-for-qwen/>
- [D] Baseten (2026-05-12). Speechify. <https://www.baseten.co/resources/customers/speechify-real-time-text-to-speech/>
- [E] Summary of an AWS talk, late 2026. <https://www.zenml.io/llmops-database/productionizing-fine-tuned-open-weight-models-for-crm-agents>
