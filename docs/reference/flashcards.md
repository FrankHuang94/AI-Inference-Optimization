# Flashcards

**Type:** reference · **Checked:** 2026-12-31 · **Question:** can you explain it without looking? · **Reading time:** about 90 minutes for all, or ten minutes a day

## The short version

- **200 cards** in the order of the book. Say your answer aloud, then open the card.
- Every answer has a page number. If you miss a card, read the start of that page.
- Numbers are of the end of 2026 if no date is given. Prices and ranks will change first.

(Conflict note: Anthropic made the author of these cards. It is in cards 79, 129, 162, 180, 184.)

## How to use them

![Five boxes in a row: new, after one day, three days, one week, one month. A right answer moves a card one box on, a wrong answer sends it back to the first box.](../assets/svg/flashcards-boxes.svg)

**Figure 1. A right answer moves the card on, a wrong one sends it back.** Source: this repo, after the box method of Sebastian Leitner (1972), December 2026.

## Part 0 and 1. How a model answers

<details><summary><b>1.</b> What is inference, as against training?</summary>

Training makes a model once. Inference uses it, every time someone asks. ([0.1](../part-0-start-here/0.1-one-page-map.md))

</details>

<details><summary><b>2.</b> Name the eight layers between a user and a chip.</summary>

Application, gateway, inference service, cluster control, engine, cache, compilers and kernels, chips and links. ([0.1](../part-0-start-here/0.1-one-page-map.md))

</details>

<details><summary><b>3.</b> In which layers do most techniques live, and in which one do most companies crowd?</summary>

The techniques in engine, cache and kernels. The companies in the service that sells answers. ([0.1](../part-0-start-here/0.1-one-page-map.md))

</details>

<details><summary><b>4.</b> On an idle server, what takes most of the time of a typical answer?</summary>

Writing it: about 96%. Everything before it fits into a third of a second. ([0.2](../part-0-start-here/0.2-life-of-one-request.md))

</details>

<details><summary><b>5.</b> What happens to cost and speed if 256 people share one machine instead of one?</summary>

In our worked example an answer costs a twentieth. It takes 86 seconds instead of 7. ([0.2](../part-0-start-here/0.2-life-of-one-request.md))

</details>

<details><summary><b>6.</b> Which single question exposes most performance claims?</summary>

"At what speed for each user, and against what?" ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))

</details>

<details><summary><b>7.</b> Why can two honest tests of the same two machines give 3 times and 81 times?</summary>

Performance is a curve. The two numbers are read at different speeds for each user. ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))

</details>

<details><summary><b>8.</b> What are the two jobs of a language model?</summary>

Reading the prompt (prefill) and writing the answer (decode). ([1.1](../part-1-foundations/1.1-prefill-and-decode.md))

</details>

<details><summary><b>9.</b> What limits reading, and what limits writing?</summary>

Reading is limited by arithmetic, writing by the speed of memory. ([1.1](../part-1-foundations/1.1-prefill-and-decode.md))

</details>

<details><summary><b>10.</b> Why can a model not write all words of an answer at once?</summary>

Each word depends on the ones before it. ([1.1](../part-1-foundations/1.1-prefill-and-decode.md))

</details>

<details><summary><b>11.</b> What does the roofline show?</summary>

Whether arithmetic or memory limits a job, and so which fix will help. ([1.2](../part-1-foundations/1.2-memory-bandwidth-roofline.md))

</details>

<details><summary><b>12.</b> Would a chip with twice the arithmetic write faster for a single user?</summary>

Hardly. Writing for few users waits for memory. ([1.2](../part-1-foundations/1.2-memory-bandwidth-roofline.md))

</details>

<details><summary><b>13.</b> What is the KV cache?</summary>

Notes that the model keeps on each token it has read, so that it does not read it again. ([1.3](../part-1-foundations/1.3-kv-cache.md))

</details>

<details><summary><b>14.</b> How large are the notes for 100,000 tokens in an old and in a new design?</summary>

33 GB for Llama 3.1 70B (2024) and 89 MB for DeepSeek V4.1 Flash (2026). ([1.3](../part-1-foundations/1.3-kv-cache.md))

</details>

<details><summary><b>15.</b> What happens when the notes no longer fit into memory?</summary>

Service does not slow down gently. It collapses, because users must wait or be read again. ([1.3](../part-1-foundations/1.3-kv-cache.md))

</details>

<details><summary><b>16.</b> What is a batch?</summary>

A group of requests that a chip handles in the same step. ([1.4](../part-1-foundations/1.4-batching-speed-cost.md))

</details>

<details><summary><b>17.</b> What did 256 users at once bring on the measured machine of page 1.4?</summary>

21 times the work, with each user's text 12 times slower. ([1.4](../part-1-foundations/1.4-batching-speed-cost.md))

</details>

<details><summary><b>18.</b> Why is there no such thing as the cost of a token?</summary>

There is a curve. Fast service sits at its dear end, slow service at its cheap end. ([1.4](../part-1-foundations/1.4-batching-speed-cost.md))

</details>

<details><summary><b>19.</b> What makes a coding agent a special customer?</summary>

It sends 70,000 to 140,000 tokens at each step, writes a few hundred, and repeats nine tenths of what it sent before. ([1.5](../part-1-foundations/1.5-workloads.md))

</details>

<details><summary><b>20.</b> Which four questions describe any workload?</summary>

How much is read, how much is written, how much repeats, and how fast is fast enough. ([1.5](../part-1-foundations/1.5-workloads.md))

</details>

## Part 2. Techniques

<details><summary><b>21.</b> Which three moments mattered most in the history of fast inference, in this repo's judgment?</summary>

Planning by the token (July 2022), the first full account of a large service (March 2025), and the takeover of traffic by agents (2026). ([2.0](../part-2-techniques/2.00-history.md))

</details>

<details><summary><b>22.</b> Why does nobody know from the "280 times cheaper" figures what made tokens cheap?</summary>

They mix better chips, better software, smaller models and price cuts. ([2.0](../part-2-techniques/2.00-history.md))

</details>

<details><summary><b>23.</b> What is a kernel?</summary>

A small program for one calculation on one kind of chip. ([2.1](../part-2-techniques/cards/2.01-kernels-compilers-graph.md))

