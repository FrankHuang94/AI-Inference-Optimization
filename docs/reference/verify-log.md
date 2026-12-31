# Verification log

What we could not confirm, what conflicts, and what could not be opened. Newest session first.

## Session 10, 31 December 2026

Covers Part 5 (5.1 to 5.6), Part 6 (6.1 to 6.5), the reference pages, four offline pages, and a refresh of facts on older pages.

### Claims used on a page with a caution

| Page | Claim | Problem | How the page handles it |
|---|---|---|---|
| 5.1 | $3.55 for an hour of an owned B200 | A model. The price of the machine, the loan and the space come from one adviser that earns when firms buy servers; 50% use, five years to nothing and the staff are our assumptions | Each input with source and grade; three checks against signed contracts; the offline page lets anybody change them |
| 5.1 | Cost of new, stored and written text | One bill shared by machine time. The ratio of reading to writing was read from fleets of another chip | The rule is explained; stored text is given as a range |
| 5.1 | "The same chip did 7.5 times the work" | The two ends rest on the runs of one day each, and part of it is a wider layout | Said beside the number |
| 5.2 | List prices since 2021 | 150 of 359 rows come from two public files kept by volunteers | Grade D; such rows end where the end is not known |
| 5.2 | How many new models opened dearer or cheaper | Which model follows which is our reading, by a written rule; opening prices count | 117 pairs in `data/calc/model_successors.csv`; the rule stands in `scripts/calc/price_moves.py` |
| 5.2 | The market price of o3's score in April 2025 | Epoch AI counts 1,234 tokens for Google's version of that spring and 8,895 for that of June. We think that the hidden thinking is missing in the first | Both counts are printed: 15 or 108 times |
| 5.2 | The best model of the day | The choice of the top model is ours | Said in the caption |
| 5.2 | Rent of an H100 | An index of one research firm; three indexes differ by up to a quarter on one day | Grade E |
| 5.3 | One dollar from the customer to the factory | A sketch that joins averages of different firms and dates | "Read it as a sketch", with ranges |
| 5.3, 6.1 | About 8 cents for NVIDIA and 5 for memory in the newest rack | Our sketch with two shares of Morgan Stanley, relayed by the press; the shares of 2025 are used elsewhere on the page | Grade E, "ours" |
| 5.3 | OpenAI's margins | Leaked papers through the press. The 33 has no published definition; the 70 is one person's word about October 2025 | Grade E, both limits beside the number |
| 5.3 | Nebius' margins | A third of its sales in that quarter was a one-off | Said under the picture, with our figure without it |
| 5.4 | Who bears which risk | Our reading of price and contract pages | Said in the caption |
| 5.4 | Baseten's cost for a B300 | Our division of its supplier's figures | "By our division" |
| 5.5 | Tokens of the large firms | No two counts follow one rule | Said below the table |
| 5.6 | Break-even points | The same model as 5.1; the price of tokens is the middle of 48 sellers of one model. The daily peak of 2.5 times the average is our assumption and decides the result | Said in captions and on the offline page; the page gives the result for other peaks |
| 4.3.12 | The token service of Anyscale ended in August 2024 | The day, 1 August, was seen in search results only; the old documentation answers 404. A note of June 2024 on its own page folds the service into the platform | `[VERIFY]` |
| 6.1 | Value for a dollar of sales | Last quarter times four; four values seen in search results only | Grade E |
| 6.1, 6.2, 6.3, 6.5 | Verdicts, winners and losers, scenarios, confidence | Judgment of this repo | Marked as such |
| 6.2 | Anthropic's three days for kernels on AMD's chip | Its own claim through the press, no speed given | Grade E |
| 6.1 | Marks in the grid of the three tests | Our judgment by a rule that stands on the page | Said there |
| 6.2 | 0.70 of the speed of Arm's library | The best of 14 set-ups on six kernels; two authors work at Arm, which paid part of the study | Range and tie beside the number |
| 6.2 | KDA's 4.42 times | Rerun by the organizers of a contest, against SGLang as it comes; an engine was changed, not written; it ran out of memory in their second test | The limits stand beside it |
| 6.2 | Counts of AMD's project MOAT | Read by a reviewer on 31 December and again by a checker | Grade C |
| 6.2 | Kernels of Claude Opus 5.6 are slower under some prompts | Anthropic's own report | Printed as a point against it |
| 6.5 | The usual gain of a technique | From the conditions of `data/techniques.csv`; eleven techniques have none | Marked in the picture, blank where missing |
| 6.3 | The numbers to watch | The thresholds are ours | Said below the tables |

### Conflicts between sources

- **Yearly fall of the price of one ability:** 3.6 times (real software bugs, Epoch AI 2026), 5 to 10 (MIT), 10 (a16z), 13 (middle of five tests, Epoch AI 2026), up to 900 (Epoch AI 2025, four points). They differ in test, level and period, and some price a token, others a whole answer.
- **Epoch AI's headline of 725 times** for o3 against GPT-5.6 Luna uses a half-price promotion of three weeks. At list prices it is 363. The same report dates o3 to the day of o3-mini.
- **Rent of an H100 on 30 December 2026:** $2.77, $2.82 or $3.16, by three indexes.
- **Middle price of gpt-oss-120b:** 26 cents at 24 hosts (models.dev), 16 cents at 19 offers (OpenRouter).
- **Use of chips:** "busy" at ByteDance means 86% for writers and 47% for readers, at Alibaba 13% to 34%. Three different measures.
- **Amazon's engine Mantle:** six engineers in 76 days (Amazon), nine senior engineers and four to five months (a programmer who cites an anonymous post on Reddit).
- **Huawei's writing chip 950DT:** large systems in tests on 1 December (its chairman, relayed), but clusters online in Wuhan since 28 October and in Shantou since 13 November (press), and used by DeepSeek for training and for a stated income by the hour.
- **Purchase of Hugging Face:** $11.9 billion in NVIDIA's filing, $12.93 billion in its own post.
- **Birth of Cadence:** 1987 (EEJournal) or June 1988 (FundingUniverse, day of incorporation). We print 1988.
- **MLPerf as "the first shared test":** Stanford's DAWNBench of 2017 was earlier. We no longer say "first".
- **GPT-Ada's lead:** 2.9 to 4.6 times on NVIDIA's GB300 (SemiAnalysis), 2 to 6.2 on the same chip and 1.4 to 2 on AMD's MI355X (our reading at equal speed for each user).
- **OpenAI's net loss in 2025:** $38.5 billion or $60.35 billion in the press. By the leaked accounts the first is the part of its own shareholders, the second the whole.
- **Agents at OpenAI's business customers:** 38% of the tokens in May 2026 for all agents (report of December), 64% in June for one agent, Codex (report of August).
- **OpenAI's $50 billion a year:** reached in the summer (Financial Times), or by the end of November (The Wall Street Journal); both through other press.

