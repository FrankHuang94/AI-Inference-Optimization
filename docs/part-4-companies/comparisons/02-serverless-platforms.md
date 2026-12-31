# 4.5.2 Modal and other serverless platforms

**Type:** comparison 4.5.2 · **Checked:** 2026-12-31 · **Question:** some sellers rent a chip only while your program runs. What does that really cost, and how fast does it start? · **Reading time:** 8 minutes

## The short version

- **The waiting rule moves the bill more than the price of the chip.** The same small job costs from $12 to $770 a month.
- **Most quick figures are not the start of a model.** Six sellers time an empty container. Runpod wakes a program that never left the chip. In outside tests and in Runpod's own a real start took one to ten minutes. Google named 19 seconds for a small model in June 2025.
- **The three large clouds have it, too, since November 2026.** But none of them offers an H100, H200 or B200 this way.
- **The group of start-ups is dissolving.** Of seven two were bought, and the sale of a third is agreed.
- **Four of the ten had a security case in the second half of 2026,** and so did the parents of two more.

*Serverless* means: the customer brings a program, the seller finds a machine, starts it at the first request and stops it later. Nobody rents a server by the month. Eight of the ten below work like this by default, AWS only after a change of settings. At Northflank we found no start on request. It is in the table for comparison.

(Conflict note: Anthropic made the author of this page. Google, Amazon and Microsoft own parts of Anthropic and rent it computing power. Users of Anthropic's Managed Agents and of Claude Science can run their work in rooms of [Modal](https://claude.com/docs/claude-science/compute-providers.md) and pay Modal for it. [Three investors](../deep-dives/modal.md) hold shares of both. Akamai, owner of Cerebrium, has a contract with Anthropic by press reports. A thief at Northflank looked for customers' Anthropic keys, among others.)

## Side by side

| Seller | Independent? | Waiting that is billed, by default | One chip for an hour, small and large | Longest job |
|---|---|---|---|---|
| [Modal](../deep-dives/modal.md) | Yes | 60 seconds | L4 $0.96, H100 $5.61 | 5 minutes by default, up to 24 hours |
| [Runpod](../profiles/03-platforms.md) | Yes | 5 seconds | 24 GB class $0.75, H100 $5.89 | 10 minutes by default, up to 7 days |
| Beam | Yes | 180 seconds | RTX 4090 $1.77, H100 $8.87 | None (10 minutes for a web request) |
| Northflank | Yes | Runs until stopped | L4 $1.00, H100 $3.99 | None |
| Koyeb | Sale to Mistral agreed | 300 seconds | L4 $0.70, H100 $2.50 | None |
| Cerebrium | Bought by Akamai; the service is ending | 10 seconds | L4 $1.02, H100 $4.72 | 12 hours |
| Replicate | Cloudflare | Not stated | T4 $0.81, H100 $5.49 | 30 minutes |
| Google Cloud Run | Google | Up to 600 seconds | L4 $1.42 ($1.05 without a reserve in a second zone), no H100 | 10 minutes by default, up to 12 hours with a chip in a test version (60 minutes for a web request) |
| AWS Lambda | Amazon | One machine stays on | L4 $1.07, no H100 | 90 minutes (15 for a web request) |
| Azure Container Apps | Microsoft | 300 seconds | T4 $1.56, no H100 | Set by the customer |

Prices include processor and memory of a machine of similar size, 31 December 2026, `data/calc/serverless_same_machine.csv`, grade B. The T4 is an older and slower chip. Rules: `data/calc/serverless_rules.csv`, with a link in each row.

![Bars of a monthly bill for the same small job: Runpod 12 dollars, Replicate 12 or more, Cerebrium 17, Modal 24, Koyeb 46, Beam 80, Azure 101, Google 21 to 163, Northflank 720, AWS Lambda 770.](../../assets/charts/sls-bill.svg)

**Figure 1. Twelve dollars or 770 for the same five hours of work.** Source: list prices and default rules of 31 December 2026, our arithmetic, `scripts/calc/serverless_bill.py`, grade B for the inputs. The job: 20 calls a day, each with 60 seconds of loading (assumed) and 30 seconds of work, on a small chip.

**Read the small print.** Modal's price page says "You never pay for idle resources". Its own questions and answers say that a machine stays 60 seconds after the last request, ["which we also bill for"](https://modal.com/pricing). At most sellers the customer can change the waiting time. At AWS the minimum can be set to zero. Then the [first request is refused](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html) until a machine is ready.

![Bars of the price of an H100 for an hour with processor and memory: Koyeb 2.50 dollars, Northflank 3.99, Cerebrium 4.72, Replicate 5.49, Modal 5.61, Runpod 5.89, Beam 8.87. Google, AWS and Azure offer none.](../../assets/charts/sls-h100.svg)

**Figure 2. For a program that runs all day the hourly price decides.** Source: price lists of 31 December 2026, machines of similar size, `data/calc/serverless_same_machine.csv`, grade B. Runpod's documentation prints $4.18.

## What the tests say

**No outside test covers all ten, or even Modal's start with a chip, that we found.**