</details>

<details><summary><b>24.</b> What three habits make kernels fast?</summary>

Write the important ones by hand, join small steps, and start them all at once. ([2.1](../part-2-techniques/cards/2.01-kernels-compilers-graph.md))

</details>

<details><summary><b>25.</b> What does efficient attention change?</summary>

The model itself. It learns in training to work with smaller or fewer notes. ([2.2](../part-2-techniques/cards/2.02-efficient-attention.md))

</details>

<details><summary><b>26.</b> At what length of text did DeepSeek's sparse attention begin to pay?</summary>

From about 5,000 tokens when writing and 10,000 when reading. Below that there was no gain. ([2.2](../part-2-techniques/cards/2.02-efficient-attention.md))

</details>

<details><summary><b>27.</b> What is prefix caching?</summary>

Keeping the notes of a text, so that the next prompt with the same beginning need not be read again. ([2.3](../part-2-techniques/cards/2.03-prefix-caching.md))

</details>

<details><summary><b>28.</b> Why must the beginning be the same, and not some part in the middle?</summary>

Each note depends on all text before it. One changed word spoils all notes after it. ([2.3](../part-2-techniques/cards/2.03-prefix-caching.md))

</details>

<details><summary><b>29.</b> How many of 17 sellers shared stored text between customers in the Stanford test of 2024?</summary>

Seven. ([2.3](../part-2-techniques/cards/2.03-prefix-caching.md))

</details>

<details><summary><b>30.</b> Which way of making notes smaller do most services use?</summary>

8 bits for each number. Fewer bits and dropped tokens cost too much accuracy. ([2.4](../part-2-techniques/cards/2.04-kv-cache-compression.md))

</details>

<details><summary><b>31.</b> When does it make sense to move notes to cheaper memory?</summary>

When fetching them is faster than reading the text again. That depends on the link and the length of the text. ([2.5](../part-2-techniques/cards/2.05-kv-cache-offloading.md))

</details>

<details><summary><b>32.</b> What did offloading bring on recorded agent sessions in public tests?</summary>

Between 0.94 and 5.59 times the work. ([2.5](../part-2-techniques/cards/2.05-kv-cache-offloading.md))

</details>

<details><summary><b>33.</b> What is quantization?</summary>

Storing numbers with fewer bits, so that a model is smaller and is read faster. ([2.6](../part-2-techniques/cards/2.06-quantization.md))

</details>

<details><summary><b>34.</b> What does half the bits usually bring?</summary>

1.6 to 2 times the work for each chip, if half the chips are enough as well. ([2.6](../part-2-techniques/cards/2.06-quantization.md))

</details>

<details><summary><b>35.</b> Where do 4 bits hurt?</summary>

In small models, in long reasoning, and in long agent work if the model was not trained for them. ([2.6](../part-2-techniques/cards/2.06-quantization.md))

</details>

<details><summary><b>36.</b> Explain guessing ahead in two sentences.</summary>

A small helper proposes the next words. The large model checks them all in one step and keeps the right ones. ([2.7](../part-2-techniques/cards/2.07-speculative-decoding.md))

</details>

<details><summary><b>37.</b> What does guessing ahead usually bring under load?</summary>

1.2 to 2 times. For one user it can be more than 3, and with a poor helper less than 1. ([2.7](../part-2-techniques/cards/2.07-speculative-decoding.md))

</details>

<details><summary><b>38.</b> Why does guessing ahead not change the answer?</summary>

The rule for keeping a guess is built so that the result has the same chances as without it. ([2.7](../part-2-techniques/cards/2.07-speculative-decoding.md))

</details>

<details><summary><b>39.</b> Why put reading and writing on separate machines?</summary>

They need different things and disturb each other: arithmetic here, memory there. ([2.8](../part-2-techniques/cards/2.08-prefill-decode-split.md))

</details>

<details><summary><b>40.</b> When does that split fail?</summary>

When the prompts are short, the fleet is small, or the mix of reading and writing changes. ([2.8](../part-2-techniques/cards/2.08-prefill-decode-split.md))

</details>

<details><summary><b>41.</b> What is a mixture of experts?</summary>

A model of many small blocks, of which each token uses only a few. ([2.9](../part-2-techniques/cards/2.09-moe-serving.md))

</details>

<details><summary><b>42.</b> How many of its 552 billion weights does DeepSeek V4.1 Flash use for one written token?</summary>

About 16 billion. ([2.9](../part-2-techniques/cards/2.09-moe-serving.md))

</details>

<details><summary><b>43.</b> Why do expert models need many users or many chips?</summary>

Otherwise each expert is fetched from memory for one or two tokens. ([2.9](../part-2-techniques/cards/2.09-moe-serving.md))

</details>

<details><summary><b>44.</b> What do more chips for one model bring, and what do they cost?</summary>

A faster text for each user, and mostly less work for each chip, because the chips must talk. For large expert models with many users a wider group can do more on each chip. ([2.10](../part-2-techniques/cards/2.10-parallelism-rack-scale.md))

</details>

<details><summary><b>45.</b> What is a rack-scale system?</summary>

A whole rack, such as 72 chips, that works as one machine. ([2.10](../part-2-techniques/cards/2.10-parallelism-rack-scale.md))

</details>

<details><summary><b>46.</b> What does cache-aware routing do?</summary>

It sends a request to the server that already holds its text. ([2.11](../part-2-techniques/cards/2.11-scheduling-routing.md))

</details>

<details><summary><b>47.</b> What did Meta measure with such routing at best, and at worst?</summary>

4.19 times the requests at the same worst wait, and half as many when little text repeated. ([2.11](../part-2-techniques/cards/2.11-scheduling-routing.md))

</details>

<details><summary><b>48.</b> What is the difference between a router, a cascade and a switch?</summary>

A router guesses before the answer, a cascade checks the small model's answer, a switch changes the model in the middle. ([2.12](../part-2-techniques/cards/2.12-model-routing-cascades.md))

</details>

<details><summary><b>49.</b> What do published routers achieve on hard agent tasks in the test of December 2026?</summary>

No more than a random mix of the two models at the same cost. ([2.12](../part-2-techniques/cards/2.12-model-routing-cascades.md))

