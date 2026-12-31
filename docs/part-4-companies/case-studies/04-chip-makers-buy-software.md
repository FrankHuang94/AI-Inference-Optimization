# 4.6.4 Why chip makers buy inference software companies

**Type:** business case 4.6.4 · **Checked:** 2026-12-31 · **Question:** makers of chips have bought about forty software firms since 2018. What do they say they want, and what happens to the software afterwards? · **Reading time:** 7 minutes

## The short version

- **We count 40 purchases, licenses and hires since 2018,** 31 of them of firms whose main work was to run, shrink or compile models. NVIDIA made eleven, AMD six.
- **Some buyers say it plainly:** the software shall make their own chips easier to use. "I want to sell CPUs, and this will help us do it", said one. Of 20 statements that we found, 6 name the buyer's own chips, 4 promise openness, and 10 say neither.
- **Most products end.** Of the 26 whose fate we could see, 6 live on and 20 have ended or been folded into the buyer's own. What became of the teams we could follow only in part.
- **Support for rivals' chips rarely survives.** In eight cases there is a document. It ended in four, was restricted in one, was kept in two, and one product never had it.
- **Buying is only one way.** AMD sends more people into the open engines than any rival. Nobody can buy these engines.

(Conflict note: Anthropic made the author of this page. NVIDIA and AMD have invested in Anthropic. Anthropic runs its models on chips of NVIDIA, Google and Amazon, and from 2027 of AMD.)

## What happened

![Columns of purchases by year: 2018 two, 2019 one, 2020 two, 2021 three, 2022 three, 2023 five, 2024 six, 2025 ten, 2026 eight, split into NVIDIA, AMD and others.](../../assets/charts/buys-years.svg)

**Figure 1. More than half of all purchases fall into the last two and a half years.** Source: our count, `data/calc/chipmaker_buys.csv`, 2018 to December 2026. Apple counts as a maker of chips.

**The rule.** We counted firms whose software runs, shrinks, compiles, serves or schedules models. Left out are purchases of other chips, of model labs, and of storage and network hardware. Nine rows at the edge are marked. A search for more buyers such as Arm, Samsung and Broadcom found none.

**Who sells?** Mostly small teams. They come in waves. From 2018 to 2022 it was mostly tools for small devices and special chips, from 2023 to 2025 compilers and hosts, in 2026 whole platforms such as [Modular](../deep-dives/modular.md) and Hugging Face.

## The numbers

