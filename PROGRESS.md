# Progress

**Last session:** 10 (31 December 2026) · **State:** all parts are written, with a Chinese reference translation · **Data refreshed:** 31 December 2026

## Exact next step

**Merge the pull request with the Chinese translation into `main`.** The ten sessions of the build are merged. After that the repo needs a monthly refresh: use the prompt in Appendix A of `BUILD_SPEC_inference.md`, start with "What ages first" below, then with the 51 signposts in `data/calc/signposts.csv`. At the end of a refresh run `make zh-status` and bring the Chinese pages that it lists up to date (see "The Chinese translation" below).

## Session log

| Session | Scope | Status |
|---|---|---|
| **1** | Foundation and four sample pages | Done; approved by the owner on 29 December 2026 |
| **2** | Feedback; Parts 0 and 1; audit; 2.0 history | Done |
| **3** | Cards 2.1 to 2.6, and 2.8 | Done; merged on 30 December 2026 |
| **4** | Cards 2.9 to 2.16, and 2.17 | Done; merged on 30 December 2026 |
| **5** | Breakthrough stories; remaining 2.19 cases; review Part 2 | Done; merged on 30 December 2026 |
| **6** | 3.0; 3.2 to 3.7; 3.17 tiny engine | Done; merged on 30 December 2026 |
| **7** | 3.8 to 3.16; 3.18; 3.19; review Part 3 | Done; merged on 30 December 2026 |
| **8** | Company database; 4.0; 4.1; first eight deep dives | Done; merged on 31 December 2026 |
| **9** | Remaining deep dives; 4.4 to 4.9; review Part 4 | Done; merged on 31 December 2026 |
| **10** | Parts 5 and 6; reference; fast path; fresh-reader test; refresh; final checks | Done; merged on 31 December 2026 |
| **Extra** | Simplified Chinese translation in `zh-CN/`, for reference only, asked for by the owner | Done; pull request to merge |

## Pages against target

Words are visible prose and tables, without code, captions or the Sources list (`scripts/checks/common.py`).

