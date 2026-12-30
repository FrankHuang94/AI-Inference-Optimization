"""Pictures for page 0.1: the layer map, who sits where, and who pays whom."""
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
from svgkit import SVG
import chartkit as K

LAYERS = [  # name, job, techniques placed here, examples (checked December 2026)
    ("Application", "decides what to send, and how much text to repeat", "2.15 structured output and agents", "ChatGPT, Claude Code, GitHub Copilot, Cursor", C.INK2),
    ("Gateway", "picks the model and the seller, counts tokens", "2.12 model routing", "OpenRouter, LiteLLM, vLLM Semantic Router", C.INK2),
    ("Inference service", "sells answers by the token or chips by the hour", "all of them, bundled", "Baseten, Fireworks, Together, Modal, fal, Bedrock", C.MONEY),
    ("Cluster control", "spreads requests over many machines", "2.8 split · 2.10 racks · 2.11 routing", "NVIDIA Dynamo, llm-d, Ray Serve, KServe", C.NETWORK),
    ("Engine", "turns requests into batches, and batches into tokens", "2.6 numbers · 2.7 guessing · 2.9 experts · 2.11", "vLLM, SGLang, TensorRT-LLM, llama.cpp", C.COMPUTE),
    ("Cache", "keeps earlier work so that it is not repeated", "2.3 reuse · 2.4 compression · 2.5 storage", "LMCache, Mooncake, NIXL", C.MEMORY),
    ("Compilers and kernels", "the small programs that do the arithmetic", "2.1 kernels · 2.16 AI-written code", "torch.compile, FlashInfer, Triton, Modular", C.COMPUTE),
    ("Chips and links", "memory, arithmetic and wires", "Part 3.18, one short chapter", "NVIDIA, AMD, Google TPU, AWS Trainium, Cerebras", C.INK2)]


def layers():
    s = SVG(960, 712, "Inference in eight layers, from the application to the chip", "; ".join(f"{n}: {j}. Techniques: {t}. Examples: {e}" for n, j, t, e, _ in LAYERS))
    s.heading("Everything in this repo, in eight layers", "A question goes down, an answer comes up. Numbers are the technique cards in Part 2.")
    for x, t in ((62, "Layer and its job"), (404, "Techniques that live here"), (694, "Examples")):
        s.text(x, 92, t, 12.5, C.INK2, bold=True)
    for i, (n, j, t, e, c) in enumerate(LAYERS):
        y = 102 + i * 68
        s.rect(52, y, 880, 60, C.TINT.get(c, C.PANEL), c, 1.4); s.text(64, y + 25, n, 15.5, bold=True); s.text(64, y + 45, j, 12, C.INK2, maxw=326)
        s.text(404, y + 35, t, 12.5, maxw=280); s.text(694, y + (26 if len(e) > 36 else 35), e, 12.5, C.INK2, maxw=228)
    s.path("M22,106 L22,640", C.INK2, 2.2, arrow=True); s.path("M38,640 L38,106", C.GOOD, 2.2, arrow=True)
    s.rect(52, 650, 880, 32, "#ffffff", C.INK3, 1.2, dash="5 4"); s.text(492, 671, "Beside all layers: the model's own design. 2.2 efficient attention · 2.13 smaller models · 2.14 media models", 12.5, anchor="middle")
    s.source("This repo's map, December 2026. Status of every example is in data/companies.csv and data/frameworks.csv.")
    s.save("svg/map-layers.svg")


GROUP = {"inference_cloud": ("Inference service", "inference clouds"), "serverless_platform": ("Inference service", "serverless platforms"), "media_inference": ("Inference service", "image and video services"), "engine_company": ("Engine", "engine companies"), "local_edge": ("Engine", "local and edge software"), "cache_memory_software": ("Cache", "cache software"),
         "compiler_optimization": ("Compilers and kernels", "compiler companies"), "model_compression": ("Compilers and kernels", "model compression"), "routing_orchestration": ("Gateway and cluster control", "routing and orchestration"), "large_cloud": ("Inference service", "large clouds"), "ai_lab": ("Model owners", "AI labs"), "chip_maker": ("Chips and links", "chip makers")}


def crowd():
    co = K.rows("companies.csv"); n = Counter(GROUP[c["group"]][0] for c in co); assert sum(n.values()) == len(co)
    gone = Counter(GROUP[c["group"]][0] for c in co if c["status"] in ("acquired", "closed", "acquisition_pending", "license_and_hire", "subsidiary"))
    order = [k for k, _ in n.most_common()]
    fig, ax = K.figure("Most companies crowd into one layer: selling the service", f"Companies in this repo's database today, by layer. {len(co)} so far, of about 150 planned.", h=4.7, left=.27, bottom=.15, right=.95, top=.76)
    for i, k in enumerate(order[::-1]):
        a, g = n[k] - gone[k], gone[k]
        ax.barh(i, a, height=.56, color=C.INK2); ax.barh(i, g, left=a, height=.56, color=C.WAIT); ax.text(n[k] + .3, i, str(n[k]), va="center", fontweight="bold")
    ax.set_yticks(range(len(order)), order[::-1]); ax.set_xlim(0, max(n.values()) * 1.12); ax.grid(axis="y", visible=False)
    fig.legend(handles=[K.plt.Rectangle((0, 0), 1, 1, color=c, label=l) for c, l in ((C.INK2, "Independent or listed"), (C.WAIT, "Bought, being bought, hired away or closed"))], loc="upper left", bbox_to_anchor=(.02, .84), ncols=2, fontsize=10)
    K.save(fig, "charts/map-companies.svg", "Source: data/companies.csv, 30 December 2026. The list was chosen for coverage, not at random, so read it as a map and not as a market count.",
           "Companies by layer", "; ".join(f"{k}: {n[k]}, of which {gone[k]} no longer independent" for k in order))