![Six quotes in two rows. For the buyer's own chips: Ampere on OnSpecta, AMD on Nod.ai, Infineon on Imagimob. For many kinds of chips: Qualcomm on Modular, AMD on Brium, NVIDIA on Hugging Face.](../../assets/svg/buys-words.svg)

**Figure 2. Two kinds of reasons.** In our list 6 buyers name the first kind and 4 the second. Ten statements fit neither, and for 20 deals we found none. Source: releases and interviews, 2021 to 2026, quoted in `data/calc/chipmaker_buys.csv`, grades C to E.

| Price | Deals | Grade |
|---|---|---|
| In a filing | License of Groq by NVIDIA $17B; Hugging Face about $11.9B (not closed); Modular by Qualcomm $2.6B in the books; parts of Pliops by Astera Labs $74M | A |
| Only in the press | Run:ai about $700M; CentML $300M to $400M; Deci about $300M; OctoAI $165M to $250M | E |
| Not disclosed | Most of the others | |

NVIDIA gave no reason in public for OctoAI, Deci, CentML, Lepton and OmniML, and never announced some of them.

## Checking the arithmetic

**Why can a chip maker pay more than a software firm earns?** Take the purchase of CentML and the highest price reported, $400 million. NVIDIA's sales to data centers in its fiscal year 2026 were $193.7 billion. $400 million is 0.2% of that. If better software keeps one customer in five hundred from turning to another chip, it has brought in as much in sales as it cost. Sales are not profit, and nobody can show such an effect. But the order of size explains the price. The same firm as a business of its own would have needed many years.

For a small maker the sum looks different. Ampere, Nordic or d-Matrix sell far less. For them a purchase buys time: a finished tool in place of two years of work. That is our reading of their releases.

## What happens to the product

![Two stacked bars. Products: 6 live on, 20 ended or folded in, 2 sales not closed, 3 not checked. Support for other makers' chips in the eight documented cases: ended 4, restricted 1, kept 2, never there 1.](../../assets/charts/buys-fate.svg)

**Figure 3. Two of eight kept the door open.** Source: `data/calc/chipmaker_buys.csv`, state of December 2026, 31 core cases. The end of the old service counts as the end, also where the buyer uses its name again (Lepton) or gives its program away (CentML). An address that leads to the buyer counts as folded in. Where [page 4.8](../4.08-deals.md) has the same deal, the label is the same.

![Table of before and after. OctoAI: NVIDIA, AMD and Amazon chips before, closed after. Deci: models for Qualcomm and Intel before, gone after. Codeplay: plug-ins for NVIDIA and AMD before, no longer supported after. Nexa AI: any hardware before, only Snapdragon after. Cartesiam: many small chips before, others only with a special license after. Edge Impulse: many makers before and after. Modular: NVIDIA and AMD before and after.](../../assets/svg/buys-neutral.svg)

**Figure 4. Four of seven tools lost the chips of other makers, one limited them, two kept them so far.** Source: code, documentation and releases, 2024 to 2026, grades A to E.

- **Ended.** Codeplay let programs for Intel's tools run on NVIDIA and AMD chips. Intel bought it in 2022. In December 2026 an Intel project wrote: ["The plugins are no longer supported"](https://github.com/IntelPython/dpctl/commit/4a5c43e5892b40fc8f4c97cd30218e9e2c0fccde). Nexa AI promised speed "on any hardware" in January 2026. Under Qualcomm its engine ["runs only on Qualcomm Snapdragon"](https://raw.githubusercontent.com/qualcomm/GenieX/d4369e786bb2a33d193b93ecca639ec48c69ee9f/README.md).
- **Kept so far.** [Edge Impulse](https://docs.edgeimpulse.com/hardware), also bought by Qualcomm, still lists boards of a dozen makers, and Modular still serves NVIDIA and AMD. Outside these eight the planner Slurm got a new plug-in for AMD chips from NVIDIA's own people.

## Other ways to the same goal

![Five ways with an example each. Buy the firm: AMD and Nod.ai. License and hire: NVIDIA and Groq. Open your own software: NVIDIA's Dynamo, AMD's ROCm. Send people into open projects: AMD, 145 people in vLLM. Invest in the firm around a project: NVIDIA, AMD and MediaTek in RadixArk.](../../assets/svg/buys-ways.svg)

**Figure 5. The cheapest way may be to send engineers.** Source: `data/calc/chipmakers_in_projects.csv`, deals and rounds, 2025 and 2026.

In the second half of 2026 AMD's people made 1,343 changes to vLLM and 791 to SGLang, more than any other chip maker (counted by the address of the author). The result is a free engine that runs on its chips, and every user of it is a possible customer.

**"Open" can also mean closed to others.** Huawei has published much of its software since 2025. Its [license](https://raw.gitcode.com/cann/ops-nn/raw/master/LICENSE) forbids using the code for processors of anybody else.

## What was not disclosed

- The price of most deals, and the reasons for NVIDIA's.
- Why Intel stopped Codeplay's plug-ins.
- What Nordic, Rebellions and d-Matrix will do for users with other chips.

## The lesson

By our reading a chip maker rarely buys a software business. It buys a team that knows how to get the last tenth out of a chip. For the team this is often the best offer, as [the compiler startups](03-compiler-startups.md) show. For a customer it is a risk. Whoever builds on a neutral tool should ask two questions. Who would buy this firm? And is there a free version that goes on without it?

The nearest semiconductor comparison is a chip factory that buys a design-software house. The tools would get better for that factory's process and slowly worse for all others. That is why the industry kept its toolmakers independent. The comparison breaks on the open engines. They are the toolmaker that nobody can buy, though their firms can be.

## Related pages

- [NVIDIA](../deep-dives/nvidia.md) · [Modular](../deep-dives/modular.md) · [the compiler startups](03-compiler-startups.md) · [deals](../4.08-deals.md)
- [NVIDIA opens its software](../../part-3-frameworks/case-studies/04-nvidia-opens-software.md) · [AMD and the gap that comes back](../../part-3-frameworks/case-studies/06-rocm-amd.md)
- [6.1 Which layer captures value?](../../part-6-synthesis/6.1-value-capture.md)

## Sources

- [A] Filings of NVIDIA, Qualcomm and Astera Labs, 2026. Rows in `data/deals.csv`.
- [A] Intel, project dpctl (2026-12-04). <https://github.com/IntelPython/dpctl/commit/4a5c43e5892b40fc8f4c97cd30218e9e2c0fccde>
- [A] Huawei, CANN license. <https://raw.gitcode.com/cann/ops-nn/raw/master/LICENSE>
- [B] Qualcomm, GenieX. <https://raw.githubusercontent.com/qualcomm/GenieX/d4369e786bb2a33d193b93ecca639ec48c69ee9f/README.md>
- [E] The Next Platform (2021-08-03). Ampere and OnSpecta. <https://www.nextplatform.com/ai/2021/08/03/ampere-computing-buys-an-ai-inference-performance-leap/1640774>
