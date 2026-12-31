# 4.6.2 Turning an open-source engine into a company

**Type:** business case 4.6.2 · **Checked:** 2026-12-31 · **Question:** how did older firms earn money with a program that is free, and can the firms behind vLLM and SGLang do the same? · **Reading time:** 8 minutes

## The short version

- **Only one of the five ever lived from selling the free program itself.** Red Hat did it, in boxes, until 2001, and then gave it up for subscriptions. The four younger firms never lived from it. They sell something beside it: extra functions, a hosted service, or years of repairs.
- **It took time.** From the first release to the company 2 to 4 years, from there to a known revenue 4 to 6 more.
- **Hosting came late and then won.** At Elastic and Confluent it brings about half of the money today, at their first filings 10% to 16%.
- **Three of five closed a part of their license.** A fourth, Red Hat, kept the license, and since June 2023 it gives its [exact sources](https://www.redhat.com/en/blog/furthering-evolution-centos-stream) to customers only. Two of the three name the clouds that sold their work as the reason. The new engine firms can hardly do that. Foundations hold the names, and many outsiders wrote the code.
- **Two of the three new firms started with 14 and 15 times the money.** All three write a smaller share of the code than most of the older ones did. None has shown a revenue figure.

(Conflict note: Anthropic made the author of this page. IBM, which bought three of the five older firms, has been a [partner of Anthropic](https://newsroom.ibm.com/2025-10-07-2025-ibm-and-anthropic-partner-to-advance-enterprise-software-development-with-proven-security-and-governance) since October 2025. Databricks, another of the five, has sold Claude under a [five-year contract](https://www.databricks.com/company/newsroom/press-releases/databricks-and-anthropic-sign-landmark-deal-bring-claude-models) since March 2025, and it has invested in Inferact and RadixArk. Several investors of the new firms hold shares of Anthropic, see the pages of [Inferact](../deep-dives/inferact.md) and [RadixArk](../deep-dives/radixark.md).)

**The yardsticks:** Elastic (search), Confluent (data streams), HashiCorp (tools for clouds), Databricks (data processing) and Red Hat (Linux). Three of them filed audited numbers for years. Databricks comes from the same line of laboratories at Berkeley as vLLM. Red Hat is the one firm that grew large on support alone.

## What happened

![Lines for seven firms from the first release of the free program to the company and to the first known revenue, in years. Elastic, Confluent, HashiCorp and Databricks needed 2 to 4 years to the company and 4 to 6 more to a known revenue. Inferact, RadixArk and Tensormesh needed 1 to 2.4 years to the company and have no known revenue.](../../assets/charts/oss-years.svg)

**Figure 1. The new firms were founded faster. Revenue is still to come.** Source: prospectuses, code histories and company posts, 2010 to 2026, `data/calc/open_source_companies.csv`, grades A to D.

**First they gave the program away, then they looked for something to sell.** Elastic began with support and training. A first small paid program came in 2014, the important paid functions in 2015. Databricks sold a hosted service from the start. "We do not sell support separately", Elastic wrote in its [prospectus](https://www.stifel.com/prospectusfiles/PD_3793.pdf). It found the pure support model wrong, because the seller gains "from low software quality".

**Then the clouds came.** Amazon sold the free programs as services of its own.

![Dates from 2018 to 2024. Confluent closes its own additions in December 2018. Elastic leaves the open license in January 2021, and Amazon answers within days with its own copy. In June 2023 Red Hat gives its exact sources to customers only. HashiCorp leaves the open license in August 2023, and a foundation takes in a free copy in September. Elastic adds an open license again in August 2024.](../../assets/svg/oss-licenses.svg)

**Figure 2. Every closing brought a copy, or left the core open.** Red Hat's step was no change of license. Source: posts of the firms, Amazon and the Linux Foundation, 2018 to 2024, `data/calc/open_source_events.csv`.

Jay Kreps of Confluent [wrote](https://www.confluent.io/blog/license-changes-confluent-platform/) that small communities should not be "free and unsustainable R&D for tech giants". Kafka itself he could not close. It belongs to a foundation. Shay Banon of Elastic [looked back](https://www.elastic.co/blog/elasticsearch-is-open-source-again) in 2024: "while it was painful, it worked."

## The numbers

![Bars of where the money came from, hosted part in color. Elastic: 16% hosted in the year to April 2018, 48% in the year to April 2026. Confluent: 10% in 2019, 54% in 2025. HashiCorp: 2% in the year to January 2019, 13% in the year to January 2024.](../../assets/charts/oss-mix.svg)

**Figure 3. The hosted service won, at two of three.** Source: prospectuses and annual reports, 2018 to 2026, `data/calc/open_source_mix.csv`, grade A. Confluent's share for 2019 is our division.

| Firm | First known revenue | Last known revenue | What became of it |
|---|---|---|---|
| Elastic | $88.2M, year to April 2017 | [$1,739M](https://s206.q4cdn.com/471820867/files/doc_events/2026/Oct/15/Elastic-N-V-Annual-Report-2026.pdf), year to April 2026 | Listed, independent |
| Confluent | $65.2M, 2018 | [$1,167M](https://www.sec.gov/Archives/edgar/data/1699838/000169983826000006/cflt-20251231.htm), 2025 | IBM, March 2026, $11 billion |
| HashiCorp | $53.9M, year to January 2019 | $583M, year to January 2024 | IBM, February 2025, $6.4 billion |
| Databricks | $200M, run rate, October 2019 | above $8 billion, run rate, December 2026 (company, grade D) | Private |
| Red Hat | [$5.2M](https://www.linuxtoday.com/infrastructure/cnet-news-com-red-hat-files-to-go-public/), year to February 1998, and $10.8M the year after; above $1 billion in 2012 | $7,327M, 2025 | IBM, July 2019, $34 billion |

**Who writes the free program?** That decides who can steer it.

![Bars for the share of changes in 2026 by person. Elastic 73%, Anyscale 62%, HashiCorp 60%, Confluent 35%, Databricks 31%, RadixArk 23%, Tensormesh 23%, Inferact 14%.](../../assets/charts/oss-share.svg)

**Figure 4. The young firms write less of their engine than the older ones do.** Source: code histories of 2026, all changes of a person whose last company address is the firm's, our count, grade A. People who never used such an address are missing, so all shares are at least that large.

In their first full year HashiCorp stood at 16%, perhaps too low because of private addresses, Confluent at 33%, Elastic at 35% and Databricks at 42%. Anyscale, not one of the five, had 16%. The new three stand at 14% to 23%. That is below Confluent, Elastic and Databricks, and about level with HashiCorp and Anyscale or above them. In the second half of 2026 AMD alone wrote 15% of vLLM, by person.

## Checking the arithmetic

All sums are in `scripts/calc/open_source_companies.py`.

- **Years.** Elasticsearch came out in February 2010, the firm was founded in 2012: about 2 years. Kafka: January 2011 to September 2014, 3.7 years. We count whole months, and whole years where the month is not known. VLLM: June 2023 to November 2025, 2.4 years.
- **Growth.** Confluent 1,166.7 / 65.2 = 18 times in seven years. Elastic 1,739 / 88.2 = 20 times in nine.
- **What IBM paid** for each dollar of the last full year's sales: Confluent $9.4, HashiCorp $11, Red Hat $10.
- **First rounds.** Inferact $150 million against Elastic's $10 million: 15 times. RadixArk $100 million against Confluent's [$6.9 million](https://globalventuring.com/blog/2014/11/12/linkedin-makes-first-venture-investment-backing-confluent/): 14 times. Eleven to thirteen years lie between them, and prices rose. The third new firm does not fit. Tensormesh began with $4.5 million.

![Where the firms ended. IBM: Red Hat for 34 billion dollars, HashiCorp 6.4, Confluent 11. Stock market: Elastic. Private: Databricks. Open: Inferact, RadixArk, Tensormesh.](../../assets/svg/oss-ends.svg)

**Figure 5. IBM now owns three of the five.** Source: company releases and filings, 2019 to 2026, rows in `data/deals.csv`.

**A yardstick, not a forecast.** If Inferact took the same four to six years to a first known revenue of $54 to $88 million, that would be 2029 to 2031.

## What was not disclosed

- Any revenue of Inferact, RadixArk or Tensormesh.
- What the engine that Inferact installs at customers contains beyond the free one.
- Three to four years of revenue of the older firms, between the first sale and the first filing.
- Databricks' profit.

## The lesson

**The free program is the advertisement, not the product.** The one of the five that sold it for a while, Red Hat, grew large only after it had stopped.

**One defense is gone.** Closing the license protected three of them for a while. For vLLM and SGLang the name lies with a foundation or a charity, and hundreds of outsiders keep their rights. The license does allow everybody, the makers too, to sell a closed version. So the way of Databricks remains: host it, and keep better parts private (our reading). Inferact and RadixArk say that they give their engine work [away](../comparisons/03-inferact-radixark.md).

**The rivals are different.** For Elastic it was one cloud. For vLLM it is every seller of tokens, and the chip makers write the code themselves.

**What would settle it:** a first revenue figure with date and speaker, or an engine part that one of the three keeps to itself.

## Related pages

- [Inferact](../deep-dives/inferact.md) · [RadixArk](../deep-dives/radixark.md) · [Tensormesh](../deep-dives/tensormesh.md) · [Anyscale](../deep-dives/anyscale.md) · [Red Hat](../deep-dives/red-hat.md)
- [The compiler startups](03-compiler-startups.md), a group that went another way
- [History of the frameworks](../../part-3-frameworks/3.00-history.md)

## Sources

- [A] Elastic, prospectus of October 2018. <https://www.stifel.com/prospectusfiles/PD_3793.pdf>
- [A] Confluent, prospectus. <https://www.sec.gov/Archives/edgar/data/1699838/000119312521178773/d63025ds1.htm>
- [A] HashiCorp, prospectus. <https://www.sec.gov/Archives/edgar/data/1720671/000119312521319849/d205906ds1.htm>
- [C] Confluent (2018-12-14). License changes. <https://www.confluent.io/blog/license-changes-confluent-platform/>
- [C] Elastic (2024-08-29). Open source again. <https://www.elastic.co/blog/elasticsearch-is-open-source-again>
- [D] The Linux Foundation (2023-09-20). OpenTofu. <https://www.linuxfoundation.org/press/announcing-opentofu>