| Page | Words | Target | Pictures | Minimum |
|---|---|---|---|---|
| 0.1 One-page map | 1,491 | 1,500 | 4 | 4 |
| 0.2 Life of one request | 1,628 | 2,000 | 4 | 4 |
| 0.3 Reading a performance claim | 1,776 | 2,000 | 5 | 4 |
| 1.1 Prefill and decode | 1,653 | 1,900 | 5 | 4 |
| 1.2 Roofline | 1,648 | 1,900 | 4 | 4 |
| 1.3 KV cache | 1,562 | 1,900 | 6 | 4 |
| 1.4 Batching | 1,507 | 1,900 | 5 | 4 |
| 1.5 Workloads | 1,572 | 1,900 | 5 | 4 |
| 2.0 History | 4,445 | 4,500 | 8 | 8 |
| 2.1 Kernels and compilers | 2,669 | 2,800 | 11 | 8 |
| 2.2 Efficient attention | 2,489 | 2,800 | 12 | 8 |
| 2.3 Prefix caching | 2,694 | 2,800 | 10 | 8 |
| 2.4 KV cache compression | 2,508 | 2,800 | 12 | 8 |
| 2.5 KV cache offloading | 2,750 | 2,800 | 9 | 8 |
| 2.6 Quantization | 2,542 | 2,800 | 12 | 8 |
| 2.7 Speculative decoding | 2,715 | 2,800 | 13 | 8 |
| 2.8 Splitting prefill from decode | 2,937 | 2,800 | 10 | 8 |
| 2.9 Serving expert models | 2,634 | 2,800 | 12 | 8 |
| 2.10 Parallelism and racks | 2,679 | 2,800 | 13 | 8 |
| 2.11 Scheduling and cache-aware routing | 2,718 | 2,800 | 11 | 8 |
| 2.12 Model routing and cascades | 2,596 | 2,800 | 12 | 8 |
| 2.13 Pruning and distillation | 2,604 | 2,800 | 13 | 8 |
| 2.14 Pictures, video and voice | 2,767 | 2,800 | 12 | 8 |
| 2.15 Structured output and agents | 2,718 | 2,800 | 11 | 8 |
| 2.16 AI-written inference code | 3,079 | 2,800 | 12 | 8 |
| 2.17 How techniques combine | 2,934 | 3,000 | 6 | 6 |
| 2.18.1 Shrinking attention memory | 1,136 | 1,200 | 5 | 5 |
| 2.18.2 Continuous batching | 1,086 | 1,200 | 6 | 5 |
| 2.18.3 FlashAttention | 1,110 | 1,200 | 6 | 5 |
| 2.18.4 PagedAttention and vLLM | 1,098 | 1,200 | 5 | 5 |
| 2.18.5 Speculative decoding | 1,034 | 1,200 | 5 | 5 |
| 2.18.6 Low-precision inference | 997 | 1,200 | 6 | 5 |
| 2.18.7 RadixAttention and cached prices | 1,052 | 1,200 | 5 | 5 |
| 2.18.8 Splitting prefill from decode | 1,046 | 1,200 | 5 | 5 |
| 2.18.9 The cache as the center | 1,125 | 1,200 | 5 | 5 |
| 2.18.10 Giant expert models on a rack | 1,107 | 1,200 | 6 | 5 |
| 2.18.11 Reasoning models and agents | 1,129 | 1,200 | 6 | 5 |
| 2.18.12 AI-written inference code | 1,167 | 1,200 | 6 | 5 |
| 2.19.1 Character.AI | 1,395 | 1,500 | 5 | 5 |
| 2.19.2 DeepSeek case study | 1,502 | 1,500 | 8 | 5 |
| 2.19.3 Moonshot and Mooncake | 1,579 | 1,500 | 6 | 5 |
| 2.19.4 Cursor and Fireworks | 1,381 | 1,500 | 5 | 5 |
| 2.19.5 Prompt caching prices | 1,397 | 1,500 | 5 | 5 |
| 2.19.6 Coding-agent traffic | 1,457 | 1,500 | 6 | 5 |
| 2.19.7 vLLM and SGLang on a rack | 1,535 | 1,500 | 6 | 5 |
| 2.19.8 Moving to another engine | 1,466 | 1,500 | 5 | 5 |
| 2.19.9 When optimization goes wrong | 1,584 | 1,500 | 6 | 5 |
| 2.19.10 Same model, different answers | 1,446 | 1,500 | 6 | 5 |
| 3.0 History of the engines | 3,874 | 4,000 | 10 | 8 |
| 3.1 vLLM | 3,015 | 3,000 | 14 | 8 |
| 3.2 SGLang | 2,909 | 3,000 | 11 | 8 |
| 3.3 TensorRT-LLM | 3,059 | 3,000 | 10 | 8 |
| 3.4 NVIDIA Dynamo | 3,049 | 3,000 | 10 | 8 |
| 3.5 llm-d and Kubernetes | 2,768 | 3,000 | 10 | 8 |
| 3.6 The cache layer | 2,818 | 3,000 | 9 | 8 |
| 3.7 llama.cpp and the local stack | 2,651 | 3,000 | 11 | 8 |
| 3.8 Compilers | 2,008 | 2,000 | 5 | 5 |
| 3.9 Kernels and kernel languages | 1,971 | 2,000 | 5 | 5 |
| 3.10 Optimization toolkits | 1,903 | 2,000 | 6 | 5 |
| 3.11 Orchestration and routing | 1,914 | 2,000 | 5 | 5 |
| 3.12 Structured output and agent runtimes | 1,895 | 2,000 | 6 | 5 |
| 3.13 Media frameworks | 1,725 | 2,000 | 6 | 5 |
| 3.14 One framework, many chips | 1,877 | 2,000 | 5 | 5 |
| 3.15 Framework comparison | 2,087 | 2,000 | 5 | 4 |
| 3.16 Measuring performance | 1,799 | 2,000 | 6 | 4 |
| 3.17 The tiny engine | 2,359 | 3,000 | 6 | 4 |
| 3.18 Hardware | 3,876 | 4,000 | 7 | 6 |
| 3.19.1 vLLM's redesign | 1,451 | 1,500 | 5 | 5 |
| 3.19.2 SGLang's language | 1,306 | 1,500 | 5 | 5 |
| 3.19.3 The end of TGI | 1,374 | 1,500 | 5 | 5 |
| 3.19.4 NVIDIA opens its software | 1,409 | 1,500 | 5 | 5 |
| 3.19.5 A new model on release day | 1,295 | 1,500 | 6 | 5 |
| 3.19.6 AMD's software gap | 1,716 | 1,500 | 6 | 5 |
| 4.0 How the industry formed | 4,313 | 4,000 | 10 | 8 |
| 4.1 Market map and twelve briefs | 7,140 | 6,000 | 11 | 8 |
| 4.2 The database | 589 |  | 4 | 4 |
| 4.3.1 Baseten | 2,299 | 1,800 | 8 | 5 |
| 4.3.2 Fireworks AI | 2,271 | 1,800 | 10 | 5 |
| 4.3.3 Together AI | 2,125 | 1,800 | 9 | 5 |
| 4.3.4 Modal | 2,032 | 1,800 | 10 | 5 |
| 4.3.5 fal | 2,012 | 1,800 | 9 | 5 |
| 4.3.6 DeepInfra | 2,123 | 1,800 | 10 | 5 |
| 4.3.7 Inferact | 1,964 | 1,800 | 8 | 5 |
| 4.3.8 RadixArk | 1,787 | 1,800 | 8 | 5 |
| 4.3.9 Tensormesh | 1,864 | 1,800 | 8 | 5 |
| 4.3.10 Modular | 2,212 | 1,800 | 7 | 5 |
| 4.3.11 Gimlet Labs | 1,690 | 1,800 | 7 | 5 |
| 4.3.12 Anyscale (Ray) | 2,135 | 1,800 | 7 | 5 |
| 4.3.13 Red Hat inference (Neural Magic, llm-d) | 1,798 | 1,800 | 9 | 5 |
| 4.3.14 NVIDIA's inference software business | 2,256 | 1,800 | 7 | 5 |
| 4.3.15 SiliconFlow | 2,300 | 1,800 | 9 | 5 |
| 4.3.16 OpenRouter (the wild card) | 2,300 | 1,800 | 8 | 5 |
| 4.4 Thirty-five short profiles | 1,700 | 600 | 4 | 4 |
| 4.4.1 Chip makers judged by their software | 2,125 | 2,400 | 9 | 5 |
| 4.4.2 Large clouds and GPU clouds | 2,214 | 1,800 | 7 | 5 |
| 4.4.3 Token sellers and platforms | 1,744 | 1,800 | 6 | 5 |
| 4.4.4 Agents, gateways and local programs | 1,623 | 1,500 | 5 | 5 |
| 4.4.5 Pictures, video and voice | 1,460 | 1,500 | 5 | 5 |
| 4.4.6 Smaller models, faster kernels, shelves for notes | 1,557 | 1,500 | 5 | 5 |
| 4.5.1 Baseten, Fireworks and Together | 1,259 | 900 | 4 | 4 |
| 4.5.2 Modal and other serverless platforms | 1,101 | 900 | 4 | 4 |
| 4.5.3 vLLM with Inferact, and SGLang with RadixArk | 1,027 | 900 | 4 | 4 |
| 4.5.4 Private engines against open-source engines | 1,299 | 900 | 4 | 4 |
| 4.5.5 fal and other media-inference providers | 1,140 | 900 | 4 | 4 |
| 4.6.1 How inference clouds reached very high valuations | 1,295 | 900 | 6 | 5 |
| 4.6.2 Turning an open-source engine into a company | 1,042 | 900 | 5 | 5 |
| 4.6.3 The compiler startups | 1,269 | 900 | 5 | 5 |
| 4.6.4 Why chip makers buy inference software companies | 923 | 900 | 5 | 5 |
| 4.6.5 A price war | 1,399 | 900 | 5 | 5 |
| 4.6.6 One customer moved in-house, one moved out | 1,143 | 900 | 5 | 5 |
| 4.6.7 A lost lead | 958 | 900 | 5 | 5 |
| 4.7 In-house teams | 1,628 | 2,000 | 4 | 4 |
| 4.8 Deals | 1,838 | 2,000 | 6 | 4 |
| 4.9 People and origins | 1,433 | 1,500 | 7 | 4 |
| 5.1 Cost per token from first principles | 1,765 | 1,300 | 5 | 4 |
| 5.2 Prices over time | 2,271 | 1,300 | 7 | 4 |
| 5.3 Where the margin goes | 1,880 | 1,300 | 5 | 4 |
| 5.4 Business models | 1,510 | 1,300 | 4 | 4 |
| 5.5 Demand | 1,900 | 1,300 | 5 | 4 |
| 5.6 Build, rent or buy an API | 2,182 | 1,300 | 4 | 4 |
| 6.1 Which layer captures value? | 2,313 | 1,400 | 5 | 4 |
| 6.2 What AI-written optimization changes | 2,554 | 1,400 | 5 | 4 |
| 6.3 Scenarios to 2030 | 2,487 | 1,400 | 5 | 4 |
| 6.4 One hundred diligence questions | 2,532 | 1,400 | 4 | 4 |
| 6.5 The nine answers on one page | 2,128 | 1,400 | 4 | 4 |
| R.1 Glossary | 6,199 |  | 1 | 1 |
| R.2 Sixty key papers | 3,137 |  | 1 | 1 |
| R.3 Master timeline | 2,001 |  | 1 | 1 |
| R.4 Conversation guide | 1,456 |  | 2 | 1 |
| R.5 Fast path | 784 |  | 1 | 1 |
| R.6 Flashcards | 5,602 |  | 1 | 1 |

