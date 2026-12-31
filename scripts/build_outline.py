"""Write data/outline.yml: the full page list from section 3 of the build spec.

Edit the lists here (or outline.yml directly) when the plan changes; scripts/build_nav.py turns the
result into the contents tables. Existing `status` values in outline.yml are preserved.
"""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "outline.yml"
P = []


def add(pid, part, kind, title, path, words, session):
    P.append(dict(id=pid, part=part, type=kind, title=title, path=path, target_words=words,
                  session=session, status="planned"))


d = "docs/part-0-start-here/"
add("0.1", 0, "page", "The one-page map", d + "0.1-one-page-map.md", 1500, 2)
add("0.2", 0, "page", "The life of one request", d + "0.2-life-of-one-request.md", 2000, 2)
add("0.3", 0, "page", "How to read a performance claim", d + "0.3-reading-performance-claims.md", 2000, 2)
d = "docs/part-1-foundations/"
for pid, t, s in [("1.1", "Prefill and decode", "prefill-and-decode"),
                  ("1.2", "Memory, bandwidth and the roofline", "memory-bandwidth-roofline"),
                  ("1.3", "The KV cache", "kv-cache"),
                  ("1.4", "Batching and the speed-against-cost curve", "batching-speed-cost"),
                  ("1.5", "Workloads", "workloads")]:
    add(pid, 1, "page", t, f"{d}{pid}-{s}.md", 1900, 2)

d = "docs/part-2-techniques/"
add("2.0", 2, "history", "How inference got fast: a history", d + "2.00-history.md", 4500, 2)
cards = [("2.1", "Kernels, compilers and graph optimization", "kernels-compilers-graph"),
         ("2.2", "Efficient attention designs", "efficient-attention"),
         ("2.3", "Prefix caching and cache reuse", "prefix-caching"),
         ("2.4", "KV cache compression", "kv-cache-compression"),
         ("2.5", "KV cache offloading and storage tiers", "kv-cache-offloading"),
         ("2.6", "Quantization and number formats", "quantization"),
         ("2.7", "Speculative decoding and multi-token prediction", "speculative-decoding"),
         ("2.8", "Splitting prefill from decode", "prefill-decode-split"),
         ("2.9", "Serving mixture-of-experts models", "moe-serving"),
         ("2.10", "Parallelism and rack-scale serving", "parallelism-rack-scale"),
         ("2.11", "Scheduling and cache-aware routing", "scheduling-routing"),
         ("2.12", "Model routing, cascades and smaller models", "model-routing-cascades"),
         ("2.13", "Pruning, sparsity and distillation", "pruning-sparsity-distillation"),
         ("2.14", "Multimodal and media generation", "multimodal-media"),
         ("2.15", "Structured output, tool calls and agent-specific optimization", "structured-output-agents"),
         ("2.16", "AI-written inference software", "ai-written-inference")]
for pid, t, s in cards:
    n = int(pid.split(".")[1])
    ses = 1 if n == 7 else 3 if n <= 8 else 4
    add(pid, 2, "technique_card", t, f"{d}cards/2.{n:02d}-{s}.md", 2800, ses)
add("2.17", 2, "synthesis", "How techniques combine", d + "2.17-how-techniques-combine.md", 3000, 4)
bt = ["Shrinking attention memory", "Continuous batching (Orca)", "FlashAttention",
      "PagedAttention and the birth of vLLM", "Speculative decoding, from first papers to multi-token prediction",
      "Low-precision inference, from 8-bit to 4-bit", "RadixAttention and the price of a cached token",
      "Splitting prefill from decode (Splitwise, DistServe)", "The cache as the center of the system (Mooncake)",
      "Serving giant mixture-of-experts models", "Reasoning models and agents", "AI systems that write inference code"]
slugs = ["attention-memory", "continuous-batching", "flashattention", "pagedattention", "speculative-decoding",
         "low-precision", "radixattention", "prefill-decode-split", "mooncake", "giant-moe", "reasoning-agents",
         "ai-written-code"]
for i, (t, s) in enumerate(zip(bt, slugs), 1):
    add(f"2.18.{i}", 2, "breakthrough", t, f"{d}breakthroughs/{i:02d}-{s}.md", 1200, 5)