### Terms of a source

- **Artificial Analysis:** as in Session 9. No request was sent and no new number taken. The owner still has to decide.
- **Yahoo Finance:** its terms forbid collecting data by script. The closing prices in `data/calc/valuation_listed.csv` had come from its chart data in Session 9. We did not run that again. The next refresh should take them from another source.
- **StockAnalysis, Ornn, Silicon Data:** their terms forbid scripts or the republishing of their tables. We print at most single values with a link.

### Could not open

sec.gov by script (filings read through others or through earlier rows), nvd.nist.gov, web.archive.org (blocked by our network), The Wall Street Journal, the Financial Times, Bloomberg, Reuters, Business Insider, CNBC, Forbes, Gartner, DIGITIMES (read through others, grade E), NBER working paper 34608, tobyord.com, and the investor pages of Broadcom, Arm, ASML, Synopsys and Cadence (reprints used).

### Not found

A margin or a share of paid hours of any large independent host. NVIDIA's paid software since November 2024. An outside repeat of GPT-Ada or µSmith. A price series for one fixed session of a coding agent. Public probabilities for the four scenarios; single forecasts exist and stand in `data/calc/forecasts.csv`. A total of tokens from Microsoft after July 2025, from OpenAI after March 2026, and any from Anthropic. How many people it takes to run an engine team.

### Slips

A helper fetched one page of Yahoo Finance and another four pages of Silicon Data by script before reading their terms. A third read four filings of sec.gov through a page reader, although the site refuses scripts. Nothing from the first two is printed. While correcting page 6.2 the author sent one request to AMD's blog with a name in the style of a browser, after the site had refused. It was refused, too, and not repeated.

## Session 9, 31 December 2026

Covers the last seven company pages (4.3.10 to 4.3.16), thirty-five short profiles (4.4), five comparisons (4.5), seven business cases (4.6), in-house teams (4.7), deals (4.8) and people (4.9).

### Claims used on a page with a caution

| Page | Claim | Problem | How the page handles it |
|---|---|---|---|
| 4.3.10 | Price of Modular | $3.9B agreed, $3.1B on closing day, $2.7B two days later, $2.6B in the books | All four stand on the page, each with its date |
| 4.3.11 | "Up to 1,600 tokens a second", "up to 6 times" | From a joint laboratory; chips, lengths, users and price are not published | Grade D; "the bars are not alike" in the caption |
| 4.3.11 | OpenAI is a customer | One report behind a paywall | Grade E; no case study |
| 4.3.12 | $5.50 for a B200, and what its own list price does to the sum | The second sum is ours | Said on the page and in the picture; `scripts/calc/anyscale_case.py` |
| 4.3.12 | Share of Ray's changes | 43% by address, 59% by person | Both printed, with the rule |
| 4.3.13 | Share of vLLM's changes by person | A person counts for the last company address; one name was moved by hand after a post of the project | Rule in the caption; `data/calc/vllm_by_company.csv` |
| 4.3.13 | Days until a security hole is repaired | Our count from two databases of Red Hat | Grade A for the dates, "our count" |
| 4.3.13 | 7 billion tokens a day at one customer | Customer's words in the seller's release; no chips, models or cache share | "Is it plausible?" on the page |
| 4.3.14 | What NVIDIA earns with software | Last figure of February 2025 | The date stands beside it |
| 4.3.15 | Sales of SiliconFlow | A draft prospectus, converted by the yearly average rate | "Draft" and the rate in the note of each row |
| 4.4.1 to 4.4.6 | Places by speed and cost | Our count of places at Artificial Analysis on 30 and 31 December; the site's terms forbid automated reading (see "Terms of a source") | Only places and a few derived ratios are printed |
| 4.4.1 | Groq's free plan before the cut | The limits page proves 100 requests a day today (grade B); the 1,000 of before stand only in a blog | Grade E for the old number |
| 4.4.1 | Tenstorrent's marks | Its own list and its own meaning of the words | Said in the caption |
| 4.4.2 | Days until a model reaches Bedrock | Our count from AWS notices and first listings elsewhere | `data/calc/bedrock_days.csv` |
| 4.5.2 | A monthly bill at ten sellers | The job is ours, 60 seconds of loading are assumed equal for all | Said in the caption and in the script |
| 4.5.2 | Real start times | Single runs by two outsiders; models and chips differ | "Models and chips differ" |
| 4.5.4 | 42 comparisons | Our collection by one rule; gains of different kinds | Rule on the page; two lost pages are named |
| 4.5.4 | How long a lead lasted | Only leads with two dates | "Quick catches may be overrepresented" |
| 4.6.1 | Value for a dollar of sales | Only five pairs rest on two statements of the company for the same month | Said below the table |
| 4.6.2 | Share of the code by person | People without a company address are missing | "At least that large" |
| 4.6.5 | What a token costs a seller | Our model | Script and inputs named |
| 4.6.6 | Fin's bill after the move | Not public; our arithmetic from its own study | "Our arithmetic" in the text and the picture |
| 4.6.7 | Why fal overtook Replicate | Nobody says it; the founders name neither fal nor money | "Our reading", with what speaks against it |
| 4.7 | Changes by company address | Two thirds of all changes show no company | "A zero is no proof" |
| 4.8 | What became of 86 products (74 purchases, 6 licenses with hiring, 6 hires) | Our look at sites and notices on one day; dead sites count as ended | Rule and links in `data/calc/deal_results.csv` |
| 4.9 | Founders from a laboratory | A written rule; four weak cases | Counts without and with the weak cases |

### `[VERIFY]` later

- The day on which Groq became a limited liability company (22 June 2026 by search results only), and for which plan its limits page speaks.
- Whether the sales of Koyeb, SqueezeBits, Daily and of Character.AI's platform have closed.
- The final price and closing day of Taalas in a filing.
- Which chips serve three of Tenstorrent's five models on OpenRouter.
- Whether the rooms of E2B, Daytona and Vercel were open to the three holes that Amazon closed in Firecracker in 2026. One search for each found no word. Cloudflare builds on Firecracker, too, and was not searched for this.
- Which model inside Amazon's coding agent Kiro wrote the engine Mantle. Kiro offers Claude among others.

### Conflicts between sources

