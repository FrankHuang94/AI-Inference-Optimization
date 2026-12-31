"""Pictures for page 4.7 (in-house teams). Data: data/calc/lab_engines.csv, lab_commits.csv, milestones.csv, deals.csv."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import mini_kit as Z
from company_kit import calc

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def engines():
    have = {r["lab"]: r for r in calc("lab_engines.csv")}; want = [("On an open engine today", [("DeepSeek", "DeepInfer, from vLLM", G), ("Z.ai", "on SGLang", G), ("Mistral", "on vLLM", G), ("Meta", "on SGLang", G)]),
            ("Own, after an open one", [("SpaceXSI (once xAI)", "SGLang until November 2026", X), ("Perplexity", "ROSE, before that TensorRT-LLM", X), ("Alibaba", "RTP-LLM, from an old kit of NVIDIA", X)]),
            ("Own, no open base named", [("OpenAI", "", N), ("Anthropic", "", N), ("Google DeepMind", "", N)]), ("", [("ByteDance", "xLLM", N), ("Amazon (Bedrock)", "Mantle", N)]), ("Not stated today", [("Moonshot", "own vLLM in April 2026", C.INK2), ("MiniMax", "", C.INK2), ("Thinking Machines", "served by Crusoe", C.INK2)])]
    names = [a for _, p in want for a, *_ in p]
    if sorted(names) != sorted(have): raise SystemExit(f"lab_engines.csv and the picture differ: {set(names) ^ set(have)}")
    Z.layers("svg/labs-engines.svg", "Eight of fifteen name an open engine as a base, today or earlier", "What the labs have told about the engine behind their models", "; ".join(f"{a}: {b}" for _, p in want for a, b, _ in p), want, "Source: code, filings, papers, job ads and talks, 2023 to 2026, data/calc/lab_engines.csv, grades A to E.", first=150)


def direction():
    rows = [("Toward an engine of their own", [("2023 to 2025", "Perplexity: ROSE", N), ("by 2025", "ByteDance: xLLM; Alibaba: RTP-LLM", N), ("December 2025", "Amazon Bedrock: Mantle, 76 days", N), ("November 2026", "xAI leaves SGLang (press)", N)]), ("Toward open engines", [("2023, 2024", "LinkedIn, Roblox: vLLM", G), ("2025", "Amazon's Rufus: vLLM; Meta: vLLM", G), ("November 2026", "Meta: SGLang for its products", G), ("December 2026", "Cloudflare gives its engine away", G)])]
    Z.layers("svg/labs-direction.svg", "Traffic goes both ways", "Changes of the engine at firms with large traffic of their own", "; ".join(f"{n}: " + ", ".join(f"{a} {b}" for a, b, _ in p) for n, p in rows), rows, "Source: posts, talks and press, 2023 to 2026, rows in data/milestones.csv.", first=150)


def commits():
    d = {}
    for r in calc("lab_commits.csv"): d[r["company"]] = d.get(r["company"], 0) + int(r["commits_by_author_address"])
    pick = ["Mistral", "Meta", "Alibaba (cloud, Qwen)", "Ant Group", "Thinking Machines", "ByteDance", "Cohere", "Amazon", "Google", "Z.ai (Zhipu)", "SpaceX/xAI"]; zero = ["OpenAI", "Anthropic", "DeepSeek", "Moonshot", "MiniMax", "Perplexity", "Cursor"]
    if any(d[z] for z in zero): raise SystemExit("lab_commits.csv: a zero has changed")
    items = [(p.split(" (")[0], d[p], N, f"{d[p]}") for p in sorted(pick, key=lambda p: -d[p])] + [(", ".join(zero[:3]), 0, B, "0"), (", ".join(zero[3:5]), 0, B, "0"), (", ".join(zero[5:]), 0, B, "0")]; total = sum({r["project"]: int(r["project_commits"]) for r in calc("lab_commits.csv")}.values()); rh = next(int(r["author_field"]) for r in calc("vllm_by_company.csv") if r["half"] == "2026 H2" and r["company"] == "Red Hat")
    Z.bars("charts/labs-commits.svg", "Seven labs made no change under their own address", "Changes to vLLM and SGLang, July to December 2026, by the author's company address", items, f"Source: histories of vLLM and SGLang, {total:,} changes, robots left out, our count, grade A. About two thirds of all changes show no company, so every bar is the least. IBM had {d['IBM']}, its Red Hat {rh} more in vLLM.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.27)


def shelf():
    rows = [("Machines", "", [("Anthropic, OpenAI, Meta, Google Cloud", "from clouds and rivals", None), ("tens to hundreds of $B", "", M)]), ("Another kind of chip", "with its software", [("OpenAI at Cerebras", "", None), ("$72.4M in one quarter", "third quarter of 2026, grade A", M)]), ("The whole serving", "of open models", [("Thinking Machines at Crusoe", "", None), ("$65M a year", "September 2026, grade D", M)]), ("Hosting of own models", "", [("Cursor at Together, CoreWeave, Nebius; Perplexity at Crusoe", "", None), ("not given", "", None)]), ("Teams and kernels", "", [("Amazon agrees to buy Decart", "", None), ("about $7.5B", "press, grade E", M)]), ("Access to customers", "", [("Microsoft with Fireworks and Baseten", "", None), ("not given", "", None)])]
    Z.grid("svg/labs-shelf.svg", "What labs with engineers of their own still buy", "Examples of 2025 and 2026", "; ".join(f"{a} {b}: {p[0][0]}, {p[1][0]}" for a, b, p in rows), ("Example", "Value"), rows, "Source: filings, releases and press, 2025 and 2026, rows in data/deals.csv and data/revenue.csv.", first=200)


if __name__ == "__main__":
    engines(); direction(); commits(); shelf()