cs = [("Character.AI: redesigning the model and cache", "character-ai"),
      ("DeepSeek: the V3/R1 inference system", "deepseek-inference-system"),
      ("Moonshot (Kimi): Mooncake", "moonshot-mooncake"),
      ("Cursor and Fireworks: speculative edits", "cursor-fireworks-speculative-edits"),
      ("Prompt caching at API providers", "prompt-caching-pricing"),
      ("Coding-agent traffic", "coding-agent-traffic"),
      ("vLLM and SGLang on rack-scale systems", "rack-scale-vllm-sglang"),
      ("A production engine migration", "engine-migration"),
      ("When optimization goes wrong: three infrastructure bugs", "when-optimization-goes-wrong"),
      ("Same model, different answers", "same-model-different-answers")]
for i, (t, s) in enumerate(cs, 1):
    add(f"2.19.{i}", 2, "case_study", t, f"{d}case-studies/{i:02d}-{s}.md", 1500, 1 if i == 2 else 5)

d = "docs/part-3-frameworks/"
add("3.0", 3, "history", "How inference software developed", d + "3.00-history.md", 4000, 6)
for n, (t, s) in enumerate([("vLLM", "vllm"), ("SGLang", "sglang"), ("TensorRT-LLM", "tensorrt-llm"),
                            ("NVIDIA Dynamo", "nvidia-dynamo"), ("llm-d and Kubernetes-based serving", "llm-d"),
                            ("The cache layer: LMCache, Mooncake and others", "cache-layer"),
                            ("llama.cpp, ggml and the local stack", "llama-cpp-local")], 1):
    add(f"3.{n}", 3, "framework_deep_dive", t, f"{d}deep-dives/3.{n:02d}-{s}.md", 3000, 1 if n == 1 else 6)
for n, (t, s) in enumerate([("Compilers and graph optimization", "compilers"), ("Kernels and kernel languages", "kernels"),
                            ("Optimization toolkits", "toolkits"), ("Orchestration and routing", "orchestration-routing"),
                            ("Structured output and agent runtimes", "structured-output-runtimes"),
                            ("Media and multimodal frameworks", "media-frameworks"),
                            ("One framework, many chips", "one-framework-many-chips")], 8):
    add(f"3.{n}", 3, "layer_chapter", t, f"{d}layers/3.{n:02d}-{s}.md", 2000, 7)
add("3.15", 3, "page", "Framework comparison and selection guide", d + "3.15-comparison-guide.md", 2500, 7)
add("3.16", 3, "page", "Measuring and debugging performance", d + "3.16-measuring-performance.md", 2500, 7)
add("3.17", 3, "page", "Build a tiny inference engine", d + "3.17-tiny-engine.md", 3000, 6)
add("3.18", 3, "long_page", "Hardware in one short chapter", d + "3.18-hardware.md", 4000, 7)
for i, (t, s) in enumerate([("vLLM: from university project to serving engine", "vllm-history"),
                            ("SGLang: from prompt language to serving engine", "sglang-history"),
                            ("Hugging Face TGI: from leader to maintenance mode", "tgi-maintenance"),
                            ("TensorRT-LLM and Dynamo: why NVIDIA opened up", "nvidia-opens-software"),
                            ("Supporting a new model on release day", "day-zero-support"),
                            ("ROCm and AMD: closing the software gap", "rocm-amd")], 1):
    add(f"3.19.{i}", 3, "case_study", t, f"{d}case-studies/{i:02d}-{s}.md", 1500, 7)

d = "docs/part-4-companies/"
add("4.0", 4, "industry_history", "How the industry formed", d + "4.00-history.md", 4000, 8)
add("4.1", 4, "market_map", "Market map and 12 category briefs", d + "4.01-market-map.md", 6000, 8)
add("4.2", 4, "database", "The company database", d + "4.02-database.md", 500, 8)
for i, (t, s) in enumerate([("Baseten", "baseten"), ("Fireworks AI", "fireworks-ai"), ("Together AI", "together-ai"),
                            ("Modal", "modal"), ("fal", "fal"), ("DeepInfra", "deepinfra"),
                            ("Inferact (vLLM)", "inferact"), ("RadixArk (SGLang)", "radixark"),
                            ("Tensormesh (LMCache)", "tensormesh"), ("Modular", "modular"), ("Gimlet Labs", "gimlet-labs"),
                            ("Anyscale (Ray)", "anyscale"), ("Red Hat inference (Neural Magic, llm-d)", "red-hat"),
                            ("NVIDIA's inference software business", "nvidia"),
                            ("SiliconFlow", "siliconflow"), ("OpenRouter (the wild card)", "openrouter")], 1):
    add(f"4.3.{i}", 4, "company_deep_dive", t, f"{d}deep-dives/{s}.md", 1800, 1 if i == 1 else 8 if i <= 9 else 9)