</details>

<details><summary><b>50.</b> What is distillation?</summary>

Training a small model on the answers of a large one. ([2.13](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md))

</details>

<details><summary><b>51.</b> What happens if half of the experts are removed?</summary>

Code may survive. Hard general questions can collapse. ([2.13](../part-2-techniques/cards/2.13-pruning-sparsity-distillation.md))

</details>

<details><summary><b>52.</b> Why do most text tricks not work for pictures?</summary>

A picture model does not write in order. It cleans up the whole picture many times. ([2.14](../part-2-techniques/cards/2.14-multimodal-media.md))

</details>

<details><summary><b>53.</b> What makes picture models fast?</summary>

Fewer rounds, learned in training. Fifty rounds became four to eight. ([2.14](../part-2-techniques/cards/2.14-multimodal-media.md))

</details>

<details><summary><b>54.</b> What does structured output do?</summary>

It blocks every word that would break the required form. ([2.15](../part-2-techniques/cards/2.15-structured-output-agents.md))

</details>

<details><summary><b>55.</b> Can a forced form guarantee a right answer?</summary>

No. It guarantees the form. It can even force a call that should not happen. ([2.15](../part-2-techniques/cards/2.15-structured-output-agents.md))

</details>

<details><summary><b>56.</b> How do AI systems write kernels?</summary>

They propose, a test checks speed and correctness, the best survives, hundreds of times. ([2.16](../part-2-techniques/cards/2.16-ai-written-inference.md))

</details>

<details><summary><b>57.</b> How many accepted machine-written kernels were unsafe in NVIDIA's study?</summary>

5.9% of 2,876. ([2.16](../part-2-techniques/cards/2.16-ai-written-inference.md))

</details>

<details><summary><b>58.</b> Why should you not multiply two gains?</summary>

They often save the same time. In 38 of 45 public readings the pair gave less than the product. ([2.17](../part-2-techniques/2.17-how-techniques-combine.md))

</details>

<details><summary><b>59.</b> In which order does this repo advise most services to add techniques?</summary>

A good engine, reuse of text, smaller numbers, then guessing ahead. ([2.17](../part-2-techniques/2.17-how-techniques-combine.md))

</details>

<details><summary><b>60.</b> For how many of the 120 possible pairs of techniques did we find public evidence?</summary>

For 35, and complete numbers for nine. ([2.17](../part-2-techniques/2.17-how-techniques-combine.md))

</details>

## Part 2. Breakthroughs and cases

<details><summary><b>61.</b> Who published continuous batching for Transformers, and when?</summary>

The Orca team in Seoul, July 2022. A paper on older networks had the idea in 2018. ([2.18.2](../part-2-techniques/breakthroughs/02-continuous-batching.md))

</details>

<details><summary><b>62.</b> What was wrong with batches before that?</summary>

All requests left together. A short one waited for the longest. ([2.18.2](../part-2-techniques/breakthroughs/02-continuous-batching.md))

</details>

<details><summary><b>63.</b> What does FlashAttention avoid?</summary>

Writing a huge table to slow memory and reading it back. ([2.18.3](../part-2-techniques/breakthroughs/03-flashattention.md))

</details>

<details><summary><b>64.</b> How much of the reserved memory held real notes before PagedAttention?</summary>

Only 20% to 38%. ([2.18.4](../part-2-techniques/breakthroughs/04-pagedattention.md))

</details>

<details><summary><b>65.</b> From which old idea did PagedAttention borrow?</summary>

From the way an operating system cuts memory into pages. ([2.18.4](../part-2-techniques/breakthroughs/04-pagedattention.md))

</details>

<details><summary><b>66.</b> Who found the rule for guessing without changing the answer?</summary>

A Google team in November 2022, and DeepMind on its own two months later. ([2.18.5](../part-2-techniques/breakthroughs/05-speculative-decoding.md))

</details>

<details><summary><b>67.</b> Why did plain 8 bits fail for giant models in 2022?</summary>

A few extreme values spoiled the rounding for all others. ([2.18.6](../part-2-techniques/breakthroughs/06-low-precision.md))

</details>

<details><summary><b>68.</b> What did SGLang's RadixAttention add in December 2023?</summary>

The engine finds shared beginnings by itself and keeps them for later users. ([2.18.7](../part-2-techniques/breakthroughs/07-radixattention.md))

</details>

<details><summary><b>69.</b> Which seller first put a price on stored text, that we found?</summary>

Google, in May 2024. ([2.19.5](../part-2-techniques/case-studies/05-prompt-caching-pricing.md))

</details>

<details><summary><b>70.</b> What is Mooncake?</summary>

Kimi's service, built around one shared store of notes. Its transfer software is open since November 2024, the store since March 2025. ([2.18.9](../part-2-techniques/breakthroughs/09-mooncake.md))

</details>

<details><summary><b>71.</b> What did Mooncake's makers find later in real use?</summary>

At busy hours the share of text found in the store fell below 20%. ([2.19.3](../part-2-techniques/case-studies/03-moonshot-mooncake.md))

</details>

<details><summary><b>72.</b> What changed when models began to think before they answer?</summary>

Answers grew: the middle one had 129 tokens in chat and 1,666 with reasoning. Writing became the main cost. ([2.18.11](../part-2-techniques/breakthroughs/11-reasoning-agents.md))

</details>

<details><summary><b>73.</b> What does DeepSeek's 545% mean?</summary>

Profit divided by the rent of chips, at list prices. As a gross margin it is 85%, and real sales were much lower. ([2.19.2](../part-2-techniques/case-studies/02-deepseek-inference-system.md))

</details>

<details><summary><b>74.</b> How did Character.AI make its notes 20 times smaller?</summary>

Shared heads, a short window for most layers, and layers that share their notes. Nearly all of it had to be trained into the model. ([2.19.1](../part-2-techniques/case-studies/01-character-ai.md))

</details>

<details><summary><b>75.</b> How did Cursor write files at 1,000 tokens a second in 2024?</summary>

It guessed that most of the old file stays the same. ([2.19.4](../part-2-techniques/case-studies/04-cursor-fireworks-speculative-edits.md))

</details>

<details><summary><b>76.</b> What does a cached token cost, compared with a new one?</summary>