![Dots for the seconds to a start with a model, on a scale where each line is ten times the one before. Advertised: Runpod 0.2, Beam 2 to 3. Measured by the seller itself: Modal 13.8 from a copy of memory, Google 19 for a small model, Runpod 68 to 98, and 110 to 591 for the first start of a new endpoint. Measured by others: Google 191 to 452, AWS 484.](../../assets/charts/sls-starts.svg)

**Figure 3. The advertised start and the real one are minutes apart.** Source: company pages and own tests (grades C and D), two outsiders with single runs (grades C and E), 2025 and 2026, `data/calc/serverless_starts.csv`. Models and chips differ.

| What | Result | Conditions | Grade |
|---|---|---|---|
| Runpod's quick start | Worked for [3 of 8 requests](https://www.runpod.io/blog/benchmark-serverless-endpoint-choose-gpu) | Its own test, small model, seven minutes after the last request | C |
| Modal, model woken from a copy of memory | 13.8 instead of 95.7 seconds | Its own test, more than 10,000 starts, chip missing | D |
| Rooms for agents, [100 at once](https://www.computesdk.com/benchmarks/sandboxes/burst-tti) | Modal 0.65 seconds, 15th of 55 sellers; Beam 0.69, 17th; Google 2.51 | Test of ComputeSDK, 25 December 2026, no chip. It sells a router to these sellers, and Google's service sponsors its site | C |
| Rooms for agents, [one at a time](https://aimultiple.com/ai-agent-sandbox) | Modal 0.67 seconds, 8th of 11; Northflank 6.61, last. The same job then took 132 seconds at Modal, the longest of all, and 73 at Northflank | Outside test, 28 December 2026 | B |

One popular test page with the numbers 1.8, 4.2 and 6.5 seconds gives no records. It earns a commission from Runpod. We do not use it.

![Table of the ten sellers with security cases since July 2026: Northflank, customers' keys stolen in October. Runpod, a renter could reach other customers' storage in September. Beam, three critical holes in its open engine in November. Modal, a customer's program misused in July. None found for Koyeb, Cerebrium and AWS Lambda. Replicate, Google and Azure had older cases. The parents of Replicate and of Cloud Run had cases of their own in September and December.](../../assets/svg/sls-security.svg)

**Figure 4. Who runs strangers' programs needs strong walls.** Source: notices of the sellers and the public list of holes, July to December 2026, `data/calc/host_security.csv`.

**Two parents had cases of their own.** Cloudflare, owner of Replicate, had one in September. At Google somebody copied code of two Gemini models from a test environment on [24 and 25 December](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm). Neither notice names Replicate or Cloud Run.

## Which one for which job

| Job | Look first at | Because |
|---|---|---|
| Rare calls, small model | Runpod, Modal | Short waiting, small bill |
| Calls all day | Koyeb, or a rented machine | Lowest price for each hour. The start does not matter |
| Newest chips by the second | Modal, Runpod, Beam | B300 without a contract |
| Agents that need rooms and chips | Modal, Beam | Their rooms started in the front third of 55 sellers. But in another test work inside Modal's rooms was the slowest of eleven |
| Must stay in an existing cloud account | Cloud Run, Lambda, Container Apps | Rights, network and bill are already there |
| Demo of a known public model | Replicate | Nothing to build, and waiting is not billed for public models |

This table is our reading, not a test. The price of a room alone differs even more, from $0.03 to $0.25 an hour (`data/calc/serverless_sandbox_price.csv`). How many firms name each seller as a supplier is in `serverless_customers.csv`: Modal 72, Replicate 11, Runpod 9, the others fewer.

**One weakness each.** Modal may interrupt a job with a chip at any time. Runpod's machines wait when the site has no free chip. At Beam the machine around the chip costs more than the chip. Koyeb's future under Mistral is open. Google decides how long the customer pays for waiting.

## What would change this answer

- A test of real starts by a neutral party with the same model everywhere.
- An H100, H200 or B200 at one of the three large clouds.
- A closed sale of Koyeb.
- Copies of a chip's memory that leave the test stage at Modal.

## Related pages

- [Modal](../deep-dives/modal.md) · [Anyscale](../deep-dives/anyscale.md) · [Runpod in short](../profiles/03-platforms.md)
- [Orchestration](../../part-3-frameworks/layers/3.11-orchestration-routing.md) · [rooms for agents](../../part-3-frameworks/layers/3.12-structured-output-runtimes.md)
- [A lost lead](../case-studies/07-lost-lead.md), the story of Replicate

## Sources

- [B] Modal, prices and questions, 31 December 2026. <https://modal.com/pricing>
- [B] AWS, how Lambda grows and shrinks with chips. <https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-scaling.html>
- [C] AWS (2026-11-18). Lambda with GPUs. <https://aws.amazon.com/blogs/aws/aws-lambda-now-supports-gpu-instances-for-event-functions-on-lambda-managed-instances/>
- [C] Runpod (2026-11-24). Which chip for a serverless endpoint. <https://www.runpod.io/blog/benchmark-serverless-endpoint-choose-gpu>
- [C] Northflank (2026-10-30). Report on the break-in. <https://northflank.com/blog/incident-report-october-30-security-incident>
- [B] The public list of holes, CVE-2026-120308 in beta9. <https://api.osv.dev/v1/vulns/CVE-2026-120308>