Most pages of Parts 0 to 3 run a tenth to a fifth below their targets. The company pages of Sessions 8 and 9 run up to a quarter above them, because the reviews added tests and conditions. 4.7 to 4.9 stay below the target. The pages of Part 5 are about as long as planned, those of Part 6 a little longer.

Also done: 14 offline pages of 14 and the offline company database, 24 animations of 24, and 10 labs, two more than planned.

## Independent reviews

**Session 10, Parts 5 and 6 and the reference pages.** Seven reviewers who had not seen the drafting notes worked on 31 December 2026: five on the pages, one as a fresh reader who answered the nine questions from the repo alone, and one on the refreshed facts and the counts. They reported 243 material and 135 minor points, some of them more than once. The fresh reader answered six of the nine questions well and three in part. The largest changes:

- **5.3, one dollar:** the pieces had added up to $1.11, because interest was counted on top. They now add up, and the script stops if they do not.
- **6.2, machine-written code:** the page had said that no outsider had repeated a result. The organizers of a contest had rerun one, at 4.42 times standard SGLang.
- **6.5, combining techniques:** "most pairs overlap" was wrong. Of 35 pairs with evidence six do.
- **Ties of Anthropic:** several were missing, among them the shares that all three makers of memory bought in 2026.
- **Glossary and reading routes:** a table of chip names, a mark for the usual gain of each technique, and reading times by one rule.

**The corrections were checked again.** Six fresh checkers judged them 277 times: 186 were right, 54 incomplete, and 37 had brought in a new error. They found 38 further material points. All were corrected, each at its source. The largest:

- **5.6, buy or run:** people who look after machines are needed with a contract as well, so own chips look better than before, from about 340 million calls of an agent a month. The daily peak decides that result, and the page had not said so.
- **5.2, prices:** a name error had hidden two rises, and the list of dearer models followed no rule. There is now a rule and a table of 117 pairs. It shows a turn: until August 2026 most new models with a new price opened dearer, since September cheaper.
- **5.5, demand:** two sentences had given Ramp words that it did not say.
- **6.1:** the grid of three tests now follows its own rule.

**A last check.** Three fresh readers read only the 519 lines changed after that. They found 18 material and 60 minor points, all corrected. The largest:

- **5.2:** seven new models were missing from the table, among them Google's Gemini Hydrogen and two of Alibaba's. The count is now 28 dearer and 20 cheaper in 2026. The turn in September holds.
- **5.3:** a title had said that landlords keep the least, while the bars showed Anthropic below them. And the cents of NVIDIA in the old and in the newest rack had followed two rules.
- **5.4:** the row on flat monthly prices had left out that Anthropic took other firms' agent tools out of its subscriptions in April 2026.
- **6.2:** agents fall short on one set of new instructions of Arm's chips and lead on another. The page had told only the first.

Nobody has checked these last corrections.

**Session 9, the new pages and Part 4 as a whole.** Six reviewers who had not seen the drafting notes worked on 31 December 2026: one on the seven deep dives, one on the short profiles, one on the comparisons, one on the business cases, one on in-house teams, deals and people, and one on Part 4 as one book. They reported 257 material and 206 minor points, some of them more than once. The largest changes:

- **Verdicts:** OpenRouter was the only firm called durable. One rival gave up, but another keeps growing, so it is temporary now. No firm of the sixteen has a durable lead. All scores stand side by side in Figure 11 of page 4.1.
- **Short profiles:** each had told the test that suited it. One table now shows the same tests for all thirteen sellers of tokens, also the half that Groq, Nebius and Novita missed.
- **Security:** 19 of the 35 firms had a case in 2026, not 13. Each has a link in `data/calc/short_profiles.csv`.
- **SiliconFlow:** a customer had been quoted the wrong way round.
- **NVIDIA:** it is or was a shareholder of eight of the sixteen firms. The page says so now.
- **4.8, deals:** purchases, licenses with hiring, and hires without a license are counted apart, only completed purchases count, and a dead site counts as an end. 32 of 74 products are still on offer. Where only people were hired, all six services ended.
- **4.5.4, private engines:** in the neutral test the closed engine ran on the writing chips only, and part of the comparison had rested on a straight line between two runs. It now uses the benchmark's own calculator between speeds at which both sides were tested, and finds the two level at normal speeds.
- **4.6.5, price war:** one hour of a newer chip earns twelve times as much as one of an older chip, not sixteen. The first sum had priced the two with different texts.

**The corrections were checked again.** Four fresh checkers judged them 285 times (some points touch the pages of two checkers): 219 were right, 44 incomplete, 21 had brought a new error, and one had rightly been refused. They found 28 new material points. All were corrected, each at its source.

**A last check.** Two fresh readers read only the 299 lines changed after that. They found 14 material and 46 minor points. The largest: at equal speed the closed engine TileRT is level with SGLang at normal speeds, not ahead; a general hole in Linux had counted against one firm and not against another; two large clouds had been charged with fewer holes than the public database lists; and a rule for the list of deals did not fit its members. All were corrected at the source. Nobody has checked these last corrections.

**Session 8, the new pages and Part 4 as a whole.** Five reviewers who had not seen the drafting notes worked on 30 and 31 December 2026. They reported 209 material points, some of them more than once: 37 on 4.0 and 4.2, 55 on 4.1, 41 on Fireworks, Together, Modal and fal, 39 on DeepInfra, Inferact, RadixArk and Tensormesh, and 37 on Part 4 as one book, with Baseten. The largest changes:

- **Scores:** like evidence had received different scores. There is now one table for all nine companies, and the rule says what counts. Inferact, Tensormesh, RadixArk and fal lost points, DeepInfra gained two.
- **Outside tests:** each page had shown the test that suited it. The five token sellers now print the same tests.
- **4.0, founding years:** 41 of 172 were missing. They were looked up, and 2023 became by far the largest class. Money raised in 2026 is $13.6 billion, without targets that were only named.
- **4.0, first products:** four of the five richest hosts replaced theirs, not all five.
- **4.1, margins:** the loss of SiliconFlow is on tokens *and* reserved chips. 18 margins in five groups replace nine.
- **Inferact:** a word in its contract had been misread as "the engine comes as a binary". It was neither first nor alone with a new model.
- **RadixArk:** the 18 people on SGLang's list are not all who may merge, and there are no votes.
- **Tensormesh:** its "customer case" is a test with a partner, and 1.10 times is the ceiling of that test.

**A second check of the fixes.** Four fresh checkers read all 209 corrections on a frozen copy. 165 were right, 33 were incomplete, ten had brought a new error, and one finding had rightly been refused. They also found about sixty open or new material points, some of them twice. All were corrected, each checked at its source first. The largest: fal's places in the neutral test mostly measure its partners; Together's claimed lead for one user had been about 3 times in 2024, not 4; Fireworks had three bad runs in one test, not one; Inferact's founders did not all write the first engine; and the market map put large firms into years in which they did not have this business.

**A last check of that round.** One more fresh checker read only the 215 lines that this second round of corrections had changed. 176 were right. It reported 26 findings, six of them material: the site gives no time for the maker's own offers of one video model, so fal had been compared with itself; a table head promised more sellers than its numbers cover; two comparisons did not have the same basis; a share divided two dates; and a tie of Baseten to the tester was missing. All 26 were corrected, each checked at its source first. Nobody has checked these last corrections.

**Session 7, the new pages and Part 3 as a whole.** Four reviewers who had not seen the drafting notes worked on 30 December 2026. They reported 119 material errors: 35 on 3.8 to 3.11, 23 on 3.12 to 3.16, 33 on the six cases, and 28 on 3.18 and on contradictions inside Part 3. All were addressed in the same session, with most of the smaller ones. The largest changes:

- **3.18 and card 2.8, the mixed pair:** its rivals had been read at "this speed or faster", so each side ran at another speed. At equal speed the pair does 3.2 and 1.8 times the work of its readers alone, not 4.2 and 2.1, and 0.47 and 0.23 of a rack of GPUs, not 0.62 and 0.43.
- **3.15:** "vLLM and SGLang differ by 1.2 times" mixed two groups. On one server the typical gap is 1.5.
- **3.12:** "tools take 60% of the wait" holds for the sum of all hours. In a typical request the model takes about 29 of 38 seconds.
- **3.14:** the page explained Trainium3's two results by its price. The reason is that its rival had new runs with a newer model.
- **3.19.6:** the case showed only the model on which AMD caught up fastest. It now follows fourteen cases, and its repair figure compares equal numbers of chips.
- **3.19.5:** one release date came from a tag that had been moved. All dates now come from the package index.
- **3.8:** "three engines gave up their compilers" was too strong. vLLM still uses its own for older model types.

**A second check of the fixes.** Three fresh reviewers then checked all 119 corrections on a frozen copy. 101 were right, five were incomplete and 13 had brought a new error. They also reported 31 new material problems and 53 small ones, many of them inside the corrected sentences. All 31 and nearly all of the small ones were corrected, each checked at its source first. The largest:

- **3.14 and 3.18:** the rival's runs had been picked without a reason, and better public runs were missing. Both pages now take the best published run of each rival from the benchmark's own calculator. The TPU's lead over NVIDIA's rack turned into a deficit for each chip.
- **3.10:** SGLang had been left out of a test in which tuning made it a third slower.
- **3.8:** a post by Together AI had been used against its own conclusion.
- **3.19.6:** three models had been left out without a word. One of them, tested fourteen times, is now in the pictures.
- **3.19.5:** a stable vLLM came after 16 days in the middle and not after 18, and all days are now counted in UTC.

One small claim was not used, because we could not confirm it. Nobody has checked this last round.

**Session 6, the new pages.** Three reviewers who had not seen the drafting notes checked the eight pages on 30 December 2026. They reported 73 material errors: 24 on 3.0 and 3.17, 24 on 3.2, 3.3 and 3.6, and 25 on 3.4, 3.5 and 3.7. All were addressed in the same session, with most of the smaller ones. The largest changes:

- **3.17, the engine itself:** it let newcomers in without counting the pages promised to others. "Ten at once" was an artifact; it is eight. The gain of pages also depended on one generous guess, which the page now shows.
- **3.3, the core idea:** most of NVIDIA's closed programs are *not* chosen by timing them. 7,624 of 9,330 are for attention and follow written rules.
- **3.6, evidence:** only the one test with drives that LMCache wins had been shown. In two others vLLM's own offloading wins.
- **3.4, evidence:** three of four tests without a split had been left out, and the reason given for the planner's weak result was not the one in the paper.
- **3.2:** ratios now come from the benchmark's own curves, and all 31 pairs are shown, not eleven.
- **3.5:** a wrong sum in the example with points, IBM's benchmark run described as if nothing real ran there, and what happens when the router stops.
- **3.0:** "the unit of work became smaller in every era" was false for the last two, and vLLM's lead is a lead among engines for data centers.
- **Claude's part** in the main agent tests was not named on three pages.

**A second check of the fixes.** Two fresh reviewers then checked all 73 corrections. 60 were right, four were incomplete and nine had brought a new error. That is a worse rate than in Session 5. They also found 15 new material problems and 27 small ones, most of them inside the corrected sentences. All 15 and nearly all of the small ones were corrected before the merge, each checked at its source first. The largest: page 3.0 had printed five of 18 benchmark series, page 3.6 had left out the test that LMCache loses most clearly, page 3.4 had called a test with two NVIDIA authors independent, and page 3.17 gave a wrong reason for a result. While correcting, we found that a series compared by its first and last day can rest on one bad day; page 3.0 now gives both ways of counting. Nobody has checked this last round.

**Session 5, the new pages.** Three reviewers who had not seen the drafting notes checked the 21 pages on 30 December 2026, seven each. They reported 110 material errors: 29 on stories 1 to 7, 38 on stories 8 to 12 with cases 3 and 8, and 43 on the other cases. All were addressed in the same session. The largest changes:

- **2.19.6:** every call had been priced as one cheaper model, without saying so. At the prices of the models used, the cache saves 6.2 times, not 8.5, and cached text is still the largest part of the bill.
- **2.19.7:** "the answer changes with the speed" compared two ladders with different steps. Counted alike, SGLang's path and the outside test nearly agree (11 and 14 times).
- **2.19.8:** a project plan had been shown as measured traffic.
- **2.19.3:** the "sober" 75% had the same flaw that the page criticized in the 498%.
- **2.19.10:** the famous chart rests on 32 runs for each seller, not one.
- **2.18.11:** two numbers from two different models had been called "the same model".
- **2.18.2 and 2.18.5:** a wrong cause for the rival's weak result, and the better half of a table shown as the whole.
- **2.18.1:** most of the hundredfold shrinking does not come from the two ideas in the story, but from storing notes in fewer layers.

**A second check of the fixes.** A fourth reviewer then checked all 110. Of these, 99 were right, nine were incomplete and two had brought a new error. It also found three problems elsewhere, two of them in the README. All of these were corrected. Nobody has checked this last round.

**Session 5, Part 2 as a whole.** Two more reviewers read the pages from Sessions 2 to 4 again. One checked whether the 62 fixes of Session 4 were right: 53 were, five were partly right, three had brought a new error, and one had not been made. The other read Part 2 as one book and found 28 contradictions and errors between pages. All were corrected in this session.

**Session 4.** Three reviewers who had not seen the drafting notes checked the nine pages on 30 December 2026, three pages each. They reported 62 material errors: 20 on 2.9, 2.10 and 2.17, 19 on 2.11, 2.12 and 2.15, and 23 on 2.13, 2.14 and 2.16. All were fixed in the same session, with most of the smaller ones. The largest changes:

- **2.17, equal chips:** in most of the test setups the 4-bit runs used groups half as wide. The page had compared them as equals. It now says so, and shows the one clean setup apart.
- **2.17, coding agents:** the first version said that faster writing hardly helps an agent (4%). It rested on an unusually short answer. With average lengths and 97% of the text cached, faster writing saves 17%.
- **2.15, the Kimi K2 case:** the page blamed vLLM. Two of the three fixes were in Moonshot's own files, and the rest was the model's own mistake.
- **2.12:** a quote from LangChain was used against its meaning, and "learned routers rarely beat dull rules" had no support. Both are gone.
- **2.11:** a gain of 2.08 times was the best of ten loads. The middle is 1.33.
- **2.13:** teachers are common mostly because they merge skills, not because they shrink models. The count is now published in `data/model_teachers.csv`.
- **2.14:** "reusing steps does not help models with few steps" has an exception of 3.1 times, which is now shown.
- **2.16:** the ranking of coding agents, the meaning of "39.5% broken", and Anthropic's own part in the story were incomplete.

The author and the automatic checks verified the fixes. No second reviewer did.