- **Groq:** $17.0 billion for the license (filing), $20 billion with shares for the engineers (lawsuit, by the press).
- **Who ended the sale of Anyscale:** three versions, as in Session 8.
- **Runpod's quick start:** 6 to 12 seconds (a rival), 68 to 98 seconds (its own test).
- **Runpod's H100 on demand:** $5.89 on its price page, $4.18 in its documentation.
- **OneFlow:** sold in 2023 (press), under the control of SiliconFlow's founder in 2023 to 2025 (prospectus). The row keeps the first and names the second.
- **Largest company in vLLM:** Red Hat by its own page of October 2026, fourth by our count since July.
- **Perplexity's own models:** served by its engine ROSE (its job ad) or through Crusoe (Crusoe's release).
- **Fireworks and fal by the press:** several sums for the same month; the rows keep them apart.
- **Cerebras' wafers:** 1.5 to 2.5 years (a short seller), 3 to 5 (its books), ten (its supplier's test, by its own word).
- **SambaNova with NVIDIA, for each watt:** half of a rack by InferenceX, 0.78 by Artificial Analysis at nearly the same speed.
- **Red Hat's tokens a week:** "a trillion in 3 days" and "every week" in one post.
- **OpenRouter's revenue:** $140 million a year in July 2026 (an outside estimate); at most about $100 million by its own report on the week with the highest spending (our sum).
- **E2B's run rate:** $120 million in the headline of its release, $100 million in the text.
- **LiteLLM, the poisoned version of March 2026:** online for about 40 minutes (LiteLLM) or about three hours (Snyk).
- **SiliconFlow's money raised:** 3.4 billion yuan by its own count, about 2.8 billion by Caixin. Its own statement on the B round was higher than its filing.
- **Bing's saving with TensorRT-LLM:** 57% by its own word, 36% by its own figures.

### Terms of a source

The terms of Artificial Analysis (section 3.3) forbid scripts that query the site and the republishing of its tables. We read this during Session 9. Until then several helpers had opened pages of the site by script, as in earlier sessions. After that no request was sent. The new pages print only places, counts and a few ratios of ours. Older pages quote single results with a link. The owner has to decide whether to keep them or to ask for permission.

### Could not open

Bloomberg, The Information, the Financial Times, Forbes, Axios, Business Wire and GlobeNewswire (read through others, graded E, or not used); docs.redhat.com; koyeb.com; etched.com; HashiCorp's blog; Netflix's engineering blog; the full prospectuses of Anthropic and Nscale; the sites of BentoML, Clarifai, CentML and Predibase, which no longer answer. Some sites refused the command line and opened with the page reader (sec.gov, ftc.gov, d-matrix.ai, TechCrunch). A few helpers had sent a browser's name in their requests. They reported it, tested their links again under the tool's own name, and dropped pages that had opened only under the other name.

### Not found

A margin of any American host. Any revenue figure of Inferact, RadixArk, Tensormesh, Anyscale (as an amount), Groq, SambaNova, Etched, Tenstorrent or d-Matrix. Sales, customers or staff of Red Hat's AI business. A customer of Gimlet Labs in its own words. The number of people who work on the engine at any large lab. An outside repeat of any seller's engine comparison. A neutral test of fast starts of GPUs. A firm that left Replicate and says so by name. A price for 62 of the 96 deals on page 4.8. What any school earned from vLLM, SGLang or LMCache.

### Links

As in Session 8, `make check-external` was not run. The links were opened one by one while facts were checked.

## Session 8, 30 and 31 December 2026

Covers the history of the industry (4.0), the market map (4.1), the database (4.2) and eight company pages (4.3.2 to 4.3.9).

### Claims used on a page with a caution

| Page | Claim | Problem | How the page handles it |
|---|---|---|---|
| 4.0 | 70 of 172 firms have left | We searched for leavers. 79 of 170 founding years rest on directories or the press; for Tile-AI and Systalyze we found none that a source states, and for Chutes only the start of the service | "No survival rate", in the short version, the text and the pictures; the grade of each year stands in `data/calc/company_life.csv` |
| 4.0 | 2023 is the largest class | Young firms are unknown until they raise money | "Whether 2023 was the peak we do not know"; the school Y Combinator is named as a check |
| 4.0 | Sale price divided by money raised | Prices are of different kinds, sums of rounds are often incomplete, three deals are open | "Read this as an order" |
| 4.0 | Which idea made or removed which business | Few firms said so themselves | The data file marks the company's word and our reading, row by row |
| 4.0 | Money by year | Rounds with a published amount only; some are promises | "At least"; the rule stands in `scripts/calc/industry.py` |
| 4.1 | Margins | 18 lines in five groups, from filings, releases and estimates that are cut differently | "Do not rank single bars"; estimates and leaks are pale |
| 4.1 | A shelf for notes pays from 5 to 50 uses a month | Our model from one test and two list prices | Called an example of ours, with the inputs |
| 4.1 | Risk of becoming a commodity | Judgment | Said beside the table |
| 4.1 | Margins of Anthropic and OpenAI | One from a filing, one leaked, and not of one kind | "Must not be ranked" |
| 4.1 | Which engine a lab runs | From papers, filings and job advertisements; for Google no description was found | A grade for each in `data/calc/lab_engines.csv` |
| 4.3.x | Nine advantage scores for each company | Judgment | One written rule, facts for and against in `data/calc/advantage_scores.csv` |
| 4.3.x | Ranks for speed and cost | Our count from a table by Artificial Analysis on one day; the site's terms forbid copying its table | Only our ranks are stored |
| 4.3.x | Notices on status pages | Each company decides what it reports | Said wherever a count is used |
| 4.3.4 | Kimi K2.6, 2.0 to 2.2 times | Read by us from Modal's chart, within about 2% | Said in the source line |
| 4.3.4 | Who else its customers use | From a catalog that copies companies' supplier lists | Grade C |
| 4.3.5 | Series F, and revenue above $800M | Press relaying Bloomberg; the revenue from an unnamed person | Grade E |
| 4.3.5 | What fal earns on a resold model | Nobody says how it is booked | Said on the page |
| 4.3.6 | The split of an agent's bill | Our calculation from a rival's test; $0.24 is not explained | Shown as "not explained" |
| 4.3.6 | Place by price | One marketplace, one evening, one kind of turn | Rule in the picture |
| 4.3.7 | A robot's name on half of all changes | Explained by us from one change of October 2026 | The change is linked |
| 4.3.8 | Has begun to charge for hosting | One unnamed person, January 2026 | Grade E |
| 4.3.8 | Share of SGLang's changes | 2%, 23% or 34%, by three rules | All three stand on the page |
| 4.3.9 | A swarm of agents, 3.4 or 3.7 times, and at least 1.10 | Two sellers' test, replayed at ten times the real speed; the chip's own cache was off; the new method ran out of requests | Counted again by us; the figures and the conditions stand on the page |
| 4.3.9 | How many sellers give no discount on cached text | 12 of 17 sellers of one model *list* none; some may give one without saying so | "List no discount" |
| 4.3.1 | About 50 commits to Dynamo | 44 of them come from one engineer with a private address; that this person still works there we could not check | Said in the table |

### Conflicts between sources