Between 2% and about 50%, at the end of 2026. One seller gives no discount. ([2.19.5](../part-2-techniques/case-studies/05-prompt-caching-pricing.md))

</details>

<details><summary><b>77.</b> How much does a cache save on the coding sessions of the public trace?</summary>

6.2 times at the prices of the models used. ([2.19.6](../part-2-techniques/case-studies/06-coding-agent-traffic.md))

</details>

<details><summary><b>78.</b> Which calls cause most of the new reading of a coding agent?</summary>

The 3% that come after a pause of more than five minutes: 56%. ([2.19.6](../part-2-techniques/case-studies/06-coding-agent-traffic.md))

</details>

<details><summary><b>79.</b> What did three faults at Anthropic in 2025 have in common?</summary>

All came from ordinary work on serving, and users noticed before the tests did. ([2.19.9](../part-2-techniques/case-studies/09-when-optimization-goes-wrong.md))

</details>

<details><summary><b>80.</b> Why do sellers of the same open model give different answers?</summary>

Mostly refused requests, answers cut off, and ignored settings. Less often fewer bits. ([2.19.10](../part-2-techniques/case-studies/10-same-model-different-answers.md))

</details>

<details><summary><b>81.</b> How many answers does a test need to notice a loss of one point?</summary>

About 12,000 from each seller. ([2.19.10](../part-2-techniques/case-studies/10-same-model-different-answers.md))

</details>

## Part 3. Frameworks

<details><summary><b>82.</b> What does an inference engine do?</summary>

It turns a model file and some chips into a service for many users. ([3.1](../part-3-frameworks/deep-dives/3.01-vllm.md))

</details>

<details><summary><b>83.</b> Which engine is used most in public projects?</summary>

vLLM: 1,821 projects in a study of August 2026, against 54 for SGLang. ([3.0](../part-3-frameworks/3.00-history.md))

</details>

<details><summary><b>84.</b> Whose code did the first SGLang need?</summary>

vLLM's, its main rival's, for fourteen months. ([3.0](../part-3-frameworks/3.00-history.md))

</details>

<details><summary><b>85.</b> Who owns vLLM?</summary>

The PyTorch Foundation holds it. A committee of eleven decides. ([3.1](../part-3-frameworks/deep-dives/3.01-vllm.md))

</details>

<details><summary><b>86.</b> Which companies did the makers of vLLM and SGLang found?</summary>

Inferact and RadixArk. ([4.5.3](../part-4-companies/comparisons/03-inferact-radixark.md))

</details>

<details><summary><b>87.</b> How large is the typical gap between vLLM and SGLang?</summary>

1.5 times on one server, 1.15 when reading and writing are split. Either can win. ([3.15](../part-3-frameworks/3.15-comparison-guide.md))

</details>

<details><summary><b>88.</b> What brings about as much as the choice of the engine?</summary>

An update: 1.46 times in the middle after 7 to 14 months. ([3.15](../part-3-frameworks/3.15-comparison-guide.md))

</details>

<details><summary><b>89.</b> Which engine runs on NVIDIA chips only?</summary>

TensorRT-LLM. ([3.3](../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md))

</details>

<details><summary><b>90.</b> What did NVIDIA's own engine drop in November 2026?</summary>

The TensorRT compiler, from which it has its name. ([3.3](../part-3-frameworks/deep-dives/3.03-tensorrt-llm.md))

</details>

<details><summary><b>91.</b> What is Dynamo?</summary>

NVIDIA's open layer above the engines. It steers requests and splits reading from writing. ([3.4](../part-3-frameworks/deep-dives/3.04-nvidia-dynamo.md))

</details>

<details><summary><b>92.</b> What is llm-d?</summary>

A similar layer for Kubernetes with vLLM below it, begun by Red Hat, Google, IBM and others. ([3.5](../part-3-frameworks/deep-dives/3.05-llm-d.md))

</details>

<details><summary><b>93.</b> What does LMCache do?</summary>

It moves notes between the chip, ordinary memory, drives and other machines. ([3.6](../part-3-frameworks/deep-dives/3.06-cache-layer.md))

</details>

<details><summary><b>94.</b> Which program would one person use on one computer?</summary>

llama.cpp, or a door to it such as Ollama or LM Studio. ([3.7](../part-3-frameworks/deep-dives/3.07-llama-cpp-local.md))

</details>

<details><summary><b>95.</b> Why do the large engines turn away from compilers?</summary>

SGLang names slow starts, extra work for each new kernel, more code, and less speed in use. NVIDIA and vLLM gave no such list. ([3.8](../part-3-frameworks/layers/3.08-compilers.md))

</details>

<details><summary><b>96.</b> Where do compilers still win?</summary>

In vision, on small devices, on Google's TPU, and where nobody writes kernels by hand. ([3.8](../part-3-frameworks/layers/3.08-compilers.md))

</details>

<details><summary><b>97.</b> What is NVIDIA's real lead in kernels?</summary>

Coverage: thousands of finished programs, one for each mix of chip, format and shape. ([3.9](../part-3-frameworks/layers/3.09-kernels.md))

</details>

<details><summary><b>98.</b> What does retraining cost, compared with rounding, for one 35-billion model?</summary>

735 chip-hours against 1.7. ([3.10](../part-3-frameworks/layers/3.10-toolkits.md))

</details>

<details><summary><b>99.</b> Why does help come late when load rises?</summary>

A new copy of a large model needs 1.5 to 18.5 minutes until it is ready. ([3.11](../part-3-frameworks/layers/3.11-orchestration-routing.md))

</details>

<details><summary><b>100.</b> What is the slow part of a start on fast storage?</summary>

Compiling, not reading the weights. ([3.11](../part-3-frameworks/layers/3.11-orchestration-routing.md))

</details>

<details><summary><b>101.</b> What is a sandbox?</summary>

A closed room in which an agent's program runs without doing harm outside. ([3.12](../part-3-frameworks/layers/3.12-structured-output-runtimes.md))

</details>

<details><summary><b>102.</b> Which part of tool use is still hand work?</summary>

The translator that finds the call in the model's text. vLLM carries 57 of them. ([3.12](../part-3-frameworks/layers/3.12-structured-output-runtimes.md))

</details>