**Session 3.** Two reviewers who had not seen the drafting notes checked the seven cards, the two simulators and their labs on 30 December 2026. One took 2.1 to 2.4, the other 2.5, 2.6 and 2.8. They reported 39 material errors, one of which the author had already found. All were fixed in the same session. The largest changes:

- **2.8, the model behind the simulator:** a start-up delay was charged as work to the split fleet and not to the mixed one, so splitting looked worse than it is. Public runs show that it is a delay. The corrected model gains 16% to 25% for a large fleet, not up to 17%, and has the same shape as a public test that it was not fitted to.
- **2.8, evidence:** results from Meta's simulator were described as measured. One university test and NVIDIA's agent recipes were shown only where the split lost. Both sides are now on the page.
- **2.6:** "4 bits help reading only on chips with 4-bit units" was wrong for one of the two formats.
- **2.5:** total tokens were called output, and one grade A became B.
- **2.4:** the claim that compression never speeds up a user was wrong for 8 bits and long texts. The weak spots of 4-bit formats were understated.
- **2.2:** the speed at which rivals copy a design was understated: about a year, not months.
- **2.1:** a grade, a sandbox setting and one motive were wrong.

The author and the automatic checks verified the fixes. No second reviewer did.

**Session 2.** Two reviewers who had not seen the drafting notes checked the new pages on 29 December 2026: one took Parts 0 and 1 with the offline pages and labs, the other page 2.0 and a random sample of the audit. They reported 25 material errors. All were fixed in the same session. The largest changes:

- **0.3:** the "3 times and 81 times" example compared the new rack only with the headline's own software. Against the best public software on the old rack, the ratios at the two fastest speeds are 14.5 and 21, not 59 and 81. The page now shows both.
- **0.2 and its explorer:** reading a long uncached prompt was priced as if many users could share it. The step now costs about seven times more without the cache, not one and a half.
- **1.1:** a fixed start-up time was missing, so short prompts looked too cheap. Code completion spends about half its time reading, not a fifth.
- **2.0:** the claim that software ideas spread in months and model ideas in years was withdrawn. Four of its six data points broke the chart's own rule. The new chart has ten ideas and no such rule.
- **2.0:** "money followed whoever ran the service" was withdrawn, because our own deal data contradicts it.
- **Audit:** none of 64 rechecked corrections was wrong; five were unfair to the older page and were fixed or removed.

The author and the automatic checks verified the fixes. No second reviewer did.

**Session 1.** Two reviewers who had not seen the drafting notes checked the four pages on 29 December 2026: one took 2.7 and vLLM, the other DeepSeek and Baseten. Their material findings were fixed in the same session. The largest changes:

- **2.7:** the worked example now uses the paper's own draft cost, and the cost section compares like with like.
- **vLLM:** the scheduler animation follows the engine's real rule for reusing freed memory blocks.
- **DeepSeek:** the machine-count match is described as a consistency check, not proof.
- **Baseten:** the rank chart no longer mixes two measures, money is described as announced, and access to capital scores 3 instead of 4.

The fixes themselves were checked by the author and by `make check`, not by a second reviewer.

## Data files

| File | Rows | Final target | Note |
|---|---|---|---|
| companies.csv | 278 | 140 | Target passed. 92% software or services. 92 no longer stand alone, five more have agreed to a sale; `calc/company_life.csv` has the kind of each firm and the source of its founding year |
| funding.csv | 381 | 200 | Target passed. Some rows are parts of others; `notes` says "do not sum" |
| revenue.csv | 204 | 40 | Target passed. 101 are run rates, 69 are recognized revenue |
| deals.csv | 186 | 50 | Target passed |
| benchmarks.csv | 1,981 | 200 | Target passed |
| milestones.csv | 1,478 | 120 | Target passed. 1,310 of them stand on the timeline page |
| curves.csv | 1,008 | | Measured speed-against-throughput points, mostly InferenceX. Output is divided by all GPUs, also in split runs |
| workloads.csv | 268 | | Traffic shapes with population and period |
| models.csv | 11 | | Configurations and cache sizes of open models |
| attention_designs.csv, attention_quality.csv | 23, 34 | | New. Attention design of the most used open models; matched quality tests |
| precision_labels.csv | 12 | | New. What providers say about the number format they serve |
| technique_pairs.csv | 35 | | New. Every pair of techniques with public evidence, for page 2.17 |
| media_prices.csv | 201 | | Price and wait of picture, video and voice services |
| model_teachers.csv | 20 | | New. What the makers of the most used open models say about teachers and pruning |
| hardware_generations.csv | 27 | 20 | One chip for each row, dense figures |
| frameworks.csv | 113 | 40 | One pinned commit for each |
| framework_features.csv | 490 | 250 | Target passed. All sixteen techniques for the four main engines, and others where relevant |
| prices.csv, gpu_prices.csv | 454, 208 | 200 | Target passed |
| techniques.csv, case_studies.csv | 16, 40 | 16, 38 | Target passed |
| seller_quality.csv | 111 | | New. Epoch AI's test of one model at many sellers, counted again from the raw logs |
| native_formats.csv | 20 | | New. Number format in which the most used open models are published |
| citations.csv | 8 | | New. How often the 2018 paper on guessing ahead was cited, by year |
| audit_pages.csv, audit_findings.csv | 147, 445 | | Source of the audit page |
| glossary.csv, key_papers.csv, master_timeline.csv | 390, 60, 94 | 300, 60 | New. Sources of the reference pages |
| diligence.csv, fast_path.csv, flashcards.csv | 100, 25, 200 | 100, 200 | New. Questions of page 6.4, reading routes, cards |
| visuals.csv | 887 | 480 | Target passed. Every one viewed in its final form |

## Definition of done

The list of section 9 of the build spec, item by item, on 31 December 2026.