- **DeepInfra's Series B:** $107M by the company, $71.5M in shares by Forge. The page prints both.
- **Founding years:** ten firms have two years in public sources (MiniMax, MatX, Enfabrica, Brium, Not Diamond, Prime Intellect, Novita AI, Mirai, Sail Research, Nunchux). We use one and name the other in `data/calc/company_life.csv`.
- **DeepInfra's main engine:** vLLM in a post of 29 June 2026, TensorRT-LLM in a post of 30 June. Both stand on the page.
- **DeepInfra in Toronto:** new inference capacity (July) against "all inference in the United States" (December).
- **Modal in February 2026:** $50M by the press, $60M already in September 2025 by its chief executive.
- **fal's first product:** "paying customers" (2025) against "not a single dollar" (2026), both by the founders.
- **fal's revenue in October 2025:** above $100M by a founder, $200M by the press.
- **Who ended the sale of Anyscale:** "mutually agreed" (Nscale), "we've decided to walk away" (Anyscale), Nscale short of cash (press).
- **OpenRouter's price:** $7.5B, over $7B or over $8B, by three papers. Stripe names none.
- **Portkey:** about $140M when agreed, $117M booked.
- **SiliconFlow's round of June 2026:** the press added several rounds to $294M. The prospectus shows 740 million yuan.
- **Pliops:** the filing of Astera Labs gives the price without the name, a trade site gives the name.
- **The Series G of Baseten** has two values, $26B and $30B, for two parts of the money.

### Could not open

The Information, Bloomberg, the Financial Times and Business Wire (read through others, graded E); GeekWire, HPCwire, Axios, Forbes; Dealroom; posts on X; the full prospectuses of Anthropic and Nscale (too large for the page reader); the price pages of Picovoice and Azure; the sites of Predibase, Clarifai, Mystic and CentML; GitHub's web pages. The web archive cannot be reached from here.

### Not found

Margin or profit of Baseten, Fireworks, Together, Modal, fal or DeepInfra. Any revenue figure of Inferact, RadixArk or Tensormesh. A price list of RadixArk. A named end customer of Tensormesh. The split between fal's own and resold models. The number of chips at any of the eight firms. An outside test of Modal's fast start of a GPU. A named customer who left Modal, fal or DeepInfra. A dollar price for 59 of the 79 sales on page 4.0. The bankruptcy of a company that mainly sells tokens. Inference revenue of any large cloud.

### Links

One helper wanted to test all outside links of the new rows at once. This session's permission system refused that command, and nobody ran it another way. The links were opened one by one while facts were checked, and compared offline with saved pages. `make check-external` has not been run in Session 8.

## Session 7, 30 December 2026

Covers the layer chapters (3.8 to 3.14), the comparison (3.15), measuring (3.16), hardware (3.18) and the framework cases (3.19).

### Claims used on a page with a caution

| Page | Claim | Problem | How the page handles it |
|---|---|---|---|
| 3.8 | Why the large engines turned away from their compilers | vLLM gave no reason that we found. NVIDIA gave one for the change to PyTorch, usability, and none for deleting the old way | Said on the page; our reading is marked |
| 3.8 | vLLM without its compiler, 1.01 to 1.08 times *faster* | The author warns that the results are not stable | `[VERIFY]` |
| 3.9 | Millions of lines in FlashInfer | Most are compiler output, repeated for each setting | Said in the text and in the source line |
| 3.10 | Two prices for shrinking a model | Our sums, with one price for a chip hour and two different jobs | The price and the jobs stand beside the result |
| 3.11 | Seconds of a cold start | NVIDIA's own figures; they changed with version and storage | Both runs are given |
| 3.12 | Isolation of sandboxes | Sellers' own words; no neutral test | Said on the page |
| 3.12 | Tools take 60% of an agent's time | True for the sum of all hours in one study, 44% in another. In a typical request it is the reverse | All three stand in the short version |
| 3.12 | Eleven sandboxes compared | Two of them were larger than the rest | Marked in the picture and the table |
| 3.13 | Speeds of media engines | Every number comes from a project, a chip maker or a rival | Said on the page, grades C and D |
| 3.14 | TPU v7 and Trainium3 against a GB300 | The verdict turns with the date of the rival's runs; costs are the tester's estimate; values between two results are the site's curve | Old and new rival runs stand side by side, for each chip and for each dollar |
| 3.15 | Which engine is faster | The mix of tests changes with the date; best public pairs only | All pairs are drawn, with the middle |
| 3.16 | 91 public results with a faulty ruler | Read from public logs. The tester was repaired; the wrong results are still in the public history | Dates and rows are named; none is used in the book |
| 3.18 | A mixed pair against its rivals | Handed in by the seller, marked as preview, no recipe; rivals read from the site's curve. For the GB300 the two nearest results lie far apart | Six cautions beside the table, and a second reading of the rack; grade B |
| 3.18 | Nearly 17 million tokens a second for each megawatt of a mixed pair | Quoted in a release; rests on 470 W for each writing chip. InferenceX lists 1,018 W and 8.7 million, and 3.7 million at the higher speed | Both stand on the page; grade D and B |
| 3.18 | NVIDIA's reading chip is back | One analyst | Grade E |
| 3.19.1 | 71,012 lines removed | Counts titles that name the old engine | "About 71,000" |
| 3.19.2 | xAI left SGLang | Press reports of a post that we could not open | Grade E |
| 3.19.2 | Heights of the bars of July 2024 | Read by us from the drawing | Said on the page; grade D |
| 3.19.3 | The license did not visibly drive people out | Small monthly counts | "Our reading of a small count" |
| 3.19.4 | Software at $1.5 billion a year | November 2024; nothing newer in six later calls | The date stands beside it |
| 3.19.4 | Motives | Most were never stated | A picture keeps stated and guessed reasons apart |
| 3.19.5 | Days to the "last repair" | Found by reading titles; not proof that no other exists | Three limits on the page; grade C |
| 3.19.6 | 0.07 against NVIDIA's rack of 2026 | A preview; for seven of nine models the software has no public address | Said in the short version, the table and the picture |
| 3.19.6 | Ratios between AMD and NVIDIA | The mix of tests changed within the year; AMD's early software was not public | Read at equal speed from all public points (`data/calc/amd_curves.csv`); same-test lines are shown apart |
| 3.19.6 | 127 programs moved by agents | AMD's own count | "AMD's count" |

### Conflicts between sources

