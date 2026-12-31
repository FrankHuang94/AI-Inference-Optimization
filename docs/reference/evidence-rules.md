# Evidence rules

Every performance claim in this repo carries its conditions and a grade. Every other fact carries a date, a type and a source.

## Grades

| Grade | For a performance claim | For any other fact (date, funding, license, feature) |
|---|---|---|
| **A** | Independent benchmark, or a result someone else has replicated | Public record that anyone can check: filing, price list, package index, tagged source code |
| **B** | Paper with code or a detailed method | Paper, official documentation or release notes |
| **C** | Detailed engineering post by the company | Detailed first-party account |
| **D** | Company claim without enough detail | Short company statement or press release |
| **E** | Press report or estimate | Press report or estimate |

**Missing conditions cost one grade.** A full set is: model, chip and chip count, software version, precision, prompt set or lengths, load, baseline and date. If one or more is missing, the grade drops one step, once. So a paper that leaves out precision is a C, and an independent test that leaves out the software version is a B.

**One exception.** Some results only count right and wrong answers, not speed. They hardly depend on the chip, the engine or the load, so those three are not counted as missing for them. Model, test, date and number format still are, because fewer bits can change answers. For closed models, where only the maker knows the format, and for tests of code, the format does not apply.

The left column comes from the build spec. The right column extends the same ladder to facts that are not measurements.

## Conditions every performance claim needs

Model · hardware and chip count · software version · precision · input and output length · batch or concurrency · speed per user · baseline · date. Write **not stated** for anything missing. Never fill a gap.

## Rules that decide arguments

1. **Never multiply gains.** Two techniques that each double speed rarely give four times together. Show a measured combination or call it a model.
2. **Give the whole curve, or say which point.** Results change sharply with speed per user.
3. **Name the baseline.** "Three times faster" than an untuned setup is a different claim from three times the best public software.
4. **Revenue has a type:** recognized, run rate, bookings or forecast. Always add the date and who said it.
5. **Reported is not closed. A license is not an acquisition.**
6. **Show disagreements.** When sources conflict, print both.
7. **History goes to whoever published first.** Use the first arXiv version, tag, upload or post, and link it.
8. **Case studies must reconcile.** Recalculate from stated inputs. If it does not work, say so.
9. **Framework facts have a version.** Code links use the commit pinned in `data/frameworks.csv`.
10. **Anything unverified is marked `[VERIFY]`** and listed in the [verification log](verify-log.md).

## The advantage test on company pages

Every company deep dive scores nine factors from 0 to 5 by the same rule. The scores are this repo's judgment. The facts for and against each one are in `data/calc/advantage_scores.csv`. The score is for what the company itself sells. In general: 0 none, 1 weak, 2 some, 3 clear but copyable, 4 strong, 5 hard to copy with proof. In detail:

| Factor | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Speed or cost lead | Mostly in the middle or the back half of independent ranks, or no outside test of the speed or cost of what the company itself sells | Near the front with some products, and at most half of all its places in the back half | In the front third with most measured products | First or second with most of them | The same for a year or longer |
| Workflow lock-in | A standard interface and nothing else | A broad product on standard interfaces | Customers write code for it that must be rewritten to leave | It also holds data or state that is hard to move | Customers who tried to leave and came back, on record |
| Influence over open source | Uses it | Owns a small tool that it still cares for, sends changes regularly, or helps to maintain a library of others | Owns or leads a widely used library, or is among the main writers of an engine | Leads one of the main engines | Leads it and controls its name and most of the votes |
| Access to chips | The customer brings them | Rents from a few sellers | Rents from many with long orders, or owns a small fleet | Owns a large fleet, or has first call on supply | Builds its own chips, or data centers on a large scale |
| Customer relationships | Anonymous use | Logos and praise, or cases whose numbers only the seller gives | Cases from real use with numbers that a customer gives, too | Customers speak for themselves, and its engineers build with them | Contracts over years, or retention, shown in a filing |
| Proprietary workload data | None, or only counts of what sells | Improves its product with what it sees in customers' requests, within limits | The same, with a gain that outsiders have measured | Rivals cannot get like data | That lead has lasted a year or longer |
| Talent | Few known names | A solid team | A strong team in a small market where people move | Main authors of methods or tools for running models that the whole field uses work there | They stayed for years while rivals tried to hire them |
| Neutrality across chips and models | One chip and one family of models | One chip maker, few models | Any open model on many clouds, in practice one chip maker | Several chip makers in production | Any chip and any model, confirmed by customers |
| Access to capital | Under $50M raised | $50M to $500M | More than $500M, but rivals can match it | A profitable business or a strong parent pays | The balance sheet of a very large company |

Some additions. For the speed or cost lead we count the ranks for speed and the ranks for cost apart, and the better of the two decides. A fast tier counts as a product of its own. One model, or one reading of half an hour on a marketplace, gives at most a 2, because prices and speeds there change by the hour. If only a side business has been measured, that counts, and the page says so. Good results of a free engine are no lead for the company behind it, because every rival can use the engine. In the same way, chips on which only the free engine runs do not count for the neutrality of the company behind it. Customer relationships lose one point if well-known customers left after trouble in the last year, or if a neutral source reports a group of unhappy ones. A firm that a larger one owns gets 4 for capital and not 5, because the owner decides what it may spend. NVIDIA's software is no firm of its own, so it is scored with the money of the whole company. A factor for which we found no evidence gets the lower of two possible scores.

The main engines are vLLM and SGLang. The verdict follows from the evidence and not from the sum. Paying customers prove that a product works, not that it leads. A service with a large public run rate counts as proven to work even without an outside test. **Durable:** rivals have tried for a year or more and failed. **Temporary:** the strengths are real and can be copied. **Unproven:** the company is too young, or its main claim has no outside evidence.

**Do not add the scores up.** The factors favor different kinds of firms. Engine companies do well on open source by their nature and badly on chips. Hosts with a public price list are measured more often than others. Two companies with the same sum can be very different.

## Sources to avoid

Ranking sites, generated comparison pages and SEO blogs may supply a name to look up, never a fact. Quotes stay under 15 words and carry a link.
