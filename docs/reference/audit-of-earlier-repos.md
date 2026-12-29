# Audit of the earlier repositories

Seven earlier repositories cover some of the same ground. This repo links to them instead of repeating them, but only after checking. This page records what was checked, what was wrong, and what has gone out of date. **The earlier repositories were read only. Nothing in them was changed.**

**Status, 29 December 2026: 117 of the 123 pages in the two inference repositories were read in full. The six not read are interview-question pages. The other five repositories were checked selectively.**

## Result

<!-- overview:start -->
| Repository | Pages checked | Safe to link | With notes | Do not link | Errors | Outdated | No source found |
|---|---|---|---|---|---|---|---|
| `ai_inference_claude` | 96 | 16 | 65 | 15 | 135 | 36 | 20 |
| `vllm_sglang_claude` | 21 | 0 | 13 | 8 | 120 | 58 | 24 |
| `model_quantization_claude` | 7 | 2 | 4 | 1 | 7 | 0 | 3 |
| `ML_AI_Algorithm_Calude_Sonet_5` | 6 | 4 | 2 | 0 | 9 | 1 | 2 |
| `datacenter_networking_claude` | 5 | 1 | 3 | 1 | 3 | 3 | 4 |
| `nvidia_deep_dive_claude` | 6 | 4 | 2 | 0 | 5 | 0 | 1 |
| `custom_asic_claude_opus` | 6 | 0 | 1 | 5 | 10 | 2 | 2 |
| **Total** | **147** | **27** | **90** | **30** | **289** | **100** | **56** |
<!-- overview:end -->

"With notes" means the page is worth reading if you keep its last column in mind. "No source found" means we could not confirm a claim. It does not mean the claim is false.

**Why so many?** Both inference repositories were written in June 2026 without source links, although many pages name a paper and its arXiv number. Their explanations are mostly sound, and their numbers are not reliable. The errors cluster in quoted results, settings and hardware figures. The totals count places, not separate mistakes: one error that appears in three pages counts three times. Every finding is in [`data/audit_findings.csv`](../../data/audit_findings.csv), and every page verdict in [`data/audit_pages.csv`](../../data/audit_pages.csv).

## Mistakes that repeat across pages

If you remember one part of this audit, make it this list.