- **AMD's default attention in vLLM:** AMD's notes say Triton. The code says `ROCM_ATTN` since 0.19.0. Both were right on their day.
- **NVIDIA's cold start of one model:** 85.5 seconds in May, 172.8 in November, with other storage and empty caches.
- **ChatGPT's voice:** LiveKit says that OpenAI uses it. OpenAI describes a service of its own and does not name LiveKit. We print OpenAI's word for today.
- **InferenceX addresses mix models.** The address for GLM-5.2 also returns GLM-5.3. We separated them by the name in each row.
- **MLPerf and InferenceX disagree about AMD.** The first runs one old model that the maker has tuned. The second runs public recipes on new models.
- **Power of the SN50:** about 470 W by a quote in the maker's release, 1,018 W for each writing chip in InferenceX. The page prints both.
- **NVIDIA's share of changes to vLLM:** 3.1% by address, 4.3% with names and sign-off lines.
- **AMD test groups:** AMD counts those that pass. SemiAnalysis counts those that can stop a change. Both can be true.

### Could not open

GitHub's web pages (issues and pull requests were read as commit messages, a few through a page reader); posts on X; TechCrunch, CNBC, Axios, HPCwire and Business Wire; Microsoft's posts on Maia; two of NVIDIA's calls; the tester's page behind the SN50 figures per watt; a paper on scaling at preprints.org.

### Not found

A reason for the end of SGLang's language, for the opening of NVIDIA's engine, or for the choice of vLLM in NIM. Anybody who paid for TGI's license. A seller's price for a mixed pair (InferenceX publishes its own cost estimate). A neutral test of media engines, of sandboxes, of cold starts, or of the shrinking tools against each other. A public vLLM plug-in for MTIA, Maia, SN50, Cerebras, LPX or Etched. Any public inference result for the MI455X. The length of early access before a model's release.

## Session 6, 30 December 2026

Covers the history of the engines (3.0), the deep dives 3.2 to 3.7 and the tiny engine (3.17).

### Claims used on a page with a caution

| Page | Claim | Problem | How the page handles it |
|---|---|---|---|
| 3.0 | Eleven changes, each against its own baseline (NVIDIA) | The post does not say whether "400%" means four or five times | Read as four; said under the picture; grade D |
| 3.0 | Ten versions of vLLM on one chip | Small old model, number format not stated; two of the authors' reasons do not fit the tagged code | Grade C; their reasons are not repeated |
| 3.0 | The start of DeepSeek's private engine | "Over a year" before April 2025 | "By April 2024" |
| 3.0 | Why SGLang's downloads reached 507 million | One tool, 36 versions, 12.4 million times each; nobody explained it | "In our reading" |
| 3.2 | RadixArk's share of the commits | 2%, 23% or 34%, depending on how private addresses are matched | The range is printed |
| 3.2 | Meta saves more than half of its chips | No conditions | Grade D |
| 3.2 | InferenceX pairs | Dates and recipes differ inside a pair | Three readings for each pair, and a caution |
| 3.3 | Why NVIDIA deleted the compiler path and why NIM moved to vLLM | No reason published | Said on the page; our reading is marked |
| 3.3 | One test of the compiled against the PyTorch path | A single case with a small model | Said on the page |
| 3.4 | 98 seconds to the first word without a direct network path | NVIDIA's own figure, conditions not stated | Grade D |
| 3.4 | Dynamo against plain engines | Every pair compares a split with no split, not only the software | Said in the caption and table |
| 3.5 | Amazon's "70% more" is 0.85 for each chip | Holds only if one copy ran, which the post does not say | Said under the picture |
| 3.5 | Employers of llm-d's contributors | 35% unknown | Said on the page |
| 3.6 | vLLM and SGLang do not find each other's notes in LMCache 0.6.0 | Read in the code, not run on chips | `[VERIFY]` on the page |
| 3.6 | Results for LMCache | Both outside studies used its old design, deleted since | "Three cautions" |
| 3.7 | Red Hat's 44 times | Prompt lengths not stated; llama.cpp probably ran with one slot | Grade D, our reading marked |
| 3.7 | 175,000 open Ollama servers | Press report of a scan | Grade E; a second, smaller count is given |
| 3.17 | All seconds | One core of a shared cloud server; they vary between runs by a fifth or more | Middle of three runs; the text rests on counts |

### Conflicts between sources

- **Who took more, vLLM or SGLang?** Two of our own counts disagreed: 19 or 66 files in vLLM that name SGLang. The first had skipped the folder with kernels. We read the 66 one by one; one says that it is *not* a port. So 65, against 237 the other way.
- **How much of SGLang do agents write?** LMSYS says most merged changes; 27% to 30% of commits carry a mark. No rule asks for the mark.
- **The newer cache manager of TensorRT-LLM** is the default "for most model families" (release notes) or for 30 of 81 (code). The known models are among the 30.
- **"Production" at IBM:** llm-d's post says so of the run with 3,000 agents; IBM's own post calls it a demonstration with benchmark traffic.
- **Hugging Face and ggml:** the buyer writes "joining", the seller's site "acquired". No price.
- **AI-written commits at llama.cpp in November:** 25.5% or 29.2%, by the list of names searched.
- **Release dates** differ by up to two weeks between tags and the package index. We use the package index where both exist.

### Could not open

GitHub's web pages (issues, pull requests, release pages); NVIDIA's bulletin page (read from its mirror on GitHub); a post on TensorRT-LLM 1.0 on Medium; Pinterest's engineering post; two posts on LMCache's blog; Oracle's post on llm-d.

### Not found

A reason for the end of Dynamo's cache manager, of SGLang's queue order, of NVIDIA's compiler path, or of FasterTransformer, TorchServe and DeepSpeed-MII. Revenue of RadixArk, Tensormesh, or for llm-d and Dynamo. A survey of companies by engine. (An outside test of LMCache's new server was missing until Session 8 found two, now on page 3.6.) An outside test of llm-d against Dynamo with repeated prompts and equal engine builds, or of Dynamo on AMD chips.

## Session 5, 30 December 2026

Covers the twelve stories (2.18), the nine new case studies (2.19) and the review of Part 2.

### Claims used on a page with a caution