<details><summary><b>103.</b> Why do picture engines not gain from many users in one step?</summary>

The chip is already busy with one picture. ([3.13](../part-3-frameworks/layers/3.13-media-frameworks.md))

</details>

<details><summary><b>104.</b> What does "vLLM runs on chip X" hide?</summary>

A small plug, a large pile of the chip maker's own code, and an engine that is some versions behind. ([3.14](../part-3-frameworks/layers/3.14-one-framework-many-chips.md))

</details>

<details><summary><b>105.</b> In which order should you choose an engine?</summary>

Chips, model, number of servers, who controls the project. Speed last, on your own traffic. ([3.15](../part-3-frameworks/3.15-comparison-guide.md))

</details>

<details><summary><b>106.</b> What does a tester hide that waits for each answer?</summary>

The queue. ([3.16](../part-3-frameworks/3.16-measuring-performance.md))

</details>

<details><summary><b>107.</b> What does the tiny engine of this repo show?</summary>

About 500 lines suffice to run a real model with batching, a cache and guessing. ([3.17](../part-3-frameworks/3.17-tiny-engine.md))

</details>

<details><summary><b>108.</b> What does "day-zero support" mean in practice?</summary>

A special package runs on the first day. The last repair that changed answers came to a stable release about 55 days later, in the middle case. ([3.19.5](../part-3-frameworks/case-studies/05-day-zero-support.md))

</details>

<details><summary><b>109.</b> How far is AMD's MI355X behind NVIDIA's B200 in December 2026?</summary>

In the middle hardly, 0.96 of the work of one server. But the twelve pairs run from 0.25 to 2.10, and none lies near the middle. Against newer racks it is far behind. ([3.19.6](../part-3-frameworks/case-studies/06-rocm-amd.md))

</details>

<details><summary><b>110.</b> How long did AMD need to close the gap for a new model?</summary>

52 days in April 2026 and 15 at best later. In seven of fourteen cases it did not close while tested. ([3.19.6](../part-3-frameworks/case-studies/06-rocm-amd.md))

</details>

<details><summary><b>111.</b> Why did Hugging Face stop developing its engine?</summary>

It gave no reason. Its own people already worked more on vLLM. In our reading the scarce thing was the shelf of models, not the engine. ([3.19.3](../part-3-frameworks/case-studies/03-tgi-maintenance.md))

</details>

## Part 4. Companies

<details><summary><b>112.</b> In what five waves did the companies come?</summary>

Shops for any model, compilers and shrinkers, GPUs by the second, answers by the token, engines and rooms for agents. ([4.0](../part-4-companies/4.00-history.md))

</details>

<details><summary><b>113.</b> How fast did the price of open tokens fall in 2023?</summary>

From $3.00 in August to $0.90 in November for a million tokens of a large open model. ([4.0](../part-4-companies/4.00-history.md))

</details>

<details><summary><b>114.</b> Of the 175 firms whose main business this is or was, how many have left?</summary>

70: 58 were sold, 6 closed, 6 lost their team. We searched for leavers, so this is no survival rate. ([4.0](../part-4-companies/4.00-history.md))

</details>

<details><summary><b>115.</b> How many sellers did one open model have 16 days after its release?</summary>

47. Among ordinary offers the dearest asked 23 times the price of the cheapest for new text, and a fast one 32 times. ([4.1](../part-4-companies/4.01-market-map.md))

</details>

<details><summary><b>116.</b> What do the first public accounts of token sellers show?</summary>

SiliconFlow paid more than it took in during 2025. The press says the same of PPIO. ([4.1](../part-4-companies/4.01-market-map.md))

</details>

<details><summary><b>117.</b> What separates Baseten, Fireworks and Together?</summary>

Engineers on call, classes of speed, and research with bare clusters. The standard price is often the same. ([4.5.1](../part-4-companies/comparisons/01-baseten-fireworks-together.md))

</details>

<details><summary><b>118.</b> What moves a serverless bill most?</summary>

The rule for waiting time, not the price of the chip. The same job costs $12 to $770 a month. ([4.5.2](../part-4-companies/comparisons/02-serverless-platforms.md))

</details>

<details><summary><b>119.</b> Who runs most published tests of private engines against free ones?</summary>

The private side: 33 of 42. ([4.5.4](../part-4-companies/comparisons/04-private-vs-open-engines.md))

</details>

<details><summary><b>120.</b> How long did three leads of private engines last?</summary>

18 to 73 days until the open side matched them. ([4.5.4](../part-4-companies/comparisons/04-private-vs-open-engines.md))

</details>

<details><summary><b>121.</b> Which closed engine, apart from OpenAI's kernels, did a neutral party test, and how did it do?</summary>

TileRT, with the free vLLM on its reading chips: level with SGLang up to 300 tokens a second for each user, and up to 2.4 times ahead above that. ([4.5.4](../part-4-companies/comparisons/04-private-vs-open-engines.md))

</details>

<details><summary><b>122.</b> By what multiple of their run rate are the young hosts valued?</summary>

About 15 dollars for one. Listed firms that rent out chips get 5 to 8, with their debt counted in. ([4.6.1](../part-4-companies/case-studies/01-valuations.md))

</details>

<details><summary><b>123.</b> What did open-source firms live from?</summary>

Extra functions, a hosted service, or years of repairs. Rarely from the free program itself. ([4.6.2](../part-4-companies/case-studies/02-open-source-to-company.md))

</details>

<details><summary><b>124.</b> Where did the compiler start-ups end?</summary>

OctoAI, Deci and CentML at NVIDIA, Modular at Qualcomm. Neural Magic went to Red Hat. ([4.6.3](../part-4-companies/case-studies/03-compiler-startups.md))

</details>

<details><summary><b>125.</b> Why do chip makers buy such firms?</summary>

To make their own chips easier to use, as some of them say. ([4.6.4](../part-4-companies/case-studies/04-chip-makers-buy-software.md))

</details>

<details><summary><b>126.</b> Which full hour brings in more, that of a new or of an old chip?</summary>

The new one: $17 against $1.40 of income in our example, at the maker's price in cheap hours. That is before all costs. ([4.6.5](../part-4-companies/case-studies/05-price-war.md))

</details>