def money():
    g = {(q["provider"].split()[0], q["gpu"].split()[0]): q for q in K.rows("gpu_prices.csv")}
    p = {q["price_id"]: q for q in K.rows("prices.csv")}
    bare = float(g[("Nebius", "HGX")]["usd_per_gpu_hour"]) if ("Nebius", "HGX") in g else None
    b300 = [q for q in K.rows("gpu_prices.csv") if q["gpu_price_id"] in ("bt-gpu-07", "nebius-03", "whitefiber-01")]
    v = {q["gpu_price_id"]: float(q["usd_per_gpu_hour"]) for q in b300}
    k = p["w-pr-ms-01"]
    s = SVG(960, 330, "Who pays whom", "The user pays the application by the month. The application pays the inference service by the token. The service pays a cloud by the chip-hour. The cloud pays the chip maker once, up front.")
    s.heading("Money flows down the layers, and the unit changes at every step", "Each arrow is a bill. Examples are list prices on 29 December 2026.")
    b = [("User", "wants an answer"), ("Application", "sells a product"), ("Inference service", "sells tokens"), ("Cloud", "rents chips"), ("Chip maker", "sells chips")]
    for i, (t, d) in enumerate(b):
        s.box(28 + i * 188, 104, 146, 66, t, d, C.INK, size=14, body_size=12, fill=C.PANEL)
        if i < 4:
            s.line(176 + i * 188, 137, 212 + i * 188, 137, C.MONEY, 3, arrow=True)
    notes = [("by the month", "a subscription, at a fixed price"), ("by the token", f"Kimi K3.1 Pro: ${float(k['input_usd_per_mtok']):.0f} in, ${float(k['output_usd_per_mtok']):.0f} out per million"), ("by the chip-hour", f"a B300: ${v['nebius-03']:.2f} on demand, ${v['whitefiber-01']:.2f} on one 3-year order"), ("once, up front", "years before the revenue")]
    for i, (a, d) in enumerate(notes):
        x = 194 + i * 188
        s.line(x, 176, x, 200, C.MONEY, 1.5); s.text(x, 220, a, 13.5, bold=True, anchor="middle"); s.text(x, 240, d, 12, C.INK2, anchor="middle", maxw=172)
    s.source("Source: data/prices.csv and data/gpu_prices.csv, public price lists of 29 December 2026; the $4.52 is derived from a WhiteFiber filing of August 2026.")
    s.save("svg/map-money.svg")


def routes():
    s = SVG(960, 330, "Four ways to read this repo", "Four routes: understand the basics, understand a technique, judge a company, and check a claim.")
    s.heading("Four ways in, depending on your question", "Pages marked with a circle are still planned")
    r = [("How does it work?", ["0.2 One request", "1.1 Read and write", "1.3 The KV cache", "1.4 Batching"], C.INK2), ("How did it get cheap?", ["2.0 The history", "2.7 Speculative decoding", "DeepSeek case study", "○ 5.2 Prices over time"], C.INK2),
         ("Who has an advantage?", ["3.1 vLLM", "Baseten", "○ 4.1 Market map", "○ 6.1 Which layer wins"], C.INK2), ("Can I trust a number?", ["0.3 Reading a claim", "Evidence rules", "Verification log", "Audit of older notes"], C.INK2)]
    for i, (t, ps, c) in enumerate(r):
        x = 28 + i * 230
        s.rect(x, 84, 214, 206, C.TINT.get(c, C.PANEL), c, 1.5); s.text(x + 16, 112, t, 14.5, bold=True, maxw=186)
        for j, q in enumerate(ps):
            s.circle(x + 26, 146 + j * 36, 10, "#ffffff", c, 1.5); s.text(x + 26, 150 + j * 36, str(j + 1), 11.5, bold=True, anchor="middle"); s.text(x + 46, 150 + j * 36, q, 13)
            if j < 3:
                s.line(x + 26, 158 + j * 36, x + 26, 170 + j * 36, C.INK3, 1.5)
    s.source("This repo's contents, December 2026. The full list is in docs/README.md.")
    s.save("svg/map-routes.svg")


if __name__ == "__main__":
    layers(); crowd(); money(); routes()