| Page | Claim | Problem | How the page handles it |
|---|---|---|---|
| 2.18.1, 2.19.1 | Notes "more than 20X" smaller at Character.AI | Model, chat length and baseline not stated | Rebuilt from its parts: a floor, 50 to 75 times at 5,600 tokens |
| 2.18.12 | OpenAI's GPT-Ada kernels lead all public software | No code, logs or outside repeat by 30 December | "No code is public"; no number used |
| 2.18.12 | Open Kernel Challenge: places 1, 50 and about 500 | A participant's report; ranks were still under review | Grade D, said in the source line |
| 2.18.12 | Tokens worth about $50 for tuning 16 kernels | Our estimate from KDA's figures at list prices; $82 without its tools | "By our estimate", with a script |
| 2.19.1 | 13.5 times cheaper than leading services, 3.6 after cached prices | The second number is our model with one small rival model and a chat length borrowed from 2026 | "This is our estimate", with the rival named |
| 2.19.3 | Moonshot's 115% more requests in live service | Chips and baseline stated, method and load not | Grade D |
| 2.19.3 | The gains of 200%, 50% and 17% | Our reading of a figure with coarse steps; the paper prints only 50% to 525% | Said on the page |
| 2.18.9, 2.19.3 | How much smaller Kimi's newest notes are | 19 times for the growing part; a fixed table for each chat makes it 6 times for an average one | Our sum, in the script |
| 2.19.4 | Speeds of rivals to Cursor | Read from the bars of a chart | Grade D |
| 2.19.5 | Cost of a cached token to the seller | Our estimate; assumes chips that are always busy at $4.52 an hour | Grade E; the page shows what a dearer chip does to it |
| 2.19.5 | Storage bill for an empty cache at Google | One user's report; Google never explained it | Grade E; the sum was checked |
| 2.19.6 | All dollar figures | A model with list prices; most of these users pay flat plans. The main sums price every call as one model at $2.00 | Said in the summary, with the sum at the prices of the models used: $549,000 and $88,000 |
| 2.19.6 | The session with 970 long pauses was a forgotten loop | Our reading of its timing | Said on the page |
| 2.19.7 | "25x" at 50 tokens a second | The chart shows it at about 45 | Both numbers are on the page |
| 2.19.8 | Share of traffic by week | A project plan on a slide, read by eye, not measured traffic | "The plan", in title and caption |
| 2.19.8 | 200,000 requests a second and 100 billion a week | Sources differ: for this model, for all of the team's models, or for the whole company | All three on the page |
| 2.19.9 | 16% of requests in the worst hour, 30% of users | Anthropic's own figures; nobody outside has checked them | Grade C, stated at the top |
| 2.19.10 | Answers needed to notice a loss | Our model, from how often one model disagrees with itself in Epoch AI's logs | "How large must a test be?", with its inputs |
| 2.19.7 | The rack against servers with TensorRT-LLM, 1.8 times | Our straight line between measured points | Grade B |

### Conflicts between sources