add("4.4", 4, "profile_index", "Thirty-five short profiles", d + "profiles/README.md", 600, 9)
for i, (t, s, n) in enumerate([("Chip makers judged by their software", "chip-makers", 8), ("Large clouds and GPU clouds", "clouds", 6),
                               ("Token sellers and platforms", "platforms", 6), ("Agents, gateways and local programs", "agents-gateways-local", 5),
                               ("Pictures, video and voice", "media-and-voice", 5), ("Smaller models, faster kernels, shelves for notes", "optimizers-and-stores", 5)], 1):
    add(f"4.4.{i}", 4, "profiles", t, f"{d}profiles/{i:02d}-{s}.md", 300 * n, 9)
for i, (t, s) in enumerate([("Baseten, Fireworks and Together", "baseten-fireworks-together"),
                            ("Modal and other serverless platforms", "serverless-platforms"),
                            ("vLLM with Inferact, and SGLang with RadixArk", "inferact-radixark"),
                            ("Private engines against open-source engines", "private-vs-open-engines"),
                            ("fal and other media-inference providers", "media-inference")], 1):
    add(f"4.5.{i}", 4, "comparison", t, f"{d}comparisons/{i:02d}-{s}.md", 900, 9)
for i, (t, s) in enumerate([("How inference clouds reached very high valuations", "valuations"),
                            ("Turning an open-source engine into a company", "open-source-to-company"),
                            ("The compiler startups", "compiler-startups"),
                            ("Why chip makers buy inference software companies", "chip-makers-buy-software"),
                            ("A price war", "price-war"), ("One customer moved in-house, one moved out", "in-house-and-out"),
                            ("A lost lead", "lost-lead")], 1):
    add(f"4.6.{i}", 4, "business_case", t, f"{d}case-studies/{i:02d}-{s}.md", 900, 9)
add("4.7", 4, "page", "In-house teams", d + "4.07-in-house-teams.md", 2000, 9)
add("4.8", 4, "page", "Deals", d + "4.08-deals.md", 2000, 9)
add("4.9", 4, "page", "People and origins", d + "4.09-people-origins.md", 1500, 9)

d = "docs/part-5-economics/"
for pid, t, s in [("5.1", "Cost per token from first principles", "cost-per-token"), ("5.2", "Prices over time", "prices"),
                  ("5.3", "Where the margin goes", "margins"), ("5.4", "Business models", "business-models"),
                  ("5.5", "Demand", "demand"), ("5.6", "Build, rent or buy the tokens", "build-rent-buy")]:
    add(pid, 5, "page", t, f"{d}{pid}-{s}.md", 1300, 10)
d = "docs/part-6-synthesis/"
for pid, t, s in [("6.1", "Which layer captures value?", "value-capture"),
                  ("6.2", "What AI-written optimization changes", "ai-written-optimization"),
                  ("6.3", "Scenarios to 2030", "scenarios"), ("6.4", "One hundred diligence questions", "diligence-questions"),
                  ("6.5", "The nine answers on one page", "nine-answers")]:
    add(pid, 6, "page", t, f"{d}{pid}-{s}.md", 1400, 10)
d = "docs/reference/"
for pid, t, s, w, ses in [("R.1", "Glossary", "glossary", 0, 10), ("R.2", "Sixty key papers", "key-papers", 0, 10),
                          ("R.3", "Master timeline", "master-timeline", 0, 10),
                          ("R.4", "Conversation guide", "conversation-guide", 0, 10), ("R.5", "Fast path", "fast-path", 0, 10),
                          ("R.6", "Flashcards", "flashcards", 0, 10)]:
    add(pid, 9, "reference", t, f"{d}{s}.md", w, ses)

if OUT.exists():
    old = {p["id"]: p.get("status") for p in yaml.safe_load(OUT.read_text())["pages"]}
    for p in P:
        p["status"] = old.get(p["id"]) or "planned"
parts = {0: "Start here", 1: "Foundations", 2: "Optimization techniques", 3: "Frameworks and software systems",
         4: "Company landscape", 5: "Economics", 6: "Synthesis", 9: "Reference"}
OUT.write_text("# Page list for the whole repo. Generated by scripts/build_outline.py; only `status` is edited by hand.\n"
               "# status: planned | draft | sample | final\n"
               + yaml.safe_dump(dict(parts=parts, pages=P), sort_keys=False, allow_unicode=True, width=140))
print(len(P), "pages;", sum(p["target_words"] for p in P), "target words;",
      {k: sum(p["target_words"] for p in P if p["part"] == k) for k in parts})