| Item | State |
|---|---|
| Nine questions answered, with confidence levels | Yes, on [page 6.5](docs/part-6-synthesis/6.5-nine-answers.md): four high, five medium |
| Part 2: history, 16 cards, 12 stories, 10 cases | Yes, 40 pages |
| Part 3: history, 7 deep dives, 7 layer chapters, comparison, benchmarking, hardware, 6 cases | Yes, 25 pages with the tiny engine |
| The tiny engine runs on a laptop processor and its tests pass | Yes, `labs/tiny-engine`, `tests/test_tiny_engine.py` |
| Every framework page names its version, every code link opens at that version | Yes. `make links` checks the pin. The reviews opened the links and lines |
| At least 90% of the words of Parts 2 to 4 about software | Yes. The one page whose subject is chips, 3.18, holds 2% of the words |
| Part 4: history, 12 briefs, 16 deep dives, 35 profiles, 5 comparisons, 7 cases, 140 companies | Yes, 41 pages and 278 companies |
| Every historical date and "first" traced to a primary source | Mostly. Every date has a link; some rest on the press (grade E), and "first" stands with "that we found" where the search was ours |
| Every case study recalculated, with undisclosed facts listed | Yes, all 40 rows of `data/case_studies.csv`; the sums are in `scripts/calc/` |
| Every performance claim with conditions and a grade | Yes, as far as the sources give conditions; gaps are marked "not stated" |
| Every revenue, funding and deal figure with type, date and source | Yes, checked by `make data` |
| 480 pictures, 24 animations, 14 offline pages, 8 labs, all viewed or run | Yes: 873 with animations, 24, 14 and 10 |
| `make check` passes | Yes |
| Errors in the earlier repos documented | Yes, 445 findings in the [audit](docs/reference/audit-of-earlier-repos.md) |
| No personal information about the reader, no non-public information | In the pages, yes. Three older points are open, see "Decisions for the owner" |
| An honest report of weak areas | The last section of this file |

## What ages first

Sentences that will be wrong soon, with the day. The pages name their date.

| From | What changes | Where |
|---|---|---|
| 1 January 2027 | Two Gemini Flash models cost twice as much | `data/prices.csv`, page 5.2 |
| 4 January 2027 | Together AI ends its picture and video models | 2.14, 4.1, 4.3.3, 4.3.5 |
| About 10 January 2027 | vLLM 0.37: the web server in Rust starts by itself | 3.1, case 3.19.1 |
| 12 January 2027 | Google charges for storing text | 2.3, case 2.19.5 |
| 14 January 2027 | OpenAI ends its own form of guessing for edits | case 2.19.4 |
| Early 2027 | TensorRT-LLM 1.4: the newer memory manager for every model | 3.3 |
| January 2027 | Fireworks owns chips, by its plan | 4.3.2, 4.5.1 |
| February 2027 | First report of Anthropic as a listed company; results of all clouds and memory makers for the fourth quarter | 5.3, 5.5, 6.1, 6.3 |
| First half of 2027 | Decision on NVIDIA and Hugging Face; Decart, Applied Compute and Koyeb may close | ten pages; search for "had not closed" |
| Any day | An outside repeat of GPT-Ada's kernels | 2.16, 4.1, 4.5.4, 6.2, 6.3 |

## The Chinese translation

Asked for by the owner on 31 December 2026: a Simplified Chinese version in a folder of its own, for reference only. It lives in `zh-CN/` and starts at [`zh-CN/README.md`](zh-CN/README.md).

- **Covered:** all 131 pages, the README, the contents page and the evidence rules. The words of the seven flow diagrams and our own notes beside code are translated, too.
- **Left in English:** the words inside pictures, the offline pages, the lists of sources, code, data tables, the working files (this one, the build spec, the verification log, the data guide, the picture rules, the audit).
- **English is the source.** Nobody but Claude has read the Chinese text. Quotes of English speakers are translations.
- **Checked by script:** every number and link of every paragraph against the English one, bold marks, leftover English, lost hedges and negations, the agreed terms, sentences left out, and the display of every page.
- **First review:** four fresh readers compared 38 pages line by line. They found 152 points, 47 of them wrong in meaning, and no missing sentence and no wrong number. All were corrected, and the same kinds of slips were searched for on every page.
- **Second check:** two fresh readers read only the 695 lines corrected until then. They found 35 more points, four of them wrong in meaning; one was a speed a second that read as an amount a day. All were corrected; nobody has checked these last corrections.
- **Read again by the translator:** eighteen more pages line by line, among them the rest of the fast path, the rest of Part 5 and the glossary (one more wrong meaning). On the other 76 pages the key points, headings, figure titles, bold openings, short table cells and about 980 sentences with a comparison or a condition (none reversed, about thirty unclear). The rest of the text of those 76 pages has had no second reading.
- **Found on the way:** pages 2.10 and 3.18 gave TileRT's lead at the highest speed as 2.3 times. The data say 2.40 (`data/calc/tilert_vs_open.csv`), as pages 4.5.4 and 6.3 do. Corrected in both languages.
- **Keeping it current:** each page carries the fingerprint of its English page. `make zh-status` lists the ones that are older. Change the Chinese text by hand, then run `python scripts/checks/zh_status.py --stamp zh-CN/<page>`.

## Decisions for the owner

1. **Artificial Analysis.** Its terms forbid automated reading and the republishing of its tables. No script goes there any more. About 230 data rows with places, counts and a few ratios remain, with its name, and 30 pages mention it. Options: ask the site for permission (recommended), keep the rows as short quotations, or remove them.
2. **Three older points about personal information** were reported to the owner directly in Session 1. They touch files or a history that this work may not change without a word from the owner.
3. **The monthly refresh.** Nobody has set a date for it. "What ages first" says what goes wrong in which order.

## Decisions made

