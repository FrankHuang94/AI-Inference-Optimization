# 4.4.4 Agents, gateways and local programs: five short profiles

**Type:** short profiles 4.4.4 · **Checked:** 2026-12-31 · **Question:** who sells the pieces around the model: the room in which an agent works, the door to many models, the program on your own computer? · **Reading time:** 11 minutes

## How to read these profiles

This page covers E2B, Daytona, LiteLLM, Ollama and LM Studio. None of them makes models or chips. Each profile has the same order: the firm, the offer and its price, the software, outside evidence, trouble, our judgment.

- A *room* (or sandbox) is a closed computer in which an agent may run code without doing harm outside.
- A *gateway* is one address behind which many sellers of models stand, with one bill and one set of rules.
- A *wrapper* is a program that makes an engine easy to use and adds little of its own.
- A *wall* is what keeps the program in one room away from the machine and from the other rooms. The strongest usual one gives each room an operating system of its own. Such walls have holes, too. Amazon closed three in its free program Firecracker in 2026, in [January](https://aws.amazon.com/security/security-bulletins/2026-003-AWS/), [April](https://aws.amazon.com/security/security-bulletins/2026-015-aws) and [November](https://aws.amazon.com/security/security-bulletins/rss/2026-169-aws/). By its bulletins no service of Amazon itself was affected. Anthropic had reported the one of April. E2B, Daytona, Vercel and Cloudflare build on Firecracker. In one search for each we found no word on whether their rooms had been open to them.

The larger firms of the same trades have their own pages: [Modal](../deep-dives/modal.md) for rooms, [OpenRouter](../deep-dives/openrouter.md) for gateways, [Vercel and Cloudflare](03-platforms.md) for both.

(Conflict note: Anthropic made the author of this page. Insight Partners has invested in E2B and in [Anthropic](https://www.anthropic.com/news/series-h). E2B and Daytona offer rooms for Anthropic's Managed Agents. LiteLLM, Ollama and LM Studio can all be used with Claude Code, and LM Studio resells Claude in one of its plans.)

## E2B

**The firm.** Founded 2023, San Francisco and Prague, independent. It has raised $38 million by its own word. In November 2026 its [release](https://www.financialcontent.com/article/bizwire-2026-11-5-e2b-which-gives-ai-agents-their-own-cloud-computers-passes-120-million-in-annual-recurring-revenue-with-100-inbound) spoke of a yearly run rate of $120 million in the headline and of $100 million in the text. A year before it had been $8 million, by the same release (grade D).

**Offer and price.** A small computer for each session of an agent, by the second. With two processors and four gigabytes of memory it costs [$0.166 an hour](https://docs.e2b.dev/faq/calculate-sandbox-price.md). Sleeping rooms are free. There are no GPUs. A developer writes one call after a one-line installation.

**Software.** Every room is a virtual machine with an operating system of its own, made with Amazon's open program Firecracker. The code is open. But since September 2026 the ready-made free version works on [one machine only](https://raw.githubusercontent.com/e2b-dev/runtime/8ee0df39650f13925b7c083310c1f463324c3602/self-host.md). For more there is a contract, or a team that builds the setup itself.

![Three bars: months for each billion rooms started. The first billion took 39 months, the second about 4.5, the third 1.](../../assets/charts/tools-e2b.svg)

**Figure 1. The third billion took a month.** Source: E2B, posts and a release, 2026, grades D and E. Rooms started, not rooms paid for.

**Outside evidence.** One [neutral test](https://aimultiple.com/ai-agent-sandbox) of December 2026: a room starts in 0.48 seconds in the typical case, and one build job took 97 seconds, eighth of eleven sellers. With 100 rooms asked for at once a room took 1.33 seconds, twice as long as at Modal ([ComputeSDK](https://www.computesdk.com/benchmarks/sandboxes/burst-tti), grade C). A [study of the walls](https://arxiv.org/abs/2606.08433) found that none of 28 probes told a guest anything about the host.

**Trouble.** On 24 June 2026 the whole service was [down for 29 minutes](https://status.e2b.dev/incidents/01KVYDD98RNPD48XQ9RREZFPN3/write-up). In January a failed update had stopped new rooms for 23. A [hole in its Python package](https://intel.aikido.dev/cve/AIKIDO-2026-11070), closed in April and made public in June, let a prepared text run commands inside a room.

**Judgment.** The largest count of rooms that we found, behind a wall that is free for everybody. **To watch in 2027:** whether the ready-made free version gets a second machine back.

## Daytona

**The firm.** Founded 2023, San Francisco, independent, about 30 people. In October 2026 it raised $60 million at a value of $1 billion. The founder reported a run rate of [$100 million](https://www.daytona.com/blog/1m-to-100m-run-rate-in-4-quarters), projected from ten days (grade D). By the founder's own account 60% to 70% comes from the training of models, not from agents at work.

**Offer and price.** Rooms with Linux, Windows or macOS, with or without a GPU. The same small room costs $0.166 an hour if the customer names no region, [$0.190 in the United States](https://www.daytona.com/docs/regions), $0.331 in a named city.

**Software.** Since November 2026 each Linux room is a [Firecracker machine](https://www.daytona.com/docs/en/sandboxes/) as at E2B. Before that, and still on the older platform, the rooms were containers that share one operating system. Daytona [closed its source code](https://www.daytona.com/blog/updates/daytona-is-going-closed-source) in June 2026, because AI finds holes in open code. It cites research by Anthropic and Google.

![Row of six dates in 2026: a flaw in Linux reachable from a room in April, source closed in June, virtual machines on request in July, testers with full rights in September, an operating system for each room in November, a break-in in late November.](../../assets/svg/tools-daytona.svg)

**Figure 2. The year in which the wall had to change.** Source: Daytona's posts and notices; CodeAnt AI, 2026, grades B and C.

**Outside evidence.** In the same neutral test it starts in 0.64 seconds and finishes the build job in 50, second of eleven. With 100 rooms at once it took 1.47 seconds (ComputeSDK, grade C). By list price that job costs 0.27 cents at Daytona, 0.45 at E2B and 0.87 at Modal (our calculation).

**Trouble.** The longest list on this page. A security firm got [full rights](https://codeant.ai/security-research/syncjack-daytona-sysbox-container-escape) on eight machines from one paying account. Daytona repaired it within three days of the report. In November an outsider read stored data of [about 600 customers](https://status.app.daytona.io/), in fewer than 100 cases with usable keys. The same page shows eleven notices of trouble from October to December.

**Judgment.** Fast and cheap for training runs, and such customers can leave with one changed word. **To watch in 2027:** the first outside test of the new wall.

## LiteLLM

**The firm.** Founded 2023, San Francisco, about 20 people. It raised [$24.7 million](https://runtimewire.com/article/litellm-raises-24-7m-led-by-kleiner-perkins-to-govern-enterprise-ai-spend) in December 2026 and reports a run rate above $25 million (relayed, grade E).

**Offer and price.** A free gateway that a company runs on its own servers: one address, budgets and rules for 140 sellers of models. Sign-on, records and support come with a yearly contract, priced [by the number of requests](https://www.litellm.ai/pricing), "never per token".

**Software.** Open, in Python, with a faster version in Rust in test. A developer changes one line to change the model. The package was downloaded 132.6 million times in thirty days, machines included.

![Row of dates: an administrator's key in a public file on 27 May 2026, used by an attacker on 10 October, a poisoned package on 21 October at 11:39, reported at 12:06, removed at 13:23.](../../assets/svg/tools-litellm.svg)

**Figure 3. A key lay in public for 136 days before somebody used it.** Source: [LiteLLM](https://docs.litellm.ai/blog/security-incident-oct-21-2026-attack-chain), October 2026, grade C. Times in UTC.

**Outside evidence.** We found no neutral test of its speed. Okta writes on its own site that its gateway is ["powered by LiteLLM"](https://www.okta.com/blog/ai/okta-ai-security-unified-gateway/).

**Trouble.** Twice in 2026 strangers put a poisoned version into the official package. In March a version that stole keys was online for [about 40 minutes](https://docs.litellm.ai/blog/security-update-march-2026) by LiteLLM's account and for [about three hours](https://snyk.io/articles/poisoned-security-scanner-backdooring-litellm) by that of the security firm Snyk. The October case is Figure 3. The first came through a tool of another firm, the second through its own mistake. Its own program was attacked, too. Four holes in it stand on the American [list of holes that attackers have used](https://www.cisa.gov/known-exploited-vulnerabilities-catalog), entered from May to November 2026 (grade A). The first gave access to the stored keys.

**Judgment.** The free standard inside company networks. Its weak spot is the idea itself, for a gateway holds the keys to every model that a company uses. **To watch in 2027:** whether attackers get in again.

## Ollama

**The firm.** From the start-up school Y Combinator, 2021, independent, about 16 people. $88 million raised [by its own post](https://ollama.com/blog/all-aboard-open-models). It claims more than 10 million developers and gives no revenue.

**Offer and price.** A free program that loads an open model and runs it with one command. For money, the same models on rented chips, by the token [since August 2026](https://ollama.com/blog/transparent-pricing). For five of them the price equals the maker's own to the cent.

**Software.** Free and open. For a year Ollama wrote an engine of its own. Since May 2026 most models run on [llama.cpp](../../part-3-frameworks/deep-dives/3.07-llama-cpp-local.md) again, the engine that it had started with. Its own work is the store of models, the command, and an engine for Apple computers. A program that speaks OpenAI's interface needs only a new address.

![Bar chart of changes of the llama.cpp version inside Ollama by month in 2026: May 1, June 8, July 3, August 6, September 6, October 8, November 6, December 8.](../../assets/charts/tools-ollama.svg)

**Figure 4. Ollama follows the engine that it borrows, once in four to five days.** Source: Ollama's code history, May to December 2026, our count, grade A. May counts from the 29th.

**Outside evidence.** [Mozilla.ai](https://blog.mozilla.ai/benchmarking-local-llm-servers-llama-cpp-llamafile-lm-studio-and-ollama/) (September 2026, maker of a rival) ran the same model files on several machines. With a small model on a server chip Ollama wrote 225 tokens a second and plain llama.cpp 364. With a large model they were level. The wrapper adds a nearly fixed time to every word, and only fast models feel it.

**Trouble.** The US database of flaws holds 32 entries for Ollama, 16 of them from 2026 (our count, grade B). The [worst new one](https://nvd.nist.gov/vuln/detail/CVE-2026-103663) let a prepared model plant a program.

**Judgment.** The usual door to local models. Everything behind the door is free elsewhere. **To watch in 2027:** a revenue figure.

## LM Studio

**The firm.** Element Labs, New York, incorporated 2022, independent. It sold $19.3 million of shares in 2025 (filing, grade A). Nine people in July 2025, no newer figure.

**Offer and price.** A desktop program for local models, [free also at work](https://lmstudio.ai/blog/free-for-work). Since July 2026 an agent named Bionic with hosted open models for $20 a month, or $100 with closed models as well, among them Claude Opus 5.5.

**Software.** The program is closed. Below it run llama.cpp, Apple's MLX and, as a trial, a third engine called Splash. Its layer around MLX is open. A user picks a model from Hugging Face and chats, or switches on a local server.

![Bar chart of LM Studio's speed as a share of plain llama.cpp on the same server chip: small model 66%, middle model 88%, large model 78%.](../../assets/charts/tools-lmstudio.svg)

**Figure 5. What the comfort costs.** Source: Mozilla.ai, September 2026, grade B; one user. On a Mac the difference is a few percent.

**Outside evidence.** Beside Figure 5: its agent shares the first place with four others in Hugging Face's [test of agents](https://huggingface.co/spaces/harness-hub/harness-leaderboard/raw/main/CHANGELOG.md), a score of results and cost. Hosted models did the thinking there, not a computer at home.

**Trouble.** Six flaws recorded since October 2026. With the [worst](https://www.zerodayinitiative.com/advisories/ZDI-26-1121/) a stranger could run programs over the network without a password. It has been repaired.

**Judgment.** The most finished program of its kind, on engines that belong to others. **To watch in 2027:** whether Splash replaces both borrowed engines.

## Related pages

- [Thirty-five short profiles](README.md) · [OpenRouter](../deep-dives/openrouter.md) · [Modal](../deep-dives/modal.md)
- [Software for agents](../../part-3-frameworks/layers/3.12-structured-output-runtimes.md) with the comparison of eleven sellers of rooms
- [llama.cpp and local programs](../../part-3-frameworks/deep-dives/3.07-llama-cpp-local.md)

## Sources

- [B] AIMultiple, test of rooms for agents, December 2026. <https://aimultiple.com/ai-agent-sandbox>
- [B] Andronchik and Lokhmakov (2026-06-07). Walls of five programs. <https://arxiv.org/abs/2606.08433>
- [B] Mozilla.ai (2026-09-17). Four local programs. <https://blog.mozilla.ai/benchmarking-local-llm-servers-llama-cpp-llamafile-lm-studio-and-ollama/>
- [C] CodeAnt AI (2026-12-20). SyncJack. <https://codeant.ai/security-research/syncjack-daytona-sysbox-container-escape>
- [C] LiteLLM (2026-10-23). The attack of 21 October. <https://docs.litellm.ai/blog/security-incident-oct-21-2026-attack-chain>
- [D] E2B, prices and self-hosting, opened 2026-12-31. <https://docs.e2b.dev/faq/calculate-sandbox-price.md>
- Money and sales: `data/funding.csv` and `data/revenue.csv`, with a link in each row.