| # | The older pages say | What we found | Source |
|---|---|---|---|
| 1 | Orca gives 2 to 4 times, or vLLM is 2 to 4 times faster than Hugging Face | Orca reports 36.9 times over FasterTransformer. vLLM's 2 to 4 times is against FasterTransformer and Orca | [Orca](https://www.usenix.org/system/files/osdi22-yu.pdf), [vLLM](https://arxiv.org/abs/2309.06180) |
| 2 | Sarathi-Serve cuts the slowest waits by 2.6 to 5 times | Its headline is 2.6 to 5.6 times more *capacity* under a delay limit | [arXiv 2403.02310](https://arxiv.org/abs/2403.02310) |
| 3 | Mixture-of-experts models do more arithmetic for each byte | They read less and split the batch, so each expert sees fewer tokens. They need larger batches | [DeepSeek, day 6](https://github.com/deepseek-ai/open-infra-index) |
| 4 | Experts must stay inside one group of fast links; DeepSeek used 128 GPUs and DualPipe | DeepSeek serves across machines: 32 GPUs to read and 144 to write. DualPipe is a training method | Same |
| 5 | Only SGLang reuses branching prompts; vLLM reuses only one straight opening | Both match exact openings, block by block, and both reuse branches | [vLLM design notes](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/design/prefix_caching.md) |
| 6 | Compressing the cache breaks reuse | Matching uses fingerprints of the tokens, not of the stored numbers | Same |
| 7 | Lower SGLang's `--mem-fraction-static` to get more cache | Raise it. The setting covers the weights *plus* the cache | SGLang 1.0.1 source |
| 8 | FlashAttention makes memory traffic grow in a straight line | Traffic still grows with the square of the length, up to nine times less of it. Memory *use* grows in a straight line | [arXiv 2205.14135](https://arxiv.org/abs/2205.14135) |
| 9 | Each chip generation widens the gap between arithmetic and memory | True from A100 to H100. Not from H100 to B200 at equal precision | [Page 1.2](../part-1-foundations/1.2-memory-bandwidth-roofline.md) |
| 10 | Speculative decoding fails on code | Code is usually its best case | [arXiv 2503.01840](https://arxiv.org/abs/2503.01840) |
| 11 | TensorRT-LLM works by compiling an engine and is closed | It is open. PyTorch became the default in September 2025, and the compiler path was removed in November 2026 | [Release notes](https://nvidia.github.io/TensorRT-LLM/release-notes.html) |
| 12 | Hugging Face TGI is a sensible default | In maintenance mode since 11 December 2025 | [Project page](https://github.com/huggingface/text-generation-inference) |
| 13 | Splitting reading from writing cuts cost 2 to 3 times | We found no source. The claim appears in five chapters | None |

Rows 1 to 10 were wrong when written. Rows 11 and 12 were already out of date in June 2026.

**Settings that no longer exist in vLLM** still appear in many chapters: `--num-scheduler-steps`, `--speculative-model`, `--swap-space`, `--preemption-mode` and the `guided_*` options. Alerts built on `vllm:gpu_cache_usage_perc` stay silent, because the measure is now called `vllm:kv_cache_usage_perc`.

## Which pages to read

Links open the current version of each older page.

<!-- pages:start -->
<details><summary><code>ai_inference_claude</code>: 96 pages</summary>

| Page | Link? | Read it for | Do not rely on |
|---|---|---|---|
| [00\_inference\_vs\_training](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/00_fundamentals/00_inference_vs_training.md) | With notes | Why decode is limited by memory speed; ridge arithmetic | A100 to H100 "doubled"; MoE raises intensity; measured tok/s table |
| [01\_autoregressive\_decoding](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/00_fundamentals/01_autoregressive_decoding.md) | With notes | Decode ceiling formula; sampling methods | Measured tok/s table; vLLM beam search detail |
| [02\_prefill\_vs\_decode\_phases](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/00_fundamentals/02_prefill_vs_decode_phases.md) | With notes | The two phases, TTFT and ITL, interference | Sarathi and DistServe multiples; tens of GB/s of KV |
| [03\_memory\_bandwidth\_bound\_compute](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/00_fundamentals/03_memory_bandwidth_bound_compute.md) | With notes | Ridge points for A100, H100, H200; AI = 2B/bytes | B200 row; breakeven batch "lower in FP8" |
| [04\_roofline\_model\_for\_llm](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/00_fundamentals/04_roofline_model_for_llm.md) | With notes | How to draw the roofline; matmul worked examples | Attention intensity of 2; "just left of ridge" |
| [05\_transformer\_inference\_walkthrough](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/00_fundamentals/05_transformer_inference_walkthrough.md) | With notes | Byte count for one Llama-3-8B decode step | Attention intensity of 2; FFN 85% share |
| [06\_key\_metrics\_latency\_throughput\_cost](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/00_fundamentals/06_key_metrics_latency_throughput_cost.md) | Yes | Metric definitions, goodput, Little's Law | Latency targets, which carry no source |
| [00\_gpu\_architecture\_for\_inference](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/01_hardware/00_gpu_architecture_for_inference.md) | With notes | Utilization versus useful FLOPs; warps and SMs | B200 memory; "gap widens each generation" |
| `ai-inference-db/01_hardware/01_memory_hierarchy_HBM_SRAM.md` | **No** |  | FlashAttention formula, 100x SRAM gap, bandwidth-wall trend, energy multiple |
| [02\_nvidia\_h100\_b200\_architecture](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/01_hardware/02_nvidia_h100_b200_architecture.md) | With notes | H100 and H200 specs; FP8 formats | B200/GB200 memory; GB200 FLOPs; any "newest" claim |
| [03\_interconnects\_nvlink\_infiniband](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/01_hardware/03_interconnects_nvlink_infiniband.md) | With notes | Which parallelism needs which link; all-reduce volume | 20x NVLink gap; expert all-to-all formula; KV rate |
| `ai-inference-db/01_hardware/04_alternative_accelerators.md` | **No** |  | MI300X ranking, Groq latency, Cerebras one-wafer claim, market status |
| `ai-inference-db/01_hardware/05_hardware_selection_decision_framework.md` | **No** |  | Capacity formula; H200 over B200 for decode |
| [06\_tco\_and\_cost\_modeling](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/01_hardware/06_tco_and_cost_modeling.md) | With notes | Cost per token formula; utilization effect; depreciation sum | B200 price; purchase prices; server power range |
| [00\_kv\_cache\_fundamentals](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/02_kv_cache/00_kv_cache_fundamentals.md) | With notes | KV size formula, Llama-3 table, weights crossover | Max-batch formula; hundreds of GB per request |
| [01\_paged\_attention\_vllm](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/02_kv_cache/01_paged_attention_vllm.md) | With notes | The paging idea; 60 to 80% waste to under 4% | Hugging Face baseline; swap advice; vLLM settings |
| [02\_prefix\_caching\_and\_radix\_attention](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/02_kv_cache/02_prefix_caching_and_radix_attention.md) | With notes | What prefix caching saves; stable text first | vLLM versus RadixAttention contrast; quantized-block mismatch |
| [03\_kv\_cache\_compression](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/02_kv_cache/03_kv_cache_compression.md) | Yes | StreamingLLM, H2O, SnapKV, PyramidKV ideas and risks | Quality labels ("small loss") without numbers |
| [04\_kv\_cache\_offloading](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/02_kv_cache/04_kv_cache_offloading.md) | With notes | Load times: 0.4 ms HBM, 20 ms PCIe, 180 ms NVMe | Swap versus recompute rule; swap\_space; paper credit |
| [05\_cross\_request\_kv\_sharing](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/02_kv_cache/05_cross_request_kv_sharing.md) | With notes | Sharing blocks, routing, privacy risk | Prompt Cache accuracy at other positions |
| [00\_static\_vs\_continuous\_batching](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/03_batching_and_scheduling/00_static_vs_continuous_batching.md) | With notes | Why static batching wastes slots; mean over max | 2 to 4x credited to Orca; "requires paging"; TGI |
| [01\_iteration\_level\_scheduling](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/03_batching_and_scheduling/01_iteration_level_scheduling.md) | With notes | What the scheduler does each step; token budget | Swap advice; two SGLang schedulers; vLLM versus SGLang |
| [02\_chunked\_prefill](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/03_batching_and_scheduling/02_chunked_prefill.md) | With notes | How chunking bounds step time; chunk-size trade | 8k prefill in tens of ms; Sarathi multiple |
| [03\_prefill\_decode\_disaggregation](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/03_batching_and_scheduling/03_prefill_decode_disaggregation.md) | With notes | P/D ratio formula; when to split | DistServe range; transfer as long as prefill; KV rate |
| [04\_request\_scheduling\_policies](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/03_batching_and_scheduling/04_request_scheduling_policies.md) | With notes | FCFS, shortest-job-first, queue ideas, starvation | S3 attribution; FastServe queue entry |
| [05\_multi\_priority\_and\_SLA\_scheduling](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/03_batching_and_scheduling/05_multi_priority_and_SLA_scheduling.md) | Yes | Priority, fair shares, backfill | Swap long victims; example SLO numbers |
| [00\_tensor\_parallelism](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/04_parallelism/00_tensor_parallelism.md) | With notes | Two all-reduces per block; why TP cuts decode time | 20x link gap; FP8 communication claim |
| [01\_pipeline\_parallelism](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/04_parallelism/01_pipeline_parallelism.md) | Yes | Pipeline bubble formula; TP inside, PP across nodes | Nothing specific; no numbers are measured |
| [02\_sequence\_parallelism](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/04_parallelism/02_sequence_parallelism.md) | With notes | Ulysses versus ring attention | Engine support statement |
| [03\_data\_parallelism\_for\_serving](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/04_parallelism/03_data_parallelism_for_serving.md) | Yes | Replicas, routing, replica count | 30 to 60 s load time; MoE replicas are not independent |
| `ai-inference-db/04_parallelism/04_expert_parallelism_MoE.md` | **No** |  | MoE intensity, cross-node EP rule, DeepSeek serving setup, token dropping |
| [05\_parallelism\_strategy\_selection](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/04_parallelism/05_parallelism_strategy_selection.md) | With notes | Order of decisions: fit, latency, throughput | Rule that EP never crosses nodes |
| [00\_quantization\_fundamentals](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/05_quantization/00_quantization_fundamentals.md) | Yes | Formats, scale and zero-point, granularity | Speedup column; FP4 row |
| [01\_post\_training\_quantization](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/05_quantization/01_post_training_quantization.md) | With notes | How GPTQ, AWQ, SmoothQuant work | SmoothQuant 1.5 to 2x; Marlin citation |
| [02\_weight\_only\_quantization](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/05_quantization/02_weight_only_quantization.md) | With notes | Why INT4 weights speed decode, not prefill | 3 to 4x as a general gain; "default choice" |
| [03\_activation\_quantization\_challenges](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/05_quantization/03_activation_quantization_challenges.md) | With notes | Outlier problem and four families of fixes | LLM.int8() speedup; 10 to 100x outliers |
| [04\_fp8\_inference\_h100](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/05_quantization/04_fp8_inference_h100.md) | With notes | E4M3 and E5M2; why FP8 helps both phases | Delayed scaling for inference and its failure stories |
| [05\_kv\_cache\_quantization](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/05_quantization/05_kv_cache_quantization.md) | With notes | Why keys and values need different scales | 80 GB example; prefix-cache claim; KIVI bits |
| [06\_quantization\_aware\_training](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/05_quantization/06_quantization_aware_training.md) | With notes | Straight-through estimator; training with fake quantization | "Not worth it" for INT4 |
| [00\_cuda\_kernel\_basics\_for\_inference](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/06_kernel_optimization/00_cuda_kernel_basics_for_inference.md) | With notes | Blocks, warps, coalescing, launch overhead | 100x SRAM multiple; table multiples |
| [01\_flash\_attention\_deep\_dive](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/06_kernel_optimization/01_flash_attention_deep_dive.md) | With notes | IO formula, online softmax idea, FA-1 to FA-3 | FA-4 as future; missing final divide |
| [02\_fused\_kernels\_and\_operator\_fusion](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/06_kernel_optimization/02_fused_kernels_and_operator_fusion.md) | With notes | Why fusing small steps saves memory trips | CUDA graphs "decode only" |
| [03\_custom\_cuda\_kernels\_gemm](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/06_kernel_optimization/03_custom_cuda_kernels_gemm.md) | Yes | Tiling; prefill versus decode matrix work | Marlin citation; no measured numbers |
| `ai-inference-db/06_kernel_optimization/04_triton_for_inference.md` | **No** |  | FlashAttention-2 in Triton, 10 to 20% gap, SGLang kernels |
| [05\_kernel\_profiling\_and\_benchmarking](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/06_kernel_optimization/05_kernel_profiling_and_benchmarking.md) | Yes | Profiling workflow; lock clocks, warm up | ncu --set roofline flag name |
| [00\_speculative\_decoding\_fundamentals](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/07_speculative_decoding/00_speculative_decoding_fundamentals.md) | With notes | Draft-verify loop, acceptance rule, correct speedup formula | The 0.5 acceptance rule; no gain at production batch sizes |
| [01\_draft\_model\_selection](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/07_speculative_decoding/01_draft_model_selection.md) | With notes | How draft quality and draft cost trade off | Claims that drafts fail on code; speedup table without conditions |
| [02\_speculative\_decoding\_variants](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/07_speculative_decoding/02_speculative_decoding_variants.md) | With notes | Chain versus tree versus retrieval drafting | EAGLE-3 description; REST speedup; engine support list |
| [03\_medusa\_and\_hydra\_heads](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/07_speculative_decoding/03_medusa_and_hydra_heads.md) | With notes | How extra heads draft without a second model | Exactness of Medusa; Hydra speedup; vLLM support |
| [04\_lookahead\_and\_jacobi\_decoding](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/07_speculative_decoding/04_lookahead_and_jacobi_decoding.md) | With notes | Decoding as a fixed point; lookahead n-gram pool | Sampling limits; the Song et al. reference |
| [05\_when\_speculative\_decoding\_fails](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/07_speculative_decoding/05_when_speculative_decoding_fails.md) | With notes | List of failure modes and what to measure | Code as a failure case; 4 to 16 batch crossover |
| [00\_serving\_system\_architecture](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/08_serving_frameworks/00_serving_system_architecture.md) | Yes | Four-layer anatomy of a serving engine | Swap-to-CPU preemption, already logged as gone from vLLM |
| `ai-inference-db/08_serving_frameworks/01_vllm_deep_dive.md` | **No** |  | Components, defaults, baseline of the 2 to 4x, LoRA lineage |
| [02\_sglang\_deep\_dive](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/08_serving_frameworks/02_sglang_deep_dive.md) | With notes | Why radix-tree reuse and overlapped scheduling help | Radix versus exact caching; cache-size advice; leadership claims |
| `ai-inference-db/08_serving_frameworks/03_tensorrt_llm_deep_dive.md` | **No** |  | Everything about compiled engines, rebuilds and the C++ runtime |
| [04\_triton\_inference\_server](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/08_serving_frameworks/04_triton_inference_server.md) | With notes | Triton server versus Triton language; multi-model serving | Its place in the NVIDIA stack; NIM and TensorRT-LLM links |
| `ai-inference-db/08_serving_frameworks/05_tgi_and_lmdeploy.md` | **No** |  | TGI recommendation; LMDeploy feature list |
| `ai-inference-db/08_serving_frameworks/06_framework_selection_matrix.md` | **No** |  | Matrix, decision tree and best-fit table |
| [00\_multi\_node\_serving](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/09_distributed_inference/00_multi_node_serving.md) | With notes | Matching parallelism to the network hierarchy | Expert parallelism limited to one node; 20x ratio |
| [01\_load\_balancing\_strategies](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/09_distributed_inference/01_load_balancing_strategies.md) | Yes | Cache hits versus even load, and hybrid routing | Product names and versions |
| [02\_disaggregated\_prefill\_decode\_systems](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/09_distributed_inference/02_disaggregated_prefill_decode_systems.md) | With notes | What Splitwise, DistServe and Mooncake each optimize | The 4 to 7x range |
| [03\_kv\_cache\_migration\_and\_transfer](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/09_distributed_inference/03_kv_cache_migration_and_transfer.md) | With notes | Size arithmetic for KV transfer over InfiniBand | What transfer overlaps with; NVLink time |
| [04\_heterogeneous\_cluster\_inference](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/09_distributed_inference/04_heterogeneous_cluster_inference.md) | With notes | Mixing GPU types across phases, not within a group | H200 result attributed to Splitwise |
| [05\_fault\_tolerance\_in\_serving](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/09_distributed_inference/05_fault_tolerance_in_serving.md) | With notes | What state is lost when a GPU fails | KV size of reasoning requests; hedging description |
| [00\_long\_context\_challenges](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/10_long_context/00_long_context_challenges.md) | With notes | Four separate long-context problems; KV arithmetic | All prefill times |
| [01\_attention\_complexity\_solutions](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/10_long_context/01_attention_complexity_solutions.md) | With notes | Map of attention alternatives | Data-dependent sparse attention as impractical |
| [02\_ring\_attention\_and\_context\_parallelism](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/10_long_context/02_ring_attention_and_context_parallelism.md) | With notes | How Ring Attention and Ulysses move data | What vLLM and SGLang implement; prefill in seconds |
| [03\_sparse\_and\_linear\_attention](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/10_long_context/03_sparse_and_linear_attention.md) | With notes | Linear attention and state-space models as constant state | Sparse attention coverage; missing DeepSeek Sparse Attention |
| [04\_retrieval\_augmented\_generation\_vs\_long\_context](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/10_long_context/04_retrieval_augmented_generation_vs_long_context.md) | With notes | Quality trade-offs between retrieval and long context | Prefill times; kilobytes versus gigabytes |
| `ai-inference-db/10_long_context/05_kv_cache_management_at_1M_tokens.md` | **No** |  | Multiplying GQA by MLA; StreamingLLM as a 1M-context tool |
| [00\_vision\_language\_model\_serving](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/11_multimodal_inference/00_vision_language_model_serving.md) | With notes | Why images become many prompt tokens | LLaVA version details |
| [01\_image\_encoding\_pipeline](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/11_multimodal_inference/01_image_encoding_pipeline.md) | Yes | Token count from image size, patches and tiles | Qualitative cost labels |
| [02\_multimodal\_batching\_challenges](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/11_multimodal_inference/02_multimodal_batching_challenges.md) | With notes | Why image prompts stall text requests | Encoder disaggregation as unsolved; padding-waste argument |
| [03\_video\_and\_audio\_inference](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/11_multimodal_inference/03_video_and_audio_inference.md) | Yes | Video as a long-context token budget problem | Nothing specific; page is general |
| `ai-inference-db/12_reasoning_model_inference/00_long_chain_of_thought_serving.md` | **No** |  | KV per request, input-output ratio, R1 example, TTFT claim |
| [01\_process\_reward\_model\_serving](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/12_reasoning_model_inference/01_process_reward_model_serving.md) | With notes | What a step-level verifier costs to serve | How central these models are in production |
| [02\_tree\_search\_and\_mcts\_serving](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/12_reasoning_model_inference/02_tree_search_and_mcts_serving.md) | With notes | Prefix sharing across search branches | AlphaCode as tree search; production relevance |
| [03\_dynamic\_compute\_allocation](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/12_reasoning_model_inference/03_dynamic_compute_allocation.md) | With notes | Matching thinking effort to difficulty | More compute always helping the hardest problems |
| [04\_thinking\_budget\_and\_inference\_time\_scaling](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/12_reasoning_model_inference/04_thinking_budget_and_inference_time_scaling.md) | Yes | Bigger model once versus smaller model many times | Accuracy trends without numbers |
| [00\_production\_serving\_architecture](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/13_production_systems/00_production_serving_architecture.md) | Yes | Request path from gateway to engine | 30 to 60 second cold start |
| [01\_observability\_and\_profiling](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/13_production_systems/01_observability_and_profiling.md) | Yes | What to measure at request, engine and GPU level | Nothing found wrong; few checkable claims |
| [02\_autoscaling\_and\_capacity\_planning](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/13_production_systems/02_autoscaling_and_capacity_planning.md) | With notes | Little's Law sizing example | GPU utilization failure story; 0.5 to 0.7 target |
| [03\_model\_routing\_and\_cascading](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/13_production_systems/03_model_routing_and_cascading.md) | Yes | Routing versus cascading, and cascade cost formula | Savings claims without numbers |
| [04\_multi\_tenant\_serving](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/13_production_systems/04_multi_tenant_serving.md) | With notes | Multi-LoRA arithmetic; prefix-cache privacy risk | LoRAX as part of vLLM; S-LoRA venue |
| [05\_cold\_start\_and\_model\_loading](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/13_production_systems/05_cold_start_and_model_loading.md) | With notes | Phases of a cold start and fixes for each | 30 to 60 second total; load time |
| [06\_SLO\_definition\_and\_enforcement](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/13_production_systems/06_SLO_definition_and_enforcement.md) | With notes | Goodput and percentile targets | TTFT as meaningless for reasoning models |
| `ai-inference-db/14_company_deep_dives/00_fireworks_ai.md` | **No** |  | Speed claims, FireFunction, company facts |
| [01\_together\_ai](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/14_company_deep_dives/01_together_ai.md) | With notes | How FlashAttention research links to the company | Company facts; FlashAttention-4 as future |
| [02\_groq\_lpu\_architecture](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/14_company_deep_dives/02_groq_lpu_architecture.md) | With notes | Why SRAM-only, compiler-scheduled chips are fast | Latency numbers, chip specs, models, company status |
| [03\_anyscale\_and\_ray\_serve](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/14_company_deep_dives/03_anyscale_and_ray_serve.md) | With notes | Orchestrator versus engine | Ray governance; corporate status |
| [04\_modal\_and\_serverless\_inference](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/14_company_deep_dives/04_modal_and_serverless_inference.md) | With notes | Why cold start decides serverless economics | Competitor list; company facts |
| `ai-inference-db/14_company_deep_dives/05_nvidia_triton_ecosystem.md` | **No** |  | Stack diagram, TensorRT-LLM and NIM roles |
| `ai-inference-db/14_company_deep_dives/06_openai_inference_platform.md` | **No** |  | Inferred internals; hardware; models |
| `ai-inference-db/14_company_deep_dives/07_company_comparison_matrix.md` | **No** |  | Matrix, leaders table, player list |
| [05\_paper\_deep\_dives](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/15_interview_prep/05_paper_deep_dives.md) | With notes | One-paragraph summaries of ten papers | FlashAttention formula; SGLang contributions; 4 to 7x |
| [INDEX](https://github.com/FrankHuang94/ai_inference_claude/blob/HEAD/ai-inference-db/INDEX.md) | With notes | Map of the database and its central idea | Company list; file count; not a sourced page |

</details>

<details><summary><code>vllm_sglang_claude</code>: 21 pages</summary>

| Page | Link? | Read it for | Do not rely on |
|---|---|---|---|
| [README](https://github.com/FrankHuang94/vllm_sglang_claude/blob/HEAD/README.md) | With notes | Contents table and glossary | XGrammar ownership; any claim that the pages are current |
| [01\_overview\_and\_landscape](https://github.com/FrankHuang94/vllm_sglang_claude/blob/HEAD/01_overview_and_landscape.md) | With notes | Roofline, KV-cache size formula and why batching pays | Landscape, provider list, governance, DeepSeek parallelism, price drivers |
| [02\_transformer\_inference\_fundamentals](https://github.com/FrankHuang94/vllm_sglang_claude/blob/HEAD/02_transformer_inference_fundamentals.md) | With notes | Attention variants, KV formulas, decode step walkthrough | Sections 3.3, 9.2, 15.1, 15.4, 26.1; KIVI; MLA percentages; vLLM flags |
| [03\_paged\_attention\_and\_vllm\_memory](https://github.com/FrankHuang94/vllm_sglang_claude/blob/HEAD/03_paged_attention_and_vllm_memory.md) | With notes | Why paging removes waste; worked memory budget in section 17 | V0 code paths, swap, hash-collision claim, paper result in 10.3, flags |
| [04\_vllm\_scheduler](https://github.com/FrankHuang94/vllm_sglang_claude/blob/HEAD/04_vllm_scheduler.md) | With notes | Continuous batching, queueing, admission example (section 27) | Sarathi and FastServe numbers, V0 decode-first claim, multi-step flags, metrics |
| [05\_vllm\_distributed\_inference](https://github.com/FrankHuang94/vllm_sglang_claude/blob/HEAD/05_vllm_distributed_inference.md) | With notes | Tensor and pipeline parallelism, all-reduce costs (sections 2-4, 13-16) | All DeepSeek, EP128 and DualPipe material; sequence parallelism; logit reduction |
| `06_vllm_model_support_and_quantization.md` | **No** |  | Flags, backends, speculative decoding, GGUF, speedup table |
| [07\_vllm\_serving\_and\_apis](https://github.com/FrankHuang94/vllm_sglang_claude/blob/HEAD/07_vllm_serving_and_apis.md) | With notes | Request life cycle, streaming, chat templates, cold start | guided\_\* fields, metric names, V1 process list, log variable, --task |
| [08\_sglang\_radix\_attention](https://github.com/FrankHuang94/vllm_sglang_claude/blob/HEAD/08_sglang_radix_attention.md) | With notes | Radix tree operations and the worked trace in section 13 | XGrammar authorship, --mem-fraction-static advice, structural batching, select, 10-30% lead |
| `09_sglang_architecture_and_internals.md` | **No** |  | Process layout, shared-memory numbers, DP attention, memory flag, default backend |
| [10\_attention\_kernels\_and\_hardware](https://github.com/FrankHuang94/vllm_sglang_claude/blob/HEAD/10_attention_kernels_and_hardware.md) | With notes | Online softmax derivation (section 13); decode roofline example (20.2) | FlashAttention IO, B200 and MI300X specs, default backend, 70B step time |
| `11_performance_benchmarking_and_tuning.md` | **No** |  | Sections 3.2, 3.3 and 24; engine flags; metric names; cost campaign |
| `12_speculative_decoding.md` | **No** |  | Speedup examples (already logged), flags, code names, draft-temperature advice |
| [13\_long\_context\_and\_memory\_optimization](https://github.com/FrankHuang94/vllm_sglang_claude/blob/HEAD/13_long_context_and_memory_optimization.md) | With notes | Memory budget (section 10) and decode slowdown at long context | StreamingLLM in vLLM, H2O result, sequence parallelism flags, BF16 read time |
| [14\_multimodal\_and\_embedding\_inference](https://github.com/FrankHuang94/vllm_sglang_claude/blob/HEAD/14_multimodal_and_embedding_inference.md) | With notes | Why embeddings differ from chat; image caching idea | LLaVA token counts, embedding timing, Pixtral design, flags |
| `15_advanced_features_and_research.md` | **No** |  | DeepSeek EP128 and DualPipe, Sarathi, KVSharer, FastServe, Groq numbers |
| `16_hardware_backends_and_deployment.md` | **No** |  | B200, L40S, GH200, A100 PCIe and Groq specs; cost example |
| `17_model_serving_frameworks_comparison.md` | **No** |  | TensorRT-LLM, TGI, Ollama and MLC-LLM descriptions; the feature table |
| [18\_lora\_and\_finetuned\_model\_serving](https://github.com/FrankHuang94/vllm_sglang_claude/blob/HEAD/18_lora_and_finetuned_model_serving.md) | With notes | Why many adapters can share one base model; tenant arithmetic | DoRA support; adapter sizes in sections 2.3 and 8 |
| [19\_production\_operations\_and\_reliability](https://github.com/FrankHuang94/vllm_sglang_claude/blob/HEAD/19_production_operations_and_reliability.md) | With notes | Draining, probes, cold-start scaling, load shedding, capacity example | Metric names, tenant isolation of prefix cache, 70-85% target |
| `20_business_market_and_ecosystem.md` | **No** |  | Governance, provider engines, prices, markups (partly already logged) |

</details>

<details><summary><code>model_quantization_claude</code>: 7 pages</summary>

| Page | Link? | Read it for | Do not rely on |
|---|---|---|---|
| [02-history](https://github.com/FrankHuang94/model_quantization_claude/blob/HEAD/sections/02-history.md) | With notes | Dated history of quantization, llama.cpp and GGUF from 2022 on | 2015 to 2021 half not audited; QuIP# as best or free |
| [04-precision-formats](https://github.com/FrankHuang94/model_quantization_claude/blob/HEAD/sections/04-precision-formats.md) | With notes | Number formats: INT, FP8, FP4, MX, NVFP4, GGUF bit packing | 4x token rate; illustrative accuracy-by-bit-width chart; Q4\_K\_M bits |
| [05-llm-methods](https://github.com/FrankHuang94/model_quantization_claude/blob/HEAD/sections/05-llm-methods.md) | With notes | GPTQ, AWQ, GGUF, KV-cache methods with published perplexity tables | Near-4x decode speed, 4x lower cost; QuIP# as best 2-bit method |
| [06-hw-sw-codesign](https://github.com/FrankHuang94/model_quantization_claude/blob/HEAD/sections/06-hw-sw-codesign.md) | With notes | How compilers map a quantized model onto edge chips; roofline | 4x latency gain; 8x from sparsity plus quantization |
| [08-apple](https://github.com/FrankHuang94/model_quantization_claude/blob/HEAD/sections/08-apple.md) | Yes | On-device inference: Apple 2-bit model, Core ML, MLX, flash-resident experts | Number formats inside the Neural Engine, which Apple does not publish |
| [15-standards-benchmarks](https://github.com/FrankHuang94/model_quantization_claude/blob/HEAD/sections/15-standards-benchmarks.md) | Yes | MLPerf mechanics, why TOPS misleads, measured phone and laptop speeds | Format shown as not stated for DGX Spark and Strix Halo |
| `sections/07-tradeoffs.md` | **No** |  | Rejected: charts are illustrative, repeats 4x decode claim, no source links |

</details>

<details><summary><code>ML_AI_Algorithm_Calude_Sonet_5</code>: 6 pages</summary>

| Page | Link? | Read it for | Do not rely on |
|---|---|---|---|
| [transformer-architecture](https://github.com/FrankHuang94/ML_AI_Algorithm_Calude_Sonet_5/blob/HEAD/docs/03-deep-learning-architectures/transformer-architecture.md) | Yes | Transformer basics from first principles | Rounding in the worked softmax example; no links, titles only |
| [mixture-of-experts](https://github.com/FrankHuang94/ML_AI_Algorithm_Calude_Sonet_5/blob/HEAD/docs/03-deep-learning-architectures/mixture-of-experts.md) | Yes | How mixture-of-experts models work; active versus total parameters | Qwen4-Max figures; LatentMoE first use |
| [kv-cache-and-attention-optimization](https://github.com/FrankHuang94/ML_AI_Algorithm_Calude_Sonet_5/blob/HEAD/docs/06-inference-optimization/kv-cache-and-attention-optimization.md) | Yes | KV cache, MQA, GQA, MLA, sparse and compressed attention | Vendor-reported DeepSeek-V4 savings as independent results |
| [serving-and-batching](https://github.com/FrankHuang94/ML_AI_Algorithm_Calude_Sonet_5/blob/HEAD/docs/06-inference-optimization/serving-and-batching.md) | Yes | Prefill, decode, batching, disaggregation, prefix caching in plain words | Any speed figure (none given); output longer than input for agents |
| [quantization](https://github.com/FrankHuang94/ML_AI_Algorithm_Calude_Sonet_5/blob/HEAD/docs/06-inference-optimization/quantization.md) | With notes | FP8, MXFP4 and NVFP4 explained; 4-bit training | GPTQ ordering, multiply-by-s sentence, INT4 ladder diagram |
| [speculative-decoding](https://github.com/FrankHuang94/ML_AI_Algorithm_Calude_Sonet_5/blob/HEAD/docs/06-inference-optimization/speculative-decoding.md) | With notes | Draft-and-verify idea; EAGLE and MTP drafters | Never slower; Medusa exactness; EAGLE-3 mechanism; origin dates |

</details>

<details><summary><code>datacenter_networking_claude</code>: 5 pages</summary>

| Page | Link? | Read it for | Do not rely on |
|---|---|---|---|
| [15\_ai\_networking\_and\_hpc\_fabric](https://github.com/FrankHuang94/datacenter_networking_claude/blob/HEAD/15_ai_networking_and_hpc_fabric.md) | With notes | Scale-up versus scale-out; vendor fabrics; MRC; inference networking | NVLink 6 at 3.6 TB/s; NVLS N-times; ICI generation comparison |
| [07\_infiniband\_deep\_dive](https://github.com/FrankHuang94/datacenter_networking_claude/blob/HEAD/07_infiniband_deep_dive.md) | With notes | InfiniBand mechanics, generations, SHARP | NVLink 6 at 3.6 TB/s; 65,536 endpoints; latency and market figures |
| [08\_rdma\_and\_roce](https://github.com/FrankHuang94/datacenter_networking_claude/blob/HEAD/08_rdma_and_roce.md) | Yes | RDMA, RoCE and collective libraries behind KV-cache transfers | NVMe-oF latency figures, no source |
| [06\_ethernet\_fundamentals\_and\_datacenter](https://github.com/FrankHuang94/datacenter_networking_claude/blob/HEAD/06_ethernet_fundamentals_and_datacenter.md) | With notes | Congestion control, Ultra Ethernet 1.1, scale-up Ethernet | First 120 lines not audited; market-share statements unsourced |
| `18_storage_networking.md` | **No** |  | Rejected: only one paragraph on KV-cache storage, no sources |

</details>

<details><summary><code>nvidia_deep_dive_claude</code>: 6 pages</summary>

| Page | Link? | Read it for | Do not rely on |
|---|---|---|---|
| [tensorrt-llm-and-dynamo](https://github.com/FrankHuang94/nvidia_deep_dive_claude/blob/HEAD/layers/11-inference-and-ai-software/tensorrt-llm-and-dynamo.md) | With notes | TensorRT, TensorRT-LLM, Dynamo, Dynamo-Triton, KV-cache tiers | Best-aggregated 2.5x claim; CVE version; speculation only at small batches |
| [software-gains-on-same-hardware](https://github.com/FrankHuang94/nvidia_deep_dive_claude/blob/HEAD/layers/11-inference-and-ai-software/software-gains-on-same-hardware.md) | Yes | MLPerf and vendor evidence of software gains on fixed GPUs | 70% utilization and price inputs, which are illustrative |
| [what-cuda-is](https://github.com/FrankHuang94/nvidia_deep_dive_claude/blob/HEAD/layers/09-cuda-and-system-software/what-cuda-is.md) | Yes | CUDA, PTX, kernels and how a matmul launches | 128 by 128 tile no-tail claim; closing question names one company |
| [the-memory-wall](https://github.com/FrankHuang94/nvidia_deep_dive_claude/blob/HEAD/layers/03-memory-packaging-supply-chain/the-memory-wall.md) | Yes | Why memory bandwidth caps decode; KV capacity arithmetic | Modeled ceilings as measured speeds; MI455X throughput estimate |
| [why-domain-size-matters](https://github.com/FrankHuang94/nvidia_deep_dive_claude/blob/HEAD/layers/05-scale-up-nvlink-nvswitch/why-domain-size-matters.md) | Yes | Why NVLink domain size matters for serving mixture-of-experts models | Torus bandwidth model; closing question names one company |
| [inference-startups](https://github.com/FrankHuang94/nvidia_deep_dive_claude/blob/HEAD/cross-cutting/15-competitive-landscape/inference-startups.md) | With notes | Cerebras, Groq, SambaNova and other design bets compared | Cerebras weight streaming for inference; private valuations; survival odds |

</details>

<details><summary><code>custom_asic_claude_opus</code>: 6 pages</summary>

| Page | Link? | Read it for | Do not rely on |
|---|---|---|---|
| [02\_google](https://github.com/FrankHuang94/custom_asic_claude_opus/blob/HEAD/04_customers_hyperscalers/02_google.md) | With notes | TPU v1 to v7 history, XLA, optical circuit switches | TPU v8 as future; 10x over v5p; sole external seller; deal sizes |
| `04_customers_hyperscalers/01_aws.md` | **No** |  | Trainium2 FP8, Trainium3 gain and fabric wrong; weak cost sources |
| `07_differentiation_matrix/03_chip_comparison_tables.md` | **No** |  | No links; wrong Maia 100, Trainium and precision rules; stops mid-2026 |
| `01_technology/05_compute_architecture.md` | **No** |  | No sources; precision table contradicted by vendor documentation |
| `04_customers_hyperscalers/05_openai_and_emerging.md` | **No** |  | Business page; Jalapeno node and memory unsourced; chip start-ups one line |
| `08_case_studies/01_project_rainier.md` | **No** |  | Outdated scale; training-only claim contradicted by Amazon; savings are guesses |

</details>
<!-- pages:end -->

## Serious findings

Medium and low findings are only in the data file.

<!-- high:start -->
<details><summary><code>ai_inference_claude</code>: 62 serious findings</summary>

| Id | Page | Kind | It says | What we found | Source |
|---|---|---|---|---|---|
| AII-002 | `(several pages)` | outdated | Scheduler in vllm/core/scheduler.py with a swapped queue; --preemption-mode swap | V0 engine deleted in v0.11.0 (4 October 2025). Swapping is gone; evicted requests are computed again | [link](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/usage/v1_guide.md) |
| AII-008 | `00_inference_vs_training` | error | A100 to H100: FP16 FLOPs about doubled, bandwidth 2.0 to 3.35 TB/s; decode rose 1.6x, "not 2x" | FP16 rose 3.2x (312 to 989 TFLOPS dense). Bandwidth rose 1.64x (2.04 to 3.35 TB/s). The gap is twice as wide as stated, so the point is stronger | [link](https://www.nvidia.com/en-us/data-center/a100/) |
| AII-009 | `00_inference_vs_training` | error | MoE raises arithmetic intensity, like batching and speculation | MoE cuts bytes and FLOPs per token together. Each expert sees only part of the batch (8/256 in DeepSeek-V3), so intensity falls at a given batch. DeepSeek says MoE needs an "extremely large" batch | [link](https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md) |
| AII-014 | `02_prefill_vs_decode_phases` | unverified | Sarathi-Serve gives up to 3 to 5x lower P99 ITL than vLLM | Abstract claims serving capacity under a tail-latency limit: 2.6x (Mistral-7B, 1 A100), 3.7x (Yi-34B, 2 A100), 5.6x (Falcon-180B). No such P99 headline against vLLM found | [link](https://arxiv.org/abs/2403.02310) |
| AII-018 | `03_memory_bandwidth_bound_compute` | error | B200: about 2.2 to 2.5 PFLOP/s FP8 (sparse higher) | That is the FP16 figure. Dense per GPU: FP16 2.25, FP8 4.5, FP4 9 PFLOPS (HGX B200 lists 36, 72 and 144 sparse for 8 GPUs) | [link](https://www.nvidia.com/en-us/data-center/hgx/) |
| AII-019 | `03_memory_bandwidth_bound_compute` | error | Breakeven batch is about equal to the ridge, "lower in FP8"; FP8 makes more work memory-bound | Page's own formula is AI = 2B/bytes. With FP8 weights and FP8 math the ridge doubles and AI doubles: 591/2 = 295, same batch. Only FP8 weights with FP16 math lowers it (148) | [link](https://www.nvidia.com/en-us/data-center/h100/) |
| AII-021 | `04_roofline_model_for_llm` | error | Attention at decode: bytes = 2hSd, so AI is about 2 FLOPs/byte | 2hSd counts numbers, not bytes. In FP16 bytes = 4hSd, so AI = 1 with full heads. With GQA it is heads / KV heads: 4 for Llama-3-8B | [link](https://arxiv.org/abs/2305.13245) |
| AII-027 | `00_gpu_architecture_for_inference` | error | The FLOP-to-bandwidth gap widens each generation | Not H100 to B200 at equal precision: FP16 and FP8 rose 2.27x, bandwidth 2.39x (3.35 to 8 TB/s). FP16 ridge went from 295 to 281. Only FP4 widens it | [link](https://www.nvidia.com/en-us/data-center/hgx/) |
| AII-028 | `01_memory_hierarchy_HBM_SRAM` | error | FLOPs roughly double each generation while bandwidth grows more slowly | A100 to H100: FP16 3.2x, bandwidth 1.64x. H100 to B200: FP16/FP8 2.27x, bandwidth 2.39x. The wall widened once, then held at equal precision | [link](https://www.nvidia.com/en-us/data-center/hgx/) |
| AII-029 | `01_memory_hierarchy_HBM_SRAM` | error | HBM is about 100x slower than SRAM | FlashAttention paper: A100 SRAM about 19 TB/s against HBM 1.5 to 2.0 TB/s, about 10x | [link](https://arxiv.org/abs/2205.14135) |
| AII-030 | `01_memory_hierarchy_HBM_SRAM` | error | FlashAttention HBM accesses are O(Nd + N^2/M), then "N^2 d / M" (two different formulas) | Standard: Theta(Nd + N^2). FlashAttention: Theta(N^2 d^2 / M), d = head dimension, M = SRAM size. File 06/01 has it right | [link](https://arxiv.org/abs/2205.14135) |
| AII-037 | `03_interconnects_nvlink_infiniband` | error | InfiniBand (50 GB/s) is about 20x slower than NVLink (900 GB/s); PCIe 5 is 64 GB/s | Mixed units. 900 GB/s is both directions added; 50 and 64 are one direction. Like for like: NVLink 4 is 450 GB/s each way, 9x one NDR card, 7x PCIe 5 | [link](https://developer.nvidia.com/blog/nvidia-hopper-architecture-in-depth/) |
| AII-040 | `04_alternative_accelerators` | error | MI300X bandwidth is "between H100 and H200" | MI300X 5.3 TB/s is above both H100 (3.35) and H200 (4.8). The page's own table shows this | [link](https://www.amd.com/en/products/accelerators/instinct/mi300/mi300x.html) |
| AII-041 | `04_alternative_accelerators` | error | Sub-millisecond per token at hundreds of tokens/s for one user | Hundreds of tokens/s means 2 to 10 ms per token; under 1 ms needs over 1,000. Cerebras's 2024 comparison (1,800 is 2.4x Groq) implies 750 tokens/s, 1.3 ms, on Llama-3.1-8B | [link](https://www.cerebras.ai/blog/introducing-cerebras-inference-ai-at-instant-speed) |
| AII-043 | `04_alternative_accelerators` | outdated | Groq is listed as an NVIDIA challenger; TPU v6 as next-gen; Trainium2 as current | Groq licensed its technology to Nvidia on 24 December 2025 (non-exclusive). TPU Ironwood (7th generation) and Trainium3 are available. All stale by June 2026 | [link](https://groq.com/newsroom/groq-and-nvidia-enter-non-exclusive-inference-technology-licensing-agreement-to-accelerate-ai-inference-at-global-scale) |
| AII-044 | `05_hardware_selection_decision_framework` | error | Required HBM = weights/TP + concurrency x KV per request | Mixes one GPU with the whole group. KV is split by TP too: per GPU use (weights + concurrency x KV) / TP | [link](https://arxiv.org/abs/2309.06180) |
| AII-045 | `05_hardware_selection_decision_framework` | error | Decode-bound: choose H200 or MI300X. B200 is listed only for FLOPs | B200 has the most bandwidth of the three: 8 TB/s against 4.8 and 5.3. It leads for decode too, before price | [link](https://www.nvidia.com/en-us/data-center/dgx-b200/) |
| AII-046 | `06_tco_and_cost_modeling` | error | B200 costs about \$60 to 70k | That is HSBC's May 2024 estimate for the GB200 superchip (two B200s plus a CPU). The same note put B100 at \$30 to 35k. Estimates, not list prices | [link](https://www.tomshardware.com/pc-components/gpus/nvidias-next-gen-blackwell-ai-gpus-to-cost-up-to-dollar70000-fully-equipped-servers-range-up-to-dollar3000000-report) |
| AII-049 | `00_kv_cache_fundamentals` | error | Max batch = (HBM - weights/TP) / KV per request | KV must be divided by TP as well. As printed it gives half the right answer at TP2 (7, not 15). The worked example uses whole-group totals and is fine | [link](https://arxiv.org/abs/2309.06180) |
| AII-052 | `01_paged_attention_vllm` | error | 2 to 4x throughput over naive Hugging Face serving | The paper's 2 to 4x is against FasterTransformer and Orca at equal latency, not Hugging Face | [link](https://arxiv.org/abs/2309.06180) |
| AII-056 | `02_prefix_caching_and_radix_attention` | error | vLLM reuses only an exact prefix; RadixAttention reuses any shared prefix, including nested and branching | Both need an exact token match from the start. vLLM chains block hashes, so nested and branching prefixes work at block steps. The difference is the index and cache-aware ordering | [link](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/design/prefix_caching.md) |
| AII-057 | `02_prefix_caching_and_radix_attention` | error | Quantized KV blocks may not match across requests, so prefix caching misses | Matching uses token hashes, not KV contents. vLLM hashes parent hash, block tokens and extras such as LoRA or image IDs; precision is not part of it | [link](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/design/prefix_caching.md) |
| AII-061 | `00_static_vs_continuous_batching` | error | Continuous batching (Orca) gives 2 to 4x, with paging | Orca reports 36.9x throughput over FasterTransformer at equal latency (GPT-3 175B). 2 to 4x is vLLM's gain over Orca and FasterTransformer | [link](https://www.usenix.org/system/files/osdi22-yu.pdf) |
| AII-062 | `00_static_vs_continuous_batching` | error | Continuous batching requires paged KV; the two are co-dependent | Orca (2022) ran without paging: it reserved max\_tokens slots per request. Paging (2023) raises how many fit. vLLM's paper calls them complementary | [link](https://www.usenix.org/system/files/osdi22-yu.pdf) |
| AII-066 | `02_chunked_prefill` | error | Prefilling 8,000 tokens takes "tens of ms" | Page's own formula at 50% of peak: 8B on one H100 = 265 ms; 70B on eight = 290 ms. Even at full peak: 133 and 145 ms | [link](https://www.nvidia.com/en-us/data-center/h100/) |
| AII-067 | `02_chunked_prefill` | unverified | Sarathi-Serve: up to 3 to 5x lower tail ITL than vLLM | See 00/02. Paper headline is 2.6x to 5.6x serving capacity. Its ablation shows P99 time between tokens 0.68 to 0.14 s against hybrid batching only (Yi-34B, 2 A100) | [link](https://arxiv.org/abs/2403.02310) |
| AII-074 | `04_expert_parallelism_MoE` | error | MoE raises arithmetic intensity for decode | It lowers bytes per token, but splits the batch: at batch 256 each DeepSeek-V3 expert sees about 8 tokens. Intensity per expert falls; batch must grow | [link](https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md) |
| AII-075 | `04_expert_parallelism_MoE` | error | Cross-node expert parallelism on InfiniBand kills ITL; keep it inside NVLink | DeepSeek calls cross-node EP essential: decode over 18 nodes (EP144), prefill over 4 (EP32), hiding communication behind compute, at 20 to 22 tok/s per user | [link](https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md) |
| AII-076 | `04_expert_parallelism_MoE` | error | DeepSeek-V3 is served with EP+TP on NVL72 | DeepSeek's own service used 8-GPU H800 nodes with expert plus data parallelism, no tensor parallelism listed | [link](https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md) |
| AII-081 | `02_weight_only_quantization` | error | INT4 weight-only gives 3 to 4x decode; the default choice (no batch limit stated) | MARLIN: near 4x per layer only to batch 16 to 32, falling after; 2.8x end to end. A 500,000-test study found 8-bit weights and activations win under continuous batching | [link](https://arxiv.org/abs/2411.02355) |
| AII-084 | `04_fp8_inference_h100` | error | FP8 inference relies on delayed scaling, an exponential moving maximum | Delayed scaling is a training method: maximum over a 1,024-step window by default, not a moving average. Common vLLM checkpoints use fixed weight scales and per-token activation scales | [link](https://github.com/NVIDIA/TransformerEngine/blob/main/transformer_engine/common/recipe/__init__.py) |
| AII-085 | `05_kv_cache_quantization` | error | 70B, batch 32, 16k context: 80 GB in FP16, 20 GB in INT4, frees 60 GB | 320 KB x 16,384 x 32 = 160 GB in FP16, 40 GB in INT4, frees 120 GB. Off by two | [link](https://arxiv.org/abs/2305.13245) |
| AII-086 | `05_kv_cache_quantization` | error | KV quantization breaks prefix-cache hits | Cache keys are hashes of tokens, not of KV values | [link](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/design/prefix_caching.md) |
| AII-089 | `06_quantization_aware_training` | outdated | Quantization-aware training is not worth it for INT4 weights | Google shipped INT4 QAT for Gemma 3 (April 2025). Kimi K2 Thinking ships native INT4 from QAT with about 2x generation speed. Stale when written | [link](https://huggingface.co/moonshotai/Kimi-K2-Thinking) |
| AII-091 | `01_flash_attention_deep_dive` | outdated | FlashAttention-4 for Blackwell is future work | Published 5 March 2026: up to 1.3x cuDNN 9.13 and 2.7x Triton on B200, 1,613 TFLOPS (71% of peak) | [link](https://arxiv.org/abs/2603.05451) |
| AII-094 | `04_triton_for_inference` | error | The FlashAttention-2 reference implementation is in Triton | FA-2 is C++/CUDA on CUTLASS. The Triton version is a separate experimental one; FA-2 beats a Triton FlashAttention by 1.3 to 1.5x | [link](https://arxiv.org/abs/2307.08691) |
| AII-095 | `04_triton_for_inference` | error | Triton is often within 10 to 20% of hand-tuned kernels | For attention the measured gap is larger: FlashAttention-4 is 2.1 to 2.7x faster than Triton on B200 | [link](https://arxiv.org/html/2603.05451) |
| AII-100 | `01_draft_model_selection` | error | Drafts are great on chat, useless on code; acceptance collapses on code | Code is usually the best case. EAGLE-3 (Vicuna 13B): 6.47x on HumanEval, 5.58x on MT-bench chat. Chinchilla 70B: 2.46x code, 1.92x summarization | [link](https://arxiv.org/abs/2503.01840) |
| AII-101 | `05_when_speculative_decoding_fails` | error | Code kills acceptance; 3x on chat becomes below 1x on code | Two papers measure the reverse. DeepMind: code (HumanEval) 2.46x against 1.92x on XSum, explained by common sub-sequences. A draft never trained on code could still lose | [link](https://arxiv.org/abs/2302.01318) |
| AII-104 | `03_medusa_and_hydra_heads` | error | Medusa causes no quality change: the target verifies every token, so output is exact | Exact only with greedy decoding or rejection sampling. Medusa proposes typical acceptance, which deliberately stops matching the target distribution. EAGLE-3 authors exclude it at temperature 1 for this reason | [link](https://arxiv.org/abs/2401.10774) |
| AII-109 | `01_vllm_deep_dive` | error | vLLM is 2 to 4x faster than naive Hugging Face serving | The 2 to 4x is against FasterTransformer and Orca at equal latency. Against Hugging Face Transformers the June 2023 launch post claimed 14x to 24x (7B on A10G, 13B on A100) | [link](https://arxiv.org/abs/2309.06180) |
| AII-111 | `02_sglang_deep_dive` | error | RadixAttention beats exact prefix caching because it also reuses nested and branching prefixes | Both match exact token prefixes. vLLM hashes each block with its parent, so branches and nested prefixes are reused too. Differences are lookup structure, block granularity and cache-aware scheduling | [link](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/design/prefix_caching.md) |
| AII-115 | `03_tensorrt_llm_deep_dive` | error | TensorRT-LLM works by compiling a model into a fixed TensorRT engine per GPU, precision and shape | PyTorch became the default backend in 1.0 (PyPI 24 September 2025), nine months before this page. Hugging Face checkpoints load directly, with no engine build | [link](https://github.com/NVIDIA/TensorRT-LLM/blob/c66df86d8aab46949d25e072edce20a541f7aea6/docs/source/release-notes.md) |
| AII-116 | `03_tensorrt_llm_deep_dive` | outdated | Build an engine, rebuild on every change, run it in the C++ runtime | 1.3.0 (20 November 2026) removed the TensorRT backend, trtllm-build and the C++ Executor API. PyTorch is the only backend | [link](https://github.com/NVIDIA/TensorRT-LLM/blob/c66df86d8aab46949d25e072edce20a541f7aea6/docs/source/legacy/tensorrt-backend-removal.md) |
| AII-120 | `04_triton_inference_server` | outdated | Triton Inference Server is the NVIDIA production serving layer; Dynamo is not mentioned | On 18 March 2025 NVIDIA launched Dynamo as successor for multi-node generative AI. It said Triton would be referred to as Dynamo-Triton | [link](https://forums.developer.nvidia.com/t/nvidia-dynamo-faq/327484) |
| AII-122 | `05_tgi_and_lmdeploy` | error | TGI is the easy default for Hugging Face stacks | In maintenance mode since 11 December 2025. Hugging Face recommends vLLM or SGLang, and llama.cpp or MLX locally | [link](https://huggingface.co/docs/inference-endpoints/engines/tgi) |
| AII-125 | `06_framework_selection_matrix` | error | Fixed config on NVIDIA: choose TensorRT-LLM because it is compiled | Same error as page 03. PyTorch backend default since 1.0 (September 2025); engine path removed in 1.3.0 (November 2026) | [link](https://github.com/NVIDIA/TensorRT-LLM/blob/c66df86d8aab46949d25e072edce20a541f7aea6/docs/source/legacy/tensorrt-backend-removal.md) |
| AII-126 | `06_framework_selection_matrix` | error | Hugging Face-centric operations and easy deployment: choose TGI | TGI has been in maintenance mode since 11 December 2025; Hugging Face points users to vLLM and SGLang | [link](https://huggingface.co/docs/inference-endpoints/engines/tgi) |
| AII-130 | `00_multi_node_serving` | error | Expert parallelism must stay inside one NVLink domain | DeepSeek ran V3 and R1 across nodes: prefill units span 4 nodes (EP32) and decode units 18 nodes (EP144), with 8 H800 GPUs per node (February 2025) | [link](https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md) |
| AII-135 | `03_kv_cache_migration_and_transfer` | error | Layer-by-layer streaming hides transfer behind decode compute; decode starts layer 0 when its KV lands | Splitwise and Mooncake overlap transfer with prefill: each layer ships while the next is computed. In Mooncake decode starts after all KV arrives. Splitwise reports the visible cost on token two | [link](https://arxiv.org/abs/2311.18677) |
| AII-137 | `05_fault_tolerance_in_serving` | error | Reasoning requests running for minutes hold hundreds of GB of KV | Five minutes at 50 tokens/s is 15,000 tokens. At 328 KB per token (Llama 3 70B: 80 layers, 8 KV heads, FP16) that is 4.9 GB. Hundreds of GB needs about one million tokens | [link](https://arxiv.org/abs/2407.21783) |
| AII-139 | `00_long_context_challenges` | error | Prefilling 1M tokens takes seconds on H100s; 128k takes hundreds of ms | Llama 3 405B, 1M tokens: about 1,200 s on 8 H100s, 77 s on 128. 128k on 8 H100s: 42 s. Our 70B estimate for 8 H100s: about 6 minutes for 1M and 10 s for 128k | [link](https://arxiv.org/abs/2411.01783) |
| AII-145 | `05_kv_cache_management_at_1M_tokens` | error | KV per token = base / (GQA factor x MLA factor x quantization factor) | GQA and MLA are alternatives, so their factors cannot be multiplied. DeepSeek-R1 (MLA) needs 70 KB per token against 328 KB for a 70B GQA model, both at 2 bytes | [link](https://arxiv.org/abs/2405.04434) |
| AII-150 | `00_long_chain_of_thought_serving` | error | R1: 50k-token KV per request capped the batch at a handful | R1 uses MLA: 61 layers x 576 values x 2 bytes = 70 KB per token, so 50k tokens is 3.5 GB. After FP8 weights, an 8-GPU H200 server has room for about 120 such requests | [link](https://huggingface.co/deepseek-ai/DeepSeek-R1/raw/main/config.json) |
| AII-151 | `00_long_chain_of_thought_serving` | error | A 100k-token reasoning request holds tens to hundreds of GB of KV | Its own formula gives 32.8 GB for a 70B GQA model. DeepSeek-R1 needs 7.0 GB | [link](https://huggingface.co/deepseek-ai/DeepSeek-R1/raw/main/config.json) |
| AII-169 | `02_groq_lpu_architecture` | error | Sub-millisecond per token at hundreds of tokens per second | The two conflict: 500 tokens/s is 2 ms per token. Groq lists 280 tokens/s for Llama 3.3 70B (3.6 ms) and 1,000 for gpt-oss-20b (1 ms) | [link](https://console.groq.com/docs/models) |
| AII-170 | `02_groq_lpu_architecture` | outdated | Presents the LPU as a stand-alone Groq product line, with no mention of NVIDIA | 24 December 2025: non-exclusive license to NVIDIA. Founder Jonathan Ross and President Sunny Madra joined NVIDIA. Groq stayed independent and runs GroqCloud | [link](https://groq.com/newsroom/groq-and-nvidia-enter-non-exclusive-inference-technology-licensing-agreement-to-accelerate-ai-inference-at-global-scale) |
| AII-171 | `02_groq_lpu_architecture` | outdated | SRAM is about 230 MB per chip | True for the first LPU. NVIDIA Groq 3 LPU (16 March 2026) has 500 MB and 150 TB/s per chip; an LPX rack has 256 chips, 128 GB and 40 PB/s | [link](https://developer.nvidia.com/blog/inside-nvidia-groq-3-lpx-the-low-latency-inference-accelerator-for-the-nvidia-vera-rubin-platform/) |
| AII-178 | `05_nvidia_triton_ecosystem` | error | NVIDIA stack is TensorRT-LLM compiler, then Triton, then NIM | Missing Dynamo, announced on 18 March 2025 as the Triton successor for multi-node serving. The compiler step stopped being the default in September 2025 | [link](https://developer.nvidia.com/blog/introducing-nvidia-dynamo-a-low-latency-distributed-inference-framework-for-scaling-reasoning-ai-models/) |
| AII-179 | `05_nvidia_triton_ecosystem` | outdated | NIM is packaged TensorRT-LLM | NIM LLM 2.0 shipped with vLLM as sole backend (first notes bundle vLLM 0.17.1, itself from March 2026). Current docs: containers hold vLLM or SGLang | [link](https://docs.nvidia.com/nim/large-language-models/2.0.1/about-nim-llm/release-notes.html) |
| AII-180 | `06_openai_inference_platform` | outdated | Mostly NVIDIA GPUs, with public interest in custom silicon | Signed deals: AMD 6 GW (6 October 2025), Broadcom 10 GW of OpenAI-designed accelerators (13 October 2025), Cerebras 750 MW for low-latency inference (14 January 2026) | [link](https://openai.com/index/cerebras-partnership/) |
| AII-186 | `05_paper_deep_dives` | error | HBM accesses are order N^2 d / M | Theorem 2: order N^2 d^2 / M, against N d + N^2 for standard attention | [link](https://arxiv.org/abs/2205.14135) |

</details>

<details><summary><code>vllm_sglang_claude</code>: 60 serious findings</summary>

| Id | Page | Kind | It says | What we found | Source |
|---|---|---|---|---|---|
| VSG-001 | `12_speculative_decoding` | error | Adds one bonus token to (1 - b^(K+1)) / (1 - b); gives 2.5x, 3.1x and 3.75x for its three examples | The formula already includes the bonus token. The results should be 1.8x, 2.4x and 3.0x; the page overstates speed by 27% to 38% | [link](https://arxiv.org/abs/2211.17192) |
| VSG-002 | `12_speculative_decoding` | error | b = 0.7, K = 4: numerator about 3.8, speed about 2.7x | Numerator 2.77, speed 1.98x. The 3.8 is 1 + 4 x 0.7, which ignores that a miss ends the round | [link](https://arxiv.org/abs/2211.17192) |
| VSG-003 | `20_business_market_and_ecosystem` | error | vLLM is a graduated project of LF AI & Data, and contributors sign a CLA | It entered incubation there in 2024 and became a PyTorch Foundation hosted project on 7 May 2025. The repository uses a DCO sign-off | [link](https://pytorch.org/blog/press-release-pytorch-foundation-expands-welcomes-projects-vllm-deepspeed/) |
| VSG-005 | `20_business_market_and_ecosystem` | unverified | Inference is 80% to 90% of total compute spend; API prices are 5 to 15 times compute cost; table of which provider uses which engine | No source given | none found |
| VSG-006 | `(several pages)` | outdated | Scheduler in vllm/core/scheduler.py with a swapped queue; --preemption-mode swap | V0 engine deleted in v0.11.0 (4 October 2025). Swapping is gone; evicted requests are computed again | [link](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/usage/v1_guide.md) |
| VSG-015 | `01_overview_and_landscape` | outdated | TensorRT-LLM is closed-source and compiled ahead of time, with long per-model compilation | Apache-2.0 and developed on GitHub since March 2025, except some kernel binaries. PyTorch is the default since 1.0 (September 2025). The compiled TensorRT backend was removed in 1.3 | [link](https://github.com/NVIDIA/TensorRT-LLM/blob/c66df86d8aab46949d25e072edce20a541f7aea6/docs/source/release-notes.md) |
| VSG-016 | `01_overview_and_landscape` | outdated | TGI listed as a live server-class option with the widest compatibility | In maintenance mode since 11 December 2025. Hugging Face itself recommends vLLM and SGLang | [link](https://huggingface.co/docs/inference-endpoints/engines/tgi) |
| VSG-020 | `01_overview_and_landscape` | error | DeepSeek-V2/V3 proved 128-way expert parallelism (EP128) in production | No EP128. DeepSeek reports EP32 for prefill and EP144 for decode (V3 paper: EP32 and EP320) | [link](https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md) |
| VSG-022 | `02_transformer_inference_fundamentals` | error | Attention adds 5.5e13 FLOPs (55 TFLOP), a 19% addition to prefill | The stated product 2 x 80 x 64 x 2048^2 x 128 is 5.5e12: 5.5 TFLOP, about 1.9%. Ten times too high | [link](https://huggingface.co/NousResearch/Meta-Llama-3-70B/raw/main/config.json) |
| VSG-023 | `02_transformer_inference_fundamentals` | error | 70B at TP=4, 40 GB per GPU for KV: about 131K tokens, 32 requests at 4K. With FP8 weights 178K tokens | At TP=4 each GPU stores a quarter of the KV (80 KB per token), so about 524K tokens and 128 requests; about 700K with FP8 weights. Chapter 03 section 17 has it right | [link](https://arxiv.org/abs/2309.06180) |
| VSG-024 | `02_transformer_inference_fundamentals` | error | FlashAttention IO is n^2 d / M, roughly linear in n: 'a reduction of one factor of n' | The paper proves N^2 d^2 / M. HBM traffic stays quadratic in N; memory use becomes linear. Measured: up to 9x fewer accesses | [link](https://arxiv.org/abs/2205.14135) |
| VSG-026 | `02_transformer_inference_fundamentals` | error | MLA cuts KV by 93% vs MHA (about 64x); the table says 0.07x of MHA | 93% is about 15x, not 64x. DeepSeek's 93.3% is against DeepSeek 67B, a GQA model. Against MHA: 32,768 vs 576 elements per layer, 57x or 0.018x | [link](https://arxiv.org/abs/2405.04434) |
| VSG-027 | `02_transformer_inference_fundamentals` | error | KIVI uses 2-bit keys and 4-bit values | KIVI quantizes both to 2 bits: keys per channel, values per token. The title says 'Asymmetric 2bit' | [link](https://arxiv.org/abs/2402.02750) |
| VSG-028 | `02_transformer_inference_fundamentals` | error | beta 0.7, K 4, c 0.1: numerator 3.8, speedup about 2.7x | Numerator 2.77, speedup 1.98x. The same mistake as already logged for chapter 12 | [link](https://arxiv.org/abs/2211.17192) |
| VSG-034 | `02_transformer_inference_fundamentals` | error | DeepSeek-V3: EP128, 2 experts per GPU | Prefill EP32 with 9 routed experts per GPU; decode EP144 with 2 per GPU (web service, 2025). The V3 paper describes EP320 for decode | [link](https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md) |
| VSG-044 | `03_paged_attention_and_vllm_memory` | error | A hash hit is confirmed by comparing token IDs, so a collision never causes corruption | vLLM looks blocks up by hash alone. Its docs say earlier hashes were not collision-free; SHA-256 became the default in v0.11 for that reason | [link](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/design/prefix_caching.md) |
| VSG-045 | `03_paged_attention_and_vllm_memory` | error | OPT-13B on A100-80GB, 512-token limit: naive batches 14 requests, vLLM 28+, so 2x | The paper used a 40 GB A100 for 13B. vLLM batched 2.2x Orca (Oracle) and 4.3x Orca (Max), the variant that reserves the maximum length | [link](https://arxiv.org/abs/2309.06180) |
| VSG-048 | `03_paged_attention_and_vllm_memory` | outdated | --swap-space sizes the CPU swap pool (default 4 GiB) | The parameter was removed in v0.18.0 (March 2026) and swapping ended with V0. CPU offload is now --kv-offloading-size, off by default | [link](https://github.com/vllm-project/vllm/commit/00b814ba5a4139910c0824619a8dc6af547e178a) |
| VSG-050 | `03_paged_attention_and_vllm_memory` | outdated | Watch vllm:gpu\_cache\_usage\_perc | Renamed vllm:kv\_cache\_usage\_perc; the old name was removed in v0.12.0 | [link](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/vllm/v1/metrics/loggers.py) |
| VSG-056 | `04_vllm_scheduler` | error | Sarathi-Serve reports 2.6x lower P99 time to first token than Orca | 2.6x is higher serving capacity under a latency limit, for Mistral-7B on one A100 against vLLM (3.7x Yi-34B, up to 5.6x Falcon-180B). It improves decode tail latency | [link](https://arxiv.org/abs/2403.02310) |
| VSG-057 | `04_vllm_scheduler` | error | The V0 scheduler runs decodes first by default | V0 ran prefills first by default and did not mix them with decodes. Decode-first applied only with chunked prefill on, and in V1 | [link](https://raw.githubusercontent.com/vllm-project/vllm/v0.6.0/docs/source/models/performance.rst) |
| VSG-058 | `04_vllm_scheduler` | outdated | Use --num-scheduler-steps 4 to 8 for offline throughput | Multi-step scheduling was removed on 12 August 2025, in v0.10.1. The flag no longer exists | [link](https://github.com/vllm-project/vllm/commit/c5830381afbef44023ec1c97ae61ff02f22b1f9a) |
| VSG-063 | `04_vllm_scheduler` | unverified | Disaggregation cuts cost 2-3x at equal throughput | No source given; repeated in chapters 05, 11, 15 and 19. Do not repeat it | none found |
| VSG-067 | `05_vllm_distributed_inference` | error | DeepSeek-V3 serves with EP128, 2 experts per GPU on 128 GPUs | Prefill: EP32 on 32 GPUs. Decode: EP144 on 144 GPUs (day-6 post) or EP320 on 320 GPUs (V3 paper) | [link](https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md) |
| VSG-068 | `05_vllm_distributed_inference` | error | DualPipe is the technique that overlaps communication in DeepSeek's inference | DualPipe is a training algorithm that pairs forward and backward passes. Inference uses two micro-batches for prefill and a five-stage pipeline for decode | [link](https://arxiv.org/abs/2412.19437) |
| VSG-076 | `06_vllm_model_support_and_quantization` | outdated | --speculative-model, --num-speculative-tokens and --speculative-draft-tensor-parallel-size; code in vllm/spec\_decode | Replaced by --speculative-config (JSON) in v0.8.3. The V0 workers were deleted in v0.10.0; the code is in vllm/v1/spec\_decode | [link](https://github.com/vllm-project/vllm/commit/dd572c0ab3effa539b74f9a1288bb61ce83ada76) |
| VSG-085 | `07_vllm_serving_and_apis` | outdated | guided\_json, guided\_regex, guided\_grammar and guided\_choice constrain output | Removed in v0.12.0. Use structured\_outputs with json, regex, grammar or choice | [link](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/features/structured_outputs.md) |
| VSG-087 | `07_vllm_serving_and_apis` | outdated | Metrics gpu\_cache\_usage\_perc, cpu\_cache\_usage\_perc and num\_requests\_swapped | vllm:kv\_cache\_usage\_perc (old name gone in v0.12.0). CPU-cache and swapped metrics do not exist in V1 | [link](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/vllm/v1/metrics/loggers.py) |
| VSG-093 | `08_sglang_radix_attention` | error | --mem-fraction-static covers weights and CUDA graphs; lower it to give the KV cache more memory | Backwards. It covers weights plus the KV cache pool. Raise it for more cache, lower it to avoid out-of-memory errors | [link](https://github.com/sgl-project/sglang/blob/48602b700b00aab999a28a1925c8012bec4c604a/docs/docs/advanced_features/hyperparameter_tuning.mdx) |
| VSG-094 | `08_sglang_radix_attention` | error | XGrammar is SGLang's second major contribution (Zheng et al.) | An independent MLC-AI project (Dong, Ruan, Cai, Lai, Xu, Zhao, Chen). The SGLang paper's own method is a compressed finite-state machine | [link](https://arxiv.org/abs/2411.15100) |
| VSG-097 | `08_sglang_radix_attention` | unverified | SGLang recognizes the same program across users and batches their calls ('structural batching') | Not in the SGLang paper or the v1.0.1 interpreter, which sends ordinary requests. Sharing comes from RadixAttention and continuous batching | [link](https://arxiv.org/abs/2312.07104) |
| VSG-104 | `09_sglang_architecture_and_internals` | error | Scheduler and model executors are separate processes that pass batches through shared memory | The Scheduler creates the model worker inside its own process, one scheduler process per GPU rank (checked in v0.4.0 and v1.0.1). No such batch transfer exists | [link](https://github.com/sgl-project/sglang/blob/48602b700b00aab999a28a1925c8012bec4c604a/python/sglang/srt/managers/scheduler.py#L1208) |
| VSG-105 | `09_sglang_architecture_and_internals` | error | Shared memory cuts the per-step hand-off from about 500 to 10 microseconds, part of a 1.75x gain | No source, and the hand-off itself does not exist: scheduler and worker share a process. Do not repeat these numbers | [link](https://github.com/sgl-project/sglang/blob/48602b700b00aab999a28a1925c8012bec4c604a/python/sglang/srt/managers/scheduler.py#L1208) |
| VSG-108 | `09_sglang_architecture_and_internals` | error | --enable-dp-attention splits one long sequence over GPUs, like ring attention | Each data-parallel rank handles different requests with its own KV cache. It does not split a sequence. SGLang's context-parallel settings do that | [link](https://github.com/sgl-project/sglang/blob/48602b700b00aab999a28a1925c8012bec4c604a/docs/docs/advanced_features/dp_dpa_router_guide.mdx) |
| VSG-109 | `09_sglang_architecture_and_internals` | error | Lower --mem-fraction-static to enlarge the KV pool | Backwards: raise it. It is (weights + KV pool) divided by GPU memory | [link](https://github.com/sgl-project/sglang/blob/48602b700b00aab999a28a1925c8012bec4c604a/docs/docs/advanced_features/hyperparameter_tuning.mdx) |
| VSG-119 | `10_attention_kernels_and_hardware` | error | B200: about 4,500 TFLOP/s in FP4 | That is the dense FP8 figure. NVIDIA lists 72 PFLOPS dense FP4 for 8 GPUs, 9,000 TFLOP/s each, and 36 PFLOPS dense FP8 | [link](https://www.nvidia.com/en-us/data-center/dgx-b200/) |
| VSG-121 | `10_attention_kernels_and_hardware` | error | FlashAttention makes HBM traffic linear in n, about 30x less at n = 8192 | Traffic is N^2 d^2 / M, still quadratic; about 6x less by the paper's formula here, up to 9x in its tests. Memory is linear | [link](https://arxiv.org/abs/2205.14135) |
| VSG-131 | `11_performance_benchmarking_and_tuning` | error | Prefill of 262,144 tokens on Llama-3 70B at 312 TFLOP/s takes at least 118 ms | 3.67e16 / 3.12e14 = 118 seconds, not milliseconds. A thousand times too low | [link](https://www.nvidia.com/en-us/data-center/a100/) |
| VSG-132 | `11_performance_benchmarking_and_tuning` | error | Llama-3 70B decode reads 280 GB per step, so 140 ms at 2 TB/s; 150 ms measured means 93% use | 70e9 x 2 bytes = 140 GB, so 70 ms (chapter 02 has it right). 150 ms would be 47%. Section 24 reuses the wrong target | [link](https://www.nvidia.com/en-us/data-center/a100/) |
| VSG-133 | `11_performance_benchmarking_and_tuning` | error | --mem-fraction-static is the static share; lower it for more KV cache ('inverted sense' to vLLM's flag) | Same sense as vLLM's flag: it covers weights plus KV pool. Raise it for more cache | [link](https://github.com/sgl-project/sglang/blob/48602b700b00aab999a28a1925c8012bec4c604a/docs/docs/advanced_features/hyperparameter_tuning.mdx) |
| VSG-135 | `11_performance_benchmarking_and_tuning` | outdated | Tune --num-scheduler-steps, --speculative-model and --num-speculative-tokens | Removed in v0.10.1 and v0.8.3. Async scheduling is on by default; speculation uses --speculative-config | [link](https://github.com/vllm-project/vllm/commit/c5830381afbef44023ec1c97ae61ff02f22b1f9a) |
| VSG-136 | `11_performance_benchmarking_and_tuning` | outdated | Alert on vllm:gpu\_cache\_usage\_perc, time\_per\_output\_token\_seconds, num\_requests\_swapped and prefix\_cache\_hit\_rate | Now kv\_cache\_usage\_perc, inter\_token\_latency\_seconds, prefix\_cache\_queries and prefix\_cache\_hits. No swapped metric. Old alerts stay silent | [link](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/vllm/v1/metrics/loggers.py) |
| VSG-141 | `11_performance_benchmarking_and_tuning` | unverified | Stacking the levers cuts cost 4.8x, 'typical of what is achievable' | Invented figures, no measurement. It also chains separate gains, which our evidence rules forbid | none found |
| VSG-143 | `12_speculative_decoding` | outdated | SpecDecodeWorker, BatchExpansionTop1Scorer in vllm/spec\_decode; --speculative-model, --num-speculative-tokens | V0 workers deleted in v0.10.0 (July 2025). Flags replaced by --speculative-config in v0.8.3 | [link](https://github.com/vllm-project/vllm/commit/dd572c0ab3effa539b74f9a1288bb61ce83ada76) |
| VSG-148 | `13_long_context_and_memory_optimization` | error | H2O reports about 20x context extension at about 5% quality cost | The paper keeps 20% heavy hitters: up to 5x smaller KV cache without accuracy loss, and up to 29x throughput on OPT | [link](https://arxiv.org/abs/2306.14048) |
| VSG-150 | `13_long_context_and_memory_optimization` | error | --enable-dp-attention and vLLM's sequence parallelism spread one long sequence over GPUs | DP attention spreads requests, not a sequence. vLLM offers prefill and decode context parallelism instead | [link](https://github.com/sgl-project/sglang/blob/48602b700b00aab999a28a1925c8012bec4c604a/docs/docs/advanced_features/dp_dpa_router_guide.mdx) |
| VSG-153 | `14_multimodal_and_embedding_inference` | error | LLaVA-1.5 makes a 14x14 = 256-token grid, pooled to about 256 tokens | 14 x 14 is 196. LLaVA-1.5 uses 336-pixel images and 14-pixel patches: 24 x 24 = 576 tokens, with no pooling | [link](https://huggingface.co/llava-hf/llava-1.5-7b-hf/raw/main/config.json) |
| VSG-158 | `15_advanced_features_and_research` | error | Sarathi-Serve: 2.6x P99 time to first token against Orca | 2.6x higher serving capacity than vLLM for Mistral-7B on one A100 | [link](https://arxiv.org/abs/2403.02310) |
| VSG-159 | `15_advanced_features_and_research` | error | DeepSeek-V3 inference is EP128 with DualPipe | EP32 prefill and EP144 decode (or EP320 in the paper). DualPipe is for training; inference uses dual-batch overlap | [link](https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md) |
| VSG-160 | `15_advanced_features_and_research` | error | KVSharer (arXiv 2410.xxxxx) shares KV across semantically similar prefixes | arXiv 2410.18517 shares KV between layers of one request, preferring dissimilar layers, for a 30% cut | [link](https://arxiv.org/abs/2410.18517) |
| VSG-161 | `15_advanced_features_and_research` | error | Groq LPU: about 750 GB/s on-chip bandwidth, 200K+ tokens per second on small models | Groq states over 80 TB/s of SRAM bandwidth. Artificial Analysis measured 877 tokens/s on Llama 3 8B | [link](https://groq.com/blog/the-groq-lpu-explained) |
| VSG-168 | `16_hardware_backends_and_deployment` | error | B200: 192 GB and about 4,500 TFLOP/s FP4 | NVIDIA's DGX B200 lists 180 GB per GPU, 9,000 TFLOP/s dense FP4 and 4,500 dense FP8 | [link](https://www.nvidia.com/en-us/data-center/dgx-b200/) |
| VSG-169 | `16_hardware_backends_and_deployment` | error | Groq: about 200K tokens per second on Llama-2 7B, about 750 GB/s SRAM | Measured by Artificial Analysis: 877 tokens/s on Llama 3 8B, 284 on 70B. SRAM bandwidth over 80 TB/s | [link](https://groq.com/blog/12-hours-later-groq-is-running-llama-3-instruct-8-70b-by-meta-ai-on-its-lpu-inference-enginge) |
| VSG-170 | `16_hardware_backends_and_deployment` | error | L40S: 864 TFLOP/s FP8 | 864 is its memory bandwidth in GB/s. FP8 is 733 TFLOP/s dense, 1,466 with sparsity | [link](https://www.nvidia.com/en-us/data-center/l40s/) |
| VSG-171 | `16_hardware_backends_and_deployment` | error | 70B on 2 A100s (BF16) gives 4,000 tokens/s; FP8 on one H100 gives 5,000 at \$0.19 per million | At 90% memory use only 4 GB and 2 GB remain for KV: about 12,000 and 6,000 tokens in all. Those speeds need over 100 parallel requests | [link](https://www.nvidia.com/en-us/data-center/a100/) |
| VSG-180 | `17_model_serving_frameworks_comparison` | outdated | TensorRT-LLM: closed-source, proprietary, compiled with trtllm-build in 10-30 minutes, no Python extension | Apache-2.0 and developed on GitHub since March 2025, except some kernel binaries. PyTorch is the only backend: trtllm-build was removed in 1.3 | [link](https://github.com/NVIDIA/TensorRT-LLM/blob/c66df86d8aab46949d25e072edce20a541f7aea6/docs/source/release-notes.md) |
| VSG-181 | `17_model_serving_frameworks_comparison` | outdated | Use TGI for Hugging Face workflows | In maintenance mode since 11 December 2025; Hugging Face recommends vLLM and SGLang | [link](https://huggingface.co/docs/inference-endpoints/engines/tgi) |
| VSG-187 | `18_lora_and_finetuned_model_serving` | error | DoRA adapters are served like LoRA | Neither engine loads them. vLLM returns 'does not yet support DoRA' and SGLang refuses them | [link](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/vllm/lora/peft_helper.py#L67) |
| VSG-192 | `19_production_operations_and_reliability` | error | The prefix-cache key includes the tenant, so a cached prefix does not cross tenants | Not by default. vLLM's key covers tokens, LoRA and images; tenants are separated only if each request sends a cache\_salt | [link](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/docs/design/prefix_caching.md) |
| VSG-193 | `19_production_operations_and_reliability` | outdated | Alert on gpu\_cache\_usage\_perc and queue 'swapped' | Now vllm:kv\_cache\_usage\_perc; the old name was removed in v0.12.0, so old alerts stay silent | [link](https://github.com/vllm-project/vllm/blob/770a0d5eab903ce8c34f7fd24334cb190dabae94/vllm/v1/metrics/loggers.py) |

</details>

<details><summary><code>model_quantization_claude</code>: 1 serious findings</summary>

| Id | Page | Kind | It says | What we found | Source |
|---|---|---|---|---|---|
| QNT-001 | `05-llm-methods` | error | 4-bit weights give near-4x decode speed and cut cost per token about 4x | 4x is a ceiling. llama.cpp lists Llama 3.1 8B at 29.2 tokens/s in F16 and 71.9 in Q4\_K\_M: 2.5x faster for a 3.3x smaller file. Hardware not stated there. | [link](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/tools/quantize/README.md) |

</details>

<details><summary><code>ML_AI_Algorithm_Calude_Sonet_5</code>: 1 serious findings</summary>

| Id | Page | Kind | It says | What we found | Source |
|---|---|---|---|---|---|
| ALG-001 | `speculative-decoding` | error | If every guess is rejected, speed equals no speculation, never slower | Draft work still costs time. The original paper guarantees a gain only when the acceptance rate exceeds the draft-to-target cost ratio (Corollary 3.9). Below that it is slower. | [link](https://arxiv.org/html/2211.17192) |

</details>

<details><summary><code>datacenter_networking_claude</code>: 2 serious findings</summary>

| Id | Page | Kind | It says | What we found | Source |
|---|---|---|---|---|---|
| NET-001 | `15_ai_networking_and_hpc_fabric` | outdated | NVLink 6 gives 3.6 TB/s per Rubin GPU, double NVLink 5 | NVIDIA now lists 3 TB/s per GPU and 216 TB/s per Vera Rubin NVL72: 1.7x NVLink 5. The 3.6 figure is the January 2026 launch specification. | [link](https://www.nvidia.com/en-us/data-center/nvlink/) |
| NET-002 | `07_infiniband_deep_dive` | outdated | NVLink 6 delivers 3.6 TB/s per GPU | 3 TB/s per GPU on NVIDIA's current page. HBM4 bandwidth was also cut, from 22 to 19.2 TB/s, which affects file 05 of this repository. | [link](https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/) |

</details>

<details><summary><code>nvidia_deep_dive_claude</code>: 2 serious findings</summary>

| Id | Page | Kind | It says | What we found | Source |
|---|---|---|---|---|---|
| NVD-001 | `tensorrt-llm-and-dynamo` | error | Disaggregated Dynamo gave 12,147 tokens/s per GPU against 4,815 for the best aggregated setup, 2.5x | Holds only without speculative decoding at about 32 to 37 tokens/s per user. The same snapshot has an aggregated TensorRT-LLM run with MTP at 10,710, at 20 tokens/s per user. Totals count input tokens. | [link](https://raw.githubusercontent.com/SemiAnalysisAI/InferenceX-app/main/packages/app/cypress/fixtures/api/benchmarks.json) |
| NVD-007 | `*.csv` | unverified | Dense [S...] citations suggest that each source was opened | Of 2,134 entries, about 1,080 notes say web search or blocked fetch only, 103 say recalled or not fetched, about 210 say fetched. The rest are silent. Re-open a source before reusing its figure. | [link](https://github.com/FrankHuang94/nvidia_deep_dive_claude/tree/HEAD/sources/registry) |

</details>

<details><summary><code>custom_asic_claude_opus</code>: 1 serious findings</summary>

| Id | Page | Kind | It says | What we found | Source |
|---|---|---|---|---|---|
| ASC-002 | `01_aws` | error | Trainium2 to Trainium3 delivered about 4x performance per chip | AWS's 4.4x compares UltraServers of 144 and 64 chips. Per chip, FP8 rose 1.9x (1,299 to 2,517 TFLOPS) and BF16 hardly moved (667 to 671). | [link](https://awsdocs-neuron.readthedocs-hosted.com/en/latest/about-neuron/arch/neuron-hardware/trainium3.html) |

</details>
<!-- high:end -->

## How it was done, and its limits

- Four parallel readers did the checking, and the author of this repo rechecked a sample of the serious findings against code, papers or arithmetic.
- **The audit was itself audited.** An independent reviewer reopened 64 randomly chosen findings. None of the corrections was wrong. Five were unfair or out of context, mostly minor ones; those were fixed or removed. By that sample, expect up to one finding in ten to be harsher than the old page deserves.
- **Not every sentence was checked.** The readers checked the claims that a reader is most likely to repeat. A "yes" means that nothing wrong was found in those.
- For many papers only the abstract or one table was opened.
- For the other five repositories, about 30 pages were chosen as useful to link. The rest were not audited.
- Settings were compared with vLLM 0.36.0 and SGLang 1.0.1. Neither engine was run.
- Two pages in the NVIDIA repository pass on facts but end with a question about one named company. They are listed and not linked from our pages, because this repo writes for no particular company.
- The citations in the NVIDIA repository are numbered but not all were opened by their author: its own notes say that about half were seen only in search results. Reopen a source before reusing a figure from it.

## Numbers not carried over

No source was found for these, so this repo does not use them: inference as 80% to 90% of all computing spend; API prices at 5 to 15 times cost; tables of "typical" speeds without conditions; which provider uses which engine; and 10% to 30% time lost to launching kernels.