<details><summary><b>127.</b> Which work comes in-house, and which goes out?</summary>

Busy work comes in, idle work goes out. A machine of your own is paid for the peak. ([4.6.6](../part-4-companies/case-studies/06-in-house-and-out.md))

</details>

<details><summary><b>128.</b> What happened to Replicate's lead over fal in downloads?</summary>

It was gone by March 2026. Replicate had been sold in December 2025 for $57 million. ([4.6.7](../part-4-companies/case-studies/07-lost-lead.md))

</details>

<details><summary><b>129.</b> Which large labs have an engine of their own?</summary>

OpenAI, Anthropic, Google, Amazon and others. Meta, DeepSeek, Mistral and Z.ai build on open ones. ([4.7](../part-4-companies/4.07-in-house-teams.md))

</details>

<details><summary><b>130.</b> How many of 75 bought products are still on offer?</summary>

33. ([4.8](../part-4-companies/4.08-deals.md))

</details>

<details><summary><b>131.</b> What happens when only the team is hired?</summary>

The service ends: in all six cases that we could follow. ([4.8](../part-4-companies/4.08-deals.md))

</details>

<details><summary><b>132.</b> What did NVIDIA get from Groq for $17.0 billion?</summary>

A license and its engineers. The company stayed behind. ([4.8](../part-4-companies/4.08-deals.md))

</details>

<details><summary><b>133.</b> Which three large purchases were not closed at the end of 2026?</summary>

Hugging Face by NVIDIA, Decart's software by Amazon, Applied Compute by Palo Alto Networks. ([4.8](../part-4-companies/4.08-deals.md))

</details>

<details><summary><b>134.</b> Which two universities stand behind the most firms with a laboratory founder?</summary>

Berkeley and MIT, five firms each. ([4.9](../part-4-companies/4.09-people-origins.md))

</details>

<details><summary><b>135.</b> What does Baseten sell that the others do not stress?</summary>

Its engineers, who work with the customer. ([4.3.1](../part-4-companies/deep-dives/baseten.md))

</details>

<details><summary><b>136.</b> What is OpenRouter?</summary>

A marketplace: one address in front of many sellers, for a fee of 5.5%. Stripe owns it since November 2026. ([4.3.16](../part-4-companies/deep-dives/openrouter.md))

</details>

<details><summary><b>137.</b> Why does Red Hat's edition cost money although the code is free?</summary>

It gets repairs for up to 18 months. A free version is replaced after about two weeks. ([4.3.13](../part-4-companies/deep-dives/red-hat.md))

</details>

<details><summary><b>138.</b> How does NVIDIA earn with inference software?</summary>

Mostly by selling chips. Since about August 2026 even its packaged models, NIM, are free of charge. Support costs money. ([4.3.14](../part-4-companies/deep-dives/nvidia.md))

</details>

<details><summary><b>139.</b> How does Modal differ from a seller of tokens?</summary>

It rents out chips by the second and runs the customer's own program. ([4.3.4](../part-4-companies/deep-dives/modal.md))

</details>

<details><summary><b>140.</b> Why is DeepInfra cheap?</summary>

It owns its machines, bought early, and runs them with about 30 people. ([4.3.6](../part-4-companies/deep-dives/deepinfra.md))

</details>

<details><summary><b>141.</b> What does Tensormesh sell?</summary>

LMCache as a service: stored text that is not read again. ([4.3.9](../part-4-companies/deep-dives/tensormesh.md))

</details>

<details><summary><b>142.</b> What does Gimlet Labs bet on?</summary>

Spreading one request over different kinds of chips. ([4.3.11](../part-4-companies/deep-dives/gimlet-labs.md))

</details>

## Part 5. Economics

<details><summary><b>143.</b> Which three numbers give the cost of one call?</summary>

The cost of a chip-hour, the share of the hours that are paid, and the calls in a full hour. ([5.1](../part-5-economics/5.1-cost-per-token.md))

</details>

<details><summary><b>144.</b> What does an hour of an owned B200 cost in our example, and what is the largest part?</summary>

About $3.55. The machine and the interest on it are 64%. ([5.1](../part-5-economics/5.1-cost-per-token.md))

</details>

<details><summary><b>145.</b> How much of that hour is electricity?</summary>

5%. A doubled price of electricity moves the cost of a call by 5%. ([5.1](../part-5-economics/5.1-cost-per-token.md))

</details>

<details><summary><b>146.</b> What does a million tokens cost to make at half use?</summary>

By our example about 34 cents written, 7 cents new, and 0.025 to 0.083 cents read again from a store. ([5.1](../part-5-economics/5.1-cost-per-token.md))

</details>

<details><summary><b>147.</b> Which input of the cost is secret?</summary>

The share of the hours that make tokens which somebody pays for. No host that we found publishes it. ([5.1](../part-5-economics/5.1-cost-per-token.md))

</details>

<details><summary><b>148.</b> What does very fast text do to the cost?</summary>

Text at 394 tokens a second costs nearly ten times as much as text at 148. ([5.1](../part-5-economics/5.1-cost-per-token.md))

</details>

<details><summary><b>149.</b> "Our GPUs run at 90%." Why does that say little?</summary>

The usual counter shows "busy" as soon as anything runs. One user can be enough (our reading). ([5.1](../part-5-economics/5.1-cost-per-token.md))

</details>

<details><summary><b>150.</b> What did three months of work on the free engine do for a new model?</summary>

The same chip did 7.5 times the work at the same speed. Part of it is a wider layout. ([5.1](../part-5-economics/5.1-cost-per-token.md))

</details>

<details><summary><b>151.</b> Which three prices move in three different ways?</summary>

A fixed ability falls fast. A fixed model hardly moves. A token of the best model of the day is no cheaper than three years ago. ([5.2](../part-5-economics/5.2-prices.md))

</details>

<details><summary><b>152.</b> How fast does a fixed ability get cheaper, in the best study?</summary>

About 13 times a year. For real software bugs only 3.6 times. ([5.2](../part-5-economics/5.2-prices.md))

</details>

<details><summary><b>153.</b> What stands behind "900 times cheaper a year"?</summary>

Four points. Its range goes from 6 to 117,290. ([5.2](../part-5-economics/5.2-prices.md))

</details>