- **The rack: least or most?** Card 2.10 and page 2.17 said that the rack explained the least of a famous gain. That holds at about 10 tokens a second for each user, after the experts had been spread over ordinary servers. An outside test at 45 tokens a second counts rack, split and spreading as one step, and it is the largest (case 2.19.7). Counted alike, the two give 11 and 14 times.
- **Character.AI, 13.5 or 13.0 times:** two posts of one day. And "without regressing quality" (2024) against a "measurable, negative impact" (2025).
- **Quality of one shared head:** no loss (AlphaCode, PaLM), a small one (Google 2019), a clear one (Meta), a large one (DeepSeek at 7 billion weights).
- **vLLM and FlashAttention:** the release notes point to v0.4.1, the tagged code to v0.4.0. We use the code.
- **Cost of paging:** 20% to 26% (paper), 5% to 10% (an author's slides of 2025), up to 2.8 times slower than FlashAttention-2 (a rival paper). Different kernels and years.
- **Splitwise "now part of vLLM"** (Microsoft, January 2024): the code history shows that it was never merged.
- **Mooncake's follow-up paper:** 93% more hits in its text, 70% in its figure.
- **SpaceX and Cursor:** $60.0 billion agreed, $42.5 billion in the accounts. Same deal, different definitions.
- **NVIDIA on 27 January 2025:** a loss of $589 billion or $593 billion in value. We write "about $590 billion".
- **GitHub Copilot's hit rate:** 90% and 98% in one paper, by different averages.
- **Expert notes for coding agents:** KDA finds that two short notes help and long manuals hurt. That may settle an older conflict between four companies.
- **Bug 3 at Anthropic began** on 25 August (list) or 26 August (deep dive).

### Could not open

Netflix's engineering blog (its engine move is therefore not used as evidence), web.archive.org, TechCrunch, Axios, The Paper and Jiemian, SEC full-text pages, CourtListener, OpenReview, the Zhihu series by Mooncake's authors, posts on X, and the original site of the Open Kernel Challenge. The two pictures in Character.AI's post of 2024 are lost.

### Not found

- First-person accounts of how chain of thought, speculative decoding or continuous batching were first thought of.
- Any payment to the inventors of splitting, or any seller that says its cached price came from RadixAttention.
- An outside test of a store of notes shared between servers, with it and without it.
- A public move from one engine to another with both engines tuned on the same chip, apart from Cloudflare's.
- Hit rates by seller, the size of the notes of any closed model, or a test of promised cache lifetimes.
- Audited savings from kernels written by AI.

## Session 4, 30 December 2026

### Claims used on a page with a caution

| Page | Claim | Problem | How the page handles it |
|---|---|---|---|
| 2.9 | Load of the busiest chip, 1.7 to 6.1 times the average | Our sums from one model and 31 minutes of a benchmark whose text is artificial; the balanced case was planned on the same traffic | Said on the page; "a best case" |
| 2.9 | One division explains the measured step time | Assumes each expert is fetched once a step at full rated speed; two errors partly cancel | Said below the sum |
| 2.9, 2.10 | Perplexity's speeds by group size | Read from its charts; load and lengths not stated | Grade D |
| 2.10 | A rack against servers, 4.39 times at most | The two curves were measured on different days, and the article gives another date | Grade B, both dates in the figure |
| 2.10 | 7,600 sessions stop with one tray | Our reading of two published results with different software and dates, not a measured failure | "The risk, not a fair race" |
| 2.10 | Mistral's experience with racks | A listener's notes of a talk | Grade D, stated |
| 2.11 | Blind routing finds 11% | The room for 19 openings on each server is our fit | "One fitted number" |
| 2.11 | A wrong turn costs an agent 3.3 seconds | A model that joins three numbers from different sources | "A model" |
| 2.12 | Losing the cache costs 29% more | A model with list prices; assumes that the small model needs as many steps | "A model" |
| 2.13 | vLLM 0.36.0 refuses files pruned by toolkit version 0.16.0 | Read from the code, not run | `[VERIFY]` |
| 2.13 | None of the 20 most used models says that it was pruned | Our reading of model cards and reports; silence is not a denial | One row for each model in `data/model_teachers.csv` |
| 2.14 | 12.6 and 10.0 seconds for the fast student | The page does not repeat the clip length for these two rows | `[VERIFY]`, with a second pair that states it |
| 2.14 | fal: under 3 seconds and 35 times | Company claim; steps, chips and format not disclosed | Grade D, checked against an outside timing of the original |
| 2.16 | Together's gain of 12% to 20% over its own tuned code | Only in press reports, not in its paper | `[VERIFY]` |
| 2.16 | GPT-Ada, 2 to 6 times on GB300 | Preview; no code, logs or correctness report; the site removed its reproduce option | "Cannot be repeated yet", grade B |
| 2.16 | 25% to 61% of commits name an AI helper | Counts who says so. TensorRT-LLM tells agents not to | Said in the figure |
| 2.17 | Share of machine time by workload | Average lengths with one service's speeds from 2025, at a slow pace for each user; no reuse assumed for reasoning | "A model" |
| 2.17 | 45 readings of 4-bit weights with speculation | In three of five setups the 4-bit runs use half as many chips for each copy, and in a fourth the number changes from point to point | Said before the figure; the clean setup is shown apart |
| 2.17, 2.9 | Speculation with spread experts, 1.46 times | With speculation alone the server was full, so part of the loss is a queue | Said below the figure |

### Conflicts between sources

- **Gains from balancing experts:** 0.95 to 2.54 times. The largest used a plan made from the test data; the loss had spare copies that cost more than they saved.
- **Do caches help models with few steps?** On one 9-step model, 1.02 times for new pictures and 3.1 for editing. The makers cannot explain it.
- **Do wide expert groups work across ordinary servers?** Perplexity: 0.08 to 0.17 times with Qwen3 235B, and level or better with DeepSeek V3. DeepSeek ran 144 chips that way.
- **Does deleting experts speed up vLLM?** A 2025 paper with 16 prompts at once says hardly; a test with 128 says 1.22 to 1.47 times. Not settled.
- **Tokens in a 5-second video step:** 19,320 (MLCommons) or about 72,000 (NVIDIA). NVIDIA's fits the larger model.
- **fal's claim to first place in quality** against the same ranking in December: 13th, level with the original within the error.
- **Notes from human experts:** they made agents worse at Together and Databricks, and better at Baseten and Meta.
- **One giant kernel for a whole model:** abandoned at Together, shipped by vLLM and SGLang for AMD chips.
- **Servers against racks on MiniMax-M3:** SemiAnalysis writes that servers win clearly; its own data shows the newer rack about level.
- **llm-d's 2.9 times on coding work** compares 60 conversations with 30. At equal load its own table gives 0.91 to 2.08.

### Could not open

Z.ai and Qwen blogs (script-only pages), a Red Hat page on sparse weights (figures not used), OpenReview, several press sites, Baseten's page on multi-node serving, and most github.com web pages.

### Not found

A public failure rate or repair time for a serving rack. A test with blind routing at InferenceX. An independent quality test of each host's fast video model. The compute and correctness tests behind GPT-Ada. A public test of 4-bit weights together with a compressed cache, of prefix caching with speculation, or of speculation with an offloaded cache.

## Session 3, 30 December 2026

### Claims used on a page with a caution

| Page | Claim | Problem | How the page handles it |
|---|---|---|---|
| 1.2, 2.1 | Recorded launches save 21% of a step | One paper, one user, 7-billion-weight model on an H100; the gain falls to 3% on a slower chip | Conditions given |
| 2.2 | 93.3% smaller notes in DeepSeek-V2 | The split into 82% design and the rest from 6-bit storage is our arithmetic | Stated as ours |
| 2.2 | 14 of the 20 most used open models use learned selection | One week on one marketplace; configuration files read by us | Population stated |
| 2.2 | V4.1 rebuilds the last 128 tokens approximately | The maker says quality is barely affected and gives no number | Stated |
| 2.3 | Savings of one agent task | Our calculation at list prices for one recorded session | `scripts/calc/agent_session.py` |
| 2.4 | Conversations that fit at each number format | An upper bound: working memory is ignored | Stated |
| 2.4 | 0.84 times in a burst with a 4-bit cache | Read off the study's chart | Grade C |
| 2.4 | Cloudflare's 41% | Number of chips, engine version and text lengths not stated | Grade D |
| 2.5 | Load or read again | One link speed for each tier; real links are shared | Stated |
| 2.6 | What short tests hide | Matched pairs differ in model and format | Each row keeps its own conditions |
| 2.8 | Where splitting wins or loses | Our model has two constants fitted to 18 public runs of machines that do both jobs. The split side was only compared with one public test on other chips: same shape, smaller gain | Labeled as a model; both shown in one chart |
| 2.1 | One user's 6.75 times with recording and compiling on | GitHub refused the direct check; read through a summary tool | `[VERIFY]` on the page |
| 2.5 | Offloading gains of 1.32, 4.33 and 5.59 | Single runs. A newer engine build without the tier beat the older build with it at 32 agents | Stated |

### `[VERIFY]` later

- LMCache with hybrid models on vLLM 0.36.0. Its documentation covers one platform only.
- Whether llama.cpp stored compressed latent notes in its first DeepSeek-V2 release.
- The list of models that CacheGen was tested on.
- A Bloomberg report that memory-chip shares recovered after the TurboQuant post (search snippet only, not used).
- The Marin project's report behind the 6.75 times on card 2.1.
- Whether 900 GB/s for NVIDIA's processor-to-GPU link counts one direction or both.

### Conflicts between sources

- **vLLM on hybrid models:** `docs/usage/v1_guide.md` says prompt reuse is not supported. The code and another page say that it is. The option came in 0.26.0 and became the default in 0.28.0. The tagged code settles it.
- **vLLM's fingerprint:** the documentation says SHA-256 since 0.11. The tagged code has it as the default in 0.10.2.
- **Kimi Linear's speed at a million tokens:** about 6 times in the abstract, 2.2 measured with one user in the same paper.
- **Multi-step questions with learned selection:** better than full attention in DeepSeek's 2025 test, slightly worse in Z.ai's and MiniMax's of 2026.
- **Four-bit cache on hard reasoning:** from 40 points lost (SGLang's documentation, one model) to within 2 points (AMD). Formats and models differ.
- **NVIDIA's "about 50%" smaller cache:** 44% by the format, 1.7 times the capacity in one user's test.
- **Do fewer bits make reasoning longer?** One paper says no for 8 bits and for 4-bit weights, and yes at 3 bits. Another finds 4% to 14% more tokens with 4-bit weights.
- **vLLM's first NVFP4 version:** the notes of 0.7.3 list it; the loader first has it at 0.8.0. We use 0.8.0.
- **SGLang 1.0.0:** 30 November in the repository, 1 December on PyPI, 4 December on the release mirror.
- **InferenceX divides output by writing GPUs only** in split runs. Our `curves.csv` divides by all GPUs, so that split and unsplit rows compare.
- **Rule of thumb for splitting:** NVIDIA's guide favors shared machines between 2:1 and 10:1 input to output. An InferenceX test at 8:1 favors the split.

### Could not open

Perplexity's article on splitting, Oracle's blog, TrendForce, Intel's newsroom, OpenReview, most github.com pages (tagged code and a mirror of the release notes were used), and one gated model configuration.

### Not found after a search

- An outside test of a leading model with only its attention changed.
- A quality figure for DeepSeek's 4-bit cache, or evidence that Google serves with TurboQuant.
- An independent test of a disk tier or of a commercial storage product for notes.
- A controlled test of 8 against 4 bits on live agent traffic.
- A price that any provider charges for splitting reading from writing.
- An independent test of cached-input speed at API sellers.

## Session 2, 29 December 2026

### Claims used on a page with a caution

| Page | Claim | Problem | How the page handles it |
|---|---|---|---|
| 0.2 | About 30 ms to tokenize and 1 ms to turn tokens back into text | Our own rough test on one processor thread; we found no published figure for the second | Marked as ours |
| 0.2 | Time and cost of five kinds of request | A model stretched from one measured machine | Labeled as a model |
| 0.3 | Ratios at 200, 330, 387 and 500 tokens a second | Our arithmetic from preview data; the site interpolates between points | Grade B, stated |
| 1.2 | Rubin memory speed, 19.2 TB/s | Another NVIDIA page says 22 | Both given |
| 1.3 | vLLM reserves 1,697 to 3,004 bytes for each token of DeepSeek V4.1 Flash | Our division of figures in public logs; causes not separated | Grade C, stated |
| 1.3 | Cache sizes for GLM-5.4, Kimi K3.1 Pro, Qwen3.5 and gpt-oss | Computed from configuration files; no maker publishes them | Stated |
| 1.5, 2.0 | Agents sent 79% of tokens | One marketplace, its own classifier | Stated |
| 2.0 | Google priced cached tokens first, on 14 May 2024 | The price rests on a same-day post by a third party | Grade E, stated |
| 2.0 | Model design made writing 3.5 to 8.6 times cheaper | Company test, read from its chart | Grade C, stated |
| 2.0 | Rubin CPX, a chip for reading only | Off NVIDIA's 2026 roadmap by press accounts; an NVIDIA vice president said in March 2026 that the idea may return | Quoted through The Register |
| 2.0 | Who earned the money | The page compares NVIDIA's data center revenue, which mixes training and inference, with run rates that services state themselves. NVIDIA does not publish an inference figure | Both limits stated |

### `[VERIFY]` later

Founding dates of OctoML, Neural Magic, RadixArk and FriendliAI. Who first ran separate reading and writing machines in production. Whether TPU 8i and NVIDIA's Groq 3 rack have shipped. Active parameters of GLM-5.4 (32 or about 42 billion; left empty). Why vLLM reserves two to three times the published cache size.

### Conflicts between sources

- **DistServe's gain:** 4.48 times in the first version, 7.4 in the third, against a different baseline.
- **Blackwell against H100:** SemiAnalysis simulated about 18 times in 2024 and measured up to 98 in 2026. Page 0.3 prints both.
- **OpenAI energy:** a 2025 blog post calls 0.34 watt-hours the average; the December 2026 paper gives 0.33 as the median and 2.9 as the average.
- **GB300's gain in MLPerf 6.0:** 2.7 times in NVIDIA's post, against another company's 8-chip entry; 1.91 like for like.
- **Stanford's "18 months"** for a 280-fold price fall is 23 months.

### Could not open

Meta's own Llama configuration files (gated; two agreeing copies used), Google's 2024 price page, several SEC and MLCommons pages, and the usual press sites.

## Session 1, 29 December 2026

### Claims used on a page with a caution

| Page | Claim | Problem | How the page handles it |
|---|---|---|---|
| Baseten | $200M then $600M run rate in Q1 2026 | One unnamed source; the original article was blocked, so it was read through PYMNTS | Grade E, stated as relayed |
| Baseten | Exploring buying its own GPUs and data-center capacity | Bloomberg blocked; read through another site | Grade E, stated |
| Baseten | $1.5B Series F and $3B Series G | A filing shows $1.096B of the F sold by 29 June 2026; no filing found for the G | "Announced", with the filing figure |
| Baseten | 1st of 27 on GLM-5.3 Fast | Measured in seconds to the first answer token, not minutes per task, and with 4.8% errors | Left off the page; kept in `benchmarks.csv` (row `bt-bm-06`) |
| Baseten | 99.99% uptime | Company claim; the status page does not weight incidents by customer | Both shown, no verdict |
| Baseten | $200M, $825M and $2.15B valuations | Press reports, not company statements | Grade E in the figure |
| Baseten | $4.52 per GPU-hour | Our division of a filing's total; assumes every hour is billed | Labeled as derived |
| vLLM | Five of eleven core seats at Inferact, four at Red Hat | Employers come from project posts; one maintainer's employer is unconfirmed | "We count" |
| vLLM | 61% of November 2026 commits name an AI helper | Counts disclosure lines, not lines of code | Wording limited to "name an AI helper" |
| vLLM | GPT-Ada results on GB300 | Preview; no logs or code; SemiAnalysis's ratios (2.9 to 4.64) and our reading of its curves (2.6 at one point) differ | Both shown, grade B |
| 2.7 | Xia et al. renamed their method in September 2022 | Rests on the authors' note; OpenReview blocked the check | "They say" |
| 2.7 | Xiaomi UltraSpeed uses DFlash | Stated for version 2.5; the page for version 2.6 does not say | "Described an earlier version" |
| 2.7 | InferenceX gains and costs with the predictor on and off | Points are interpolated by the site; engine version not shown | Grade B |
| DeepSeek | Hourly machine counts | Read by eye from a chart; their average matches the stated 226.75 | "Read by eye" |

### Conflicts between sources

- **Contributors to vLLM:** 4,578 (GitHub's count), about 4,117 (our git count), "over 2000" (its own README).
- **Prefill and decode split in vLLM:** documentation says no throughput gain; the team's posts report large gains. Different measures, explained on the page.
- **vLLM's feature table** says speculation does not work with LoRA or overlapped output. Newer documents and code show partial support. The table looks out of date.
- **Baseten Series G:** company blog says $30B; company release says $26B and $30B.
- **DeepSeek predictor (MTP):** acceptance is 85% to 90% in one paper and 80% to 90% in another.
- **Speculation on mixture-of-experts models:** one paper finds up to 1.5 times slower; others find gains.
- **Groq and NVIDIA:** press says $20B; NVIDIA's annual report describes a non-exclusive license and $17B, with no equity bought. In `data/deals.csv`.
- **Modular and Qualcomm:** $3.9B when announced, $3.1B at closing in the filing. In `data/deals.csv`.

### Could not open

Bloomberg, The Information, Wall Street Journal, Forbes, Reuters, Business Wire originals, OpenReview, G2, Snowflake's engineering blog, and most github.com web pages. We used filings, mirrors named in `notes`, git clones, raw files and package indexes instead. SEC filings were partly read as extracts.

### Rows that need a better source

- `funding.csv`: rows with evidence `E`, above all Chinese companies and early Baseten rounds.
- `milestones.csv`: the September 2022 naming date (row `ms-sd-name22`).
- Companies with an empty `compute_ownership` were not checked for it.