- Registering a picture and marking it as viewed are two separate steps since Session 6. A helper script had done both at once.
- The owner did not answer three questions from Session 1, so these defaults stand until told otherwise: strict grading stays; the Modular deep dive (4.3.10) will treat it as part of Qualcomm; code excerpts keep the depth of page 3.1.
- Offline pages are now built from `scripts/interactive/` with data from `data/`.

- Evidence grades were extended to facts that are not measurements ([evidence rules](docs/reference/evidence-rules.md)).
- A picture must be viewed again after any change, or `make check` fails.
- The overlap and clipping checks measure the saved shapes, not screen text, because screen text is wider on some machines. `tests/test_chart_checks.py` proves that they catch both faults.
- One script per page draws all its pictures. Pages and calculations are tied together by tests.
- Grade rule made mechanical: one or more missing test conditions drops a performance claim one grade, once.
- Company pages are compared by one rule: `data/calc/seller_ranks.csv` (every open model with at least eight measured offers), `outside_tests.csv`, `status_pages.csv`, `company_commits.csv` and `advantage_scores.csv`.

## Weak areas and open checks

See the [verification log](docs/reference/verify-log.md) for every caution, conflict and blocked source. The main ones:

1. **InferenceX carries much of the independent evidence** on cards 2.4 to 2.10 and on page 2.17. Most of its comparisons are single runs, and some pairs differ in more than one setting.
2. **Many motives are our reading.** The stories say "our reading" where no source gives a reason. First-person accounts exist for few of the twelve ideas.
3. **Case 2.19.8 rests on sellers.** Four of its five sources are hosted by suppliers. Case 2.19.9 rests on Anthropic's own account.
4. **The dollar figures of cases 2.19.5 and 2.19.6 are models** with list prices. What a cached token costs the seller is an estimate, grade E.
5. **Quality evidence is thin.** Most tests of cheaper formats and new attention designs come from their makers. Nobody has published a controlled test on long agent sessions.
6. **Page 2.17 is a map with many blanks.** Its marks are our reading, 12 of 35 pairs rest on grade D, and only one of five setups for 4-bit weights with speculation had equal chips. The machine-time figures are a model.
7. **Cards 2.11, 2.14 and 2.16 lean on the makers of the tools.** Nobody has published a neutral comparison of routers, picture quality is judged by scores or votes, and the largest claim for AI-written kernels cannot be repeated.
8. **The split model on card 2.8** matches unsplit runs because it was fitted to them. On split runs it has the right shape and underestimates both the gain and the loss.
9. **One headline number on card 2.1** (6.75 times) is marked `[VERIFY]`: GitHub refused the direct check.
10. **One machine carries much of Parts 0 and 1.** The time and cost examples rest on InferenceX runs of MiniMax-M2.5 on H200 and B200. They are independent and public, and still one model.
11. **The model-design gain on page 2.0** is a company test read from a chart (grade C). No independent test of the same change was found.
12. **OpenRouter is one marketplace.** Its agent share may not hold for the whole market.
13. **The audit is not a proof.** Readers checked the claims most likely to be repeated, not every sentence. Five of the seven repositories were only sampled.
14. Baseten's revenue rests on one unnamed press source, and most of its performance claims are grade D.
15. **Part 3 leans on source code and on one benchmark.** Independent tests of llm-d against Dynamo with repeated prompts and equal engine builds, or of Dynamo on AMD chips do not exist as far as we found.
16. In the vLLM support table, four techniques have no traced first version.
17. **On media engines, sandboxes, cold starts and shrinking tools** (3.10 to 3.13) most numbers come from makers or sellers. No neutral test of any of them was found.
18. **Case 3.19.6 rests on one benchmark.** The mix of models and chips changed during the year, so "the gap" is a range and not a line.
19. One claim on 3.8, vLLM without its compiler, is marked `[VERIFY]`.
20. Results previewed on 21 December for AI-written kernels cannot be repeated by outsiders yet.
21. **Part 4 rests largely on the companies' own words.** 41% of the revenue figures and 43% of the funding rounds are grade E. Among American sellers of open models we found one published margin, that of Cerebras' cloud, and no profit. Filings on sec.gov refuse scripts, so facts from them rest on rows read earlier or on others.
22. **The advantage scores are judgments by one rule.** Firms with a public price list are measured more often than others, and a private deployment is measured by nobody. The scores should not be added up.
23. **Nearly half of the founding years** on page 4.0 come from directories or the press and may be off by one.
24. **The short profiles are short.** For most of the 35 firms two or three outside facts carry the judgment. The index sorts them by our reading.
25. **Small numbers.** What becomes of a product after a sale (75 purchases, 6 licenses with hiring, 6 hires), how long an engine's lead lasts (7) and what an origin in a laboratory is worth (41 firms) are patterns, not proofs.
26. **Case 4.6.6 has no bill after the move.** The saving is our arithmetic from the customer's own study.
27. **The cost of a token on 5.1 and 5.6 is a model.** The price of the machine, the loan and the space come from one adviser that earns when firms buy servers. The hours in use, the daily peak, the staff and the five years are assumptions, and the peak decides whether own chips ever pay. Both offline calculators let a reader change them.
28. **Prices over time rest partly on volunteers.** 150 of the 359 rows behind page 5.2 come from two public price files kept by volunteers. The choice of "the best model of the day" and of the model that a new one follows is ours.
29. **Margins follow different rules.** The 62 rows behind page 5.3 mix audited books, leaks and estimates. The dollar that is followed from customer to factory is a sketch.
30. **Demand is seen through two windows,** one marketplace and one payment firm. The large labs count tokens by rules that do not match, or do not count in public.
31. **Part 6 is judgment.** The verdict on who keeps the profit, the four scenarios, the thresholds of the signposts and the confidence in the nine answers are this repo's own reading. No probabilities are given, because we have none to give.