<details><summary><b>154.</b> How often does the list price of one and the same model change?</summary>

Seldom. Of 244 models at 13 sellers we found no second price for 177. ([5.2](../part-5-economics/5.2-prices.md))

</details>

<details><summary><b>155.</b> OpenAI's price for one test score fell 363 times. How far did the market's price for that score fall, and why?</summary>

15 or 108 times, by two counts of tokens, because Google sold the same score for less on the first day. Two cuts on OpenAI's list made 25 times of the 363, shorter answers most of the rest. ([5.2](../part-5-economics/5.2-prices.md))

</details>

<details><summary><b>156.</b> How much cheaper did a model of the same size get at one seller in three years?</summary>

4.9 times at DeepInfra, and hardly at all at the three others that we follow. The rent of the chip fell 2.3 times by a broad index. ([5.2](../part-5-economics/5.2-prices.md))

</details>

<details><summary><b>157.</b> Why did the best answer not get cheaper with its tokens?</summary>

It got 15 times longer, while the written token got 5 times cheaper. ([5.2](../part-5-economics/5.2-prices.md))

</details>

<details><summary><b>158.</b> Were there more price rises or price cuts in 2026?</summary>

For one and the same model we count 37 cuts and 22 rises, but 23 of the cuts come from one host. Of the labs' new models 28 opened dearer than the one before and 20 cheaper, 11 of these since September. ([5.2](../part-5-economics/5.2-prices.md))

</details>

<details><summary><b>159.</b> Who keeps the most of 100 dollars of its own sales in autumn 2026?</summary>

The makers of memory, 72 to 83 as operating profit. NVIDIA keeps 67, TSMC 59. ([5.3](../part-5-economics/5.3-margins.md))

</details>

<details><summary><b>160.</b> What does CoreWeave keep of 100 dollars?</summary>

About 6 before interest, and minus 17.5 after it. ([5.3](../part-5-economics/5.3-margins.md))

</details>

<details><summary><b>161.</b> What is the difference between a gross and an operating margin?</summary>

The gross margin takes off direct costs. The operating margin also takes off research, sales and offices. ([5.3](../part-5-economics/5.3-margins.md))

</details>

<details><summary><b>162.</b> How can Anthropic's margin be 85 and 43 for the same months?</summary>

85 counts only the serving of paying customers. 43 takes off all computing, training too. ([5.3](../part-5-economics/5.3-margins.md))

</details>

<details><summary><b>163.</b> As a share of sales, how much is DeepSeek's famous 545%?</summary>

85 of 100, for one day and at list prices. The 545 divides profit by cost. ([5.3](../part-5-economics/5.3-margins.md))

</details>

<details><summary><b>164.</b> Which risks does a seller of tokens carry that a seller of chips on contract does not?</summary>

Empty hours, and falling token prices. ([5.4](../part-5-economics/5.4-business-models.md))

</details>

<details><summary><b>165.</b> What brings a fee on tokens when tokens get cheaper?</summary>

Less. OpenRouter's 5.5% brought 4.8 cents on a million paid tokens in January 2026 and 0.8 cents in November. ([5.4](../part-5-economics/5.4-business-models.md))

</details>

<details><summary><b>166.</b> Does a license keep more of each dollar than a machine?</summary>

It can. SiliconFlow sells both: 82 of 100 as gross margin on licenses, minus 119 in its cloud. At Z.ai licenses left 38. ([5.4](../part-5-economics/5.4-business-models.md))

</details>

<details><summary><b>167.</b> What do customers pay extra for on machines of their own at a host?</summary>

A model of their own, a promise of speed, or a wall around the data. With busy and quiet hours the same work costs 2.5 times as much. ([5.4](../part-5-economics/5.4-business-models.md))

</details>

<details><summary><b>168.</b> Tokens got much cheaper on OpenRouter in 2026. What happened to the bill?</summary>

It grew 6.6 times, because paid tokens grew about 36 times (four weeks at each end, January to November). ([5.5](../part-5-economics/5.5-demand.md))

</details>

<details><summary><b>169.</b> Did cheaper tokens start the growth of 2026?</summary>

Not alone. From January to July the firms in Ramp's data bought 3.7 times the tokens, while the price swung and ended a fifth higher. We think that agents mattered most. ([5.5](../part-5-economics/5.5-demand.md))

</details>

<details><summary><b>170.</b> Why did the average token on OpenRouter get cheaper?</summary>

Mostly it became another kind of token: read again from a store, for an open model. Cuts of the same model explain almost nothing there. ([5.5](../part-5-economics/5.5-demand.md))

</details>

<details><summary><b>171.</b> What is the Jevons effect, and does it always hold?</summary>

Thrift can raise total use. Britain spent more on light for a century, and less in the second half of the next. ([5.5](../part-5-economics/5.5-demand.md))

</details>

<details><summary><b>172.</b> From which share of its full work does a chip of one's own beat the middle price for tokens?</summary>

24%. One rented for three years needs 30%. One by the hour that is never given back needs 56%. Engineers are not counted. ([5.6](../part-5-economics/5.6-build-rent-buy.md))

</details>

<details><summary><b>173.</b> How large must the yearly token bill be to carry three engineers?</summary>

About $2 to $4 million, if the chips do 50% to 75% of their full work. With a daily peak of 2.5 times the average, own chips need about $6 million. ([5.6](../part-5-economics/5.6-build-rent-buy.md))

</details>

<details><summary><b>174.</b> What turns the answer to "buy tokens or run it yourself" round?</summary>

A model that only you have, work that fills the night, and text that no seller may see. ([5.6](../part-5-economics/5.6-build-rent-buy.md))

</details>

<details><summary><b>175.</b> How do buyers find out what use they can reach?</summary>

They divide their average hour by their busiest one. ([5.6](../part-5-economics/5.6-build-rent-buy.md))

</details>

## Part 6. The whole picture

<details><summary><b>176.</b> Which three things have kept a margin in the chip industry?</summary>

A scarce good, a gate that every buyer must pass, and a product without a rival. ([6.1](../part-6-synthesis/6.1-value-capture.md))

</details>

<details><summary><b>177.</b> How many of the three does a host of open models have?</summary>

None, by our judgment. The model and the interface are the same everywhere, and good engines are free. ([6.1](../part-6-synthesis/6.1-value-capture.md))

</details>

<details><summary><b>178.</b> How large is the toll of design software on world chip sales?</summary>

0.8% to 1.6% for the software alone, in two quarters of 2025 and 2026. It is a fine business, and a small one beside the chip makers. ([6.1](../part-6-synthesis/6.1-value-capture.md))

</details>

<details><summary><b>179.</b> Why does useful inference software earn so little by itself?</summary>

It makes chips, clouds and models more useful. Those who sell these pay for it and give it away. ([6.1](../part-6-synthesis/6.1-value-capture.md))

</details>

<details><summary><b>180.</b> What do investors pay for one dollar of yearly sales at the makers of memory, and at Anthropic?</summary>

2.5 to 3 dollars, and 30, at the pace of the last quarter. ([6.1](../part-6-synthesis/6.1-value-capture.md))

</details>

<details><summary><b>181.</b> Where is the comparison with design software wrong?</summary>

At the gate. A chip must pass the checking tools. An engine can be tried on a tenth of the traffic while the old one runs. ([6.1](../part-6-synthesis/6.1-value-capture.md))

</details>

<details><summary><b>182.</b> Where do AI-written kernels win, and where do they lose?</summary>

They win against ordinary code and on new models. They lose where experts have polished for years, and on the newest instructions of a chip. ([6.2](../part-6-synthesis/6.2-ai-written-optimization.md))

</details>

<details><summary><b>183.</b> What is the scarce part of machine-written code?</summary>

Proof that it is right. In contests open to people and agents 18 of 20 leading kernels failed at least once on other inputs that the rules allow. ([6.2](../part-6-synthesis/6.2-ai-written-optimization.md))

</details>

<details><summary><b>184.</b> Who may use the best kernel writers of OpenAI and Anthropic?</summary>

Invited partners at OpenAI. Anthropic keeps its own inside and limits the skill in its public models. ([6.2](../part-6-synthesis/6.2-ai-written-optimization.md))

</details>

<details><summary><b>185.</b> What did five of the seven young tuning firms in our table do?</summary>

They now host models themselves. ([6.2](../part-6-synthesis/6.2-ai-written-optimization.md))

</details>

<details><summary><b>186.</b> What does FORTRAN teach about machine-written code?</summary>

Nearly as fast as the hand is enough. Eighteen months after its delivery it wrote more than half of all instructions on its computers. ([6.2](../part-6-synthesis/6.2-ai-written-optimization.md))

</details>

<details><summary><b>187.</b> What does ATLAS teach?</summary>

The best stays hand-made for long. In 2005 its purely machine-made code was behind the best hand-made code on nine of ten machines, on two of them by little. ([6.2](../part-6-synthesis/6.2-ai-written-optimization.md))

</details>

<details><summary><b>188.</b> What is left to sell when speed is cheap?</summary>

Machines and operation, the check, repairs over years, or the firm itself. ([6.2](../part-6-synthesis/6.2-ai-written-optimization.md))

</details>

<details><summary><b>189.</b> Name the three outcomes and the one cause of the scenarios to 2030.</summary>

The free engine wins. Chip makers win with their own software. A few labs take most of the money. The cause behind much of it: AI writes the engine. ([6.3](../part-6-synthesis/6.3-scenarios.md))

</details>

<details><summary><b>190.</b> Why does this repo give no probabilities for them?</summary>

We found public forecasts for single numbers, and none for the four scenarios. A made-up figure would only look exact. ([6.3](../part-6-synthesis/6.3-scenarios.md))

</details>

<details><summary><b>191.</b> Which number would show that the free engine has won?</summary>

The best private engine at most 1.2 times ahead at 300 to 450 tokens a second for each user, two quarters running, by the end of 2027. ([6.3](../part-6-synthesis/6.3-scenarios.md))

</details>

<details><summary><b>192.</b> Which number would show that NVIDIA's software still earns a premium?</summary>

A gross margin of 72 or more for the year to January 2028. Under 68 speaks against it. Memory prices move it, too. ([6.3](../part-6-synthesis/6.3-scenarios.md))

</details>

<details><summary><b>193.</b> What do older forecasts about AI teach?</summary>

On clean tests and in sales AI ran ahead of them. For other uses in the world the record is mixed and thin. ([6.3](../part-6-synthesis/6.3-scenarios.md))

</details>

<details><summary><b>194.</b> Why is 2027 a test for firms that rent out chips?</summary>

CoreWeave must repay or renew $10.97 billion of loans in that year. ([6.3](../part-6-synthesis/6.3-scenarios.md))

</details>

<details><summary><b>195.</b> What is the first question to ask a seller who claims a speed?</summary>

At what speed for each user, on which chip and against what? ([0.3](../part-0-start-here/0.3-reading-performance-claims.md))

</details>

<details><summary><b>196.</b> Which figure of a host is worth asking for first?</summary>

The share of its hours in which its chips make tokens that somebody pays for. ([6.4](../part-6-synthesis/6.4-diligence-questions.md))

</details>

<details><summary><b>197.</b> How sure is this repo about its nine answers?</summary>

Four have high confidence: time and money, techniques, history, frameworks. Each of these has one weaker part. Five have medium. ([6.5](../part-6-synthesis/6.5-nine-answers.md))

</details>

<details><summary><b>198.</b> Which layer matters most?</summary>

For a new model the engine. For very long texts the design of the model. With much shared text and many servers the cluster. The chip sets the ceiling. ([6.5](../part-6-synthesis/6.5-nine-answers.md))

</details>

<details><summary><b>199.</b> Which five things does nobody outside know?</summary>

Paid hours, the hosts' margins, the engines of the closed labs, quality over hours of work, and how much of a closed lab's price cut is lower cost. ([6.5](../part-6-synthesis/6.5-nine-answers.md))

</details>

<details><summary><b>200.</b> If you remember one rule about gains, which one?</summary>

Never multiply two of them. ([6.5](../part-6-synthesis/6.5-nine-answers.md))

</details>

## Related pages

- [Glossary](glossary.md) · [Fast path](fast-path.md) · [How to read a performance claim](../part-0-start-here/0.3-reading-performance-claims.md)
