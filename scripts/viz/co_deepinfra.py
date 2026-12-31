"""Pictures for the DeepInfra deep dive. Data: milestones, funding, gpu_prices; data/calc/deepinfra_price_rank.csv, deepinfra_price_history.csv, seller_ranks.csv."""
import datetime as D
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import palette as C
import chartkit as K
import company_kit as Q
from timeline import column_timeline

ME = "deepinfra"
N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def timeline():
    column_timeline("svg/deepinfra-timeline.svg", "The same business from the first day, only larger", "Blue: product. Orange: money. Violet: partner. Green: growth.",
                    "Timeline of DeepInfra from September 2022 to December 2026.",
                    [("di8-ms-founded", "Founded by three builders of the messenger imo", C.INK2), ("di8-ms-llama2", "Llama 2 for $1 a million tokens; first offer on 2 August", N), ("di8-ms-stealth", "Comes out of hiding with $8M", M), ("di8-fund-deepinfra-a", "Series A, $18M", M), ("di8-ms-blackwell", "With NVIDIA: one model at a quarter of the cost", X), ("di8-ms-hf", "Can be chosen on Hugging Face", X),
                     ("fund_deepinfra_2026-05-04_20", "Series B, $107M; nearly 5 trillion tokens a week", M), ("di8-ms-toronto", "First site outside the US, in Toronto", N), ("di8-ms-arr100", "Run rate above $105M; 22 trillion tokens a week", G), ("di8-ms-tok40", "More than 40 trillion tokens a week, by its own word", G)],
                    "Source: data/milestones.csv and data/funding.csv; company posts and an interview, 2022 to 2026.")


def doors():
    Q.doors("svg/deepinfra-doors.svg", "Tokens, chips by the minute, or a whole cluster that you own", "List prices of 30 December 2026",
            [("Shared service", "More than 200 open models behind one address", "Pay per million tokens", "DeepSeek V4.1 Flash 1214: $0.098 in, $0.294 out"), ("Private endpoints and chips", "Your model, or a bare machine, by the minute", "Pay per GPU-hour", "H100 at $2.90, B300 at $5.89"),
             ("DeepCluster", "You buy 256 to 5,000 chips; DeepInfra builds and runs them", "Five-year contract", "About $2.80 a chip-hour, all included"), ("Sandboxes", "Closed rooms in which agents run code", "Pay per hour or month", "From $0.054 an hour")],
            "Source: DeepInfra price pages, opened 30 December 2026.")


def stack():
    Q.stack("svg/deepinfra-stack.svg", "Other people's engines on its own machines", "Only parts that DeepInfra or its public code shows", "Customers: Latitude, LiveKit, Venice AI; many through the marketplace OpenRouter",
            [("Private", "own code", C.COMPUTE, [("About 900 changes", "to copies of the open engines; visible, but not sent back"), ("Router and price classes", "Priority, Flex and Batch")]),
             ("Open source", "anyone can use it", C.INK2, [("vLLM, TensorRT-LLM, SGLang", "it names each as an engine"), ("NVIDIA Dynamo", "spreads work over machines"), ("ModelOpt", "packs weights into 4 bits")]),
             ("Owned", "in rented halls", C.INK, [("NVIDIA chips only", "from A100 to B300; number not published"), ("Eight sites in the US", "a ninth, in Canada, is announced")])],
            "Source: DeepInfra posts of June and December 2026; git history of its public copies, 30 December 2026.",
            "Private: about 900 different changes to copies of open engines, router and price classes. Open source: vLLM, TensorRT-LLM, SGLang, Dynamo, ModelOpt. Owned: NVIDIA chips in eight rented halls in the United States; a ninth, in Canada, is announced.")


def ranks():
    Q.ranks("charts/deepinfra-ranks.svg", ME, "DeepInfra", "Cheap on DeepSeek, not on Kimi; seldom fast", "DeepInfra's place among all measured offers of each model, 30 December 2026. Left is best.")


def place():
    r = [q for q in Q.calc("deepinfra_price_rank.csv") if int(q["sellers"]) >= 7]
    name = {"deepseek/deepseek-v4.1-flash-1214": "DeepSeek V4.1 Flash 1214", "deepseek/deepseek-v4.1-flash-1017": "DeepSeek V4.1 Flash 1017", "deepseek/deepseek-v4.1-flash": "DeepSeek V4.1 Flash", "z-ai/glm-5.3-flash": "GLM-5.3-Flash", "z-ai/glm-5.3": "GLM-5.3", "z-ai/glm-5.4": "GLM-5.4", "moonshotai/kimi-k3.1-pro": "Kimi K3.1 Pro",
            "qwen/qwen3.8-27b": "Qwen3.8 27B", "openai/gpt-oss-120b": "gpt-oss-120b (2025)", "meta-llama/llama-3.3-70b-instruct": "Llama 3.3 70B (2024)", "deepseek/deepseek-v4-pro-0813": "DeepSeek V4 Pro 0813", "qwen/qwen4-35b-a3b": "Qwen4 35B"}
    r.sort(key=lambda q: int(q["rank_agent_turn"]) / int(q["sellers"])); n = len(r); H = 1.55 + .42 * n
    fig, ax = K.figure("The cheapest only on the oldest model", "DeepInfra's place by price for one typical turn of a coding agent, among all sellers on OpenRouter. Left is cheapest.", h=H, left=.27, bottom=.1, top=1 - .95 / H, right=.95)
    for i, q in enumerate(reversed(r)):
        k, t = int(q["rank_agent_turn"]), int(q["sellers"]); ax.scatter(range(1, t + 1), [i] * t, s=16, color=C.GRID, zorder=2); ax.scatter([k], [i], s=110, marker="D", color=C.MONEY, edgecolors="white", linewidths=1.4, zorder=4)
        ax.text(k, i + .2, str(k), ha="center", va="bottom", fontweight="bold", fontsize=10); ax.text(t + .8, i, f"of {t}", va="center", fontsize=9.5, color=C.INK2)
    ax.set_yticks(range(n), [name[q["model"]] for q in reversed(r)]); ax.set_xticks([1, 10, 20, 30, 40], ["1st", "10th", "20th", "30th", "40th"]); ax.set_xlim(-.3, 50); ax.set_ylim(-.6, n - .3); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/deepinfra-place.svg", "Source: OpenRouter's public prices, 30 December 2026, our calculation in data/calc/deepinfra_price_rank.csv. One turn: 40,665 prompt tokens, 95% of them cached, and 753 tokens of answer. Standard tiers; models with at least seven sellers.",
           "DeepInfra's place by price", "; ".join(f"{name[q['model']]}: {q['rank_agent_turn']} of {q['sellers']}" for q in r))


def latitude():
    v = [("a dense model\non H200, format not stated", 100), ("a model of experts\non H200, 8 bits", 20), ("the same\non B200", 10), ("the same\nin 4 bits", 5)]; why = ["", "5 times:\nanother model,\nperhaps other bits", "2 times:\nanother chip", "2 times:\nfewer bits"]
    fig, ax = K.figure("The famous 20 times has three parts. The largest is another model", "US cents for a million tokens, as published by DeepInfra and NVIDIA, February 2026", h=4.5, bottom=.2)
    for i, (t, c) in enumerate(v):
        ax.bar(i, c, width=.5, color=C.MONEY); ax.text(i, c + 2, f"{c}¢", ha="center", fontweight="bold", fontsize=12)
        if i:
            ax.text(i, c + 14, why[i], ha="center", va="bottom", fontsize=10.5)
    ax.set_xticks(range(4), [q[0] for q in v], fontsize=10); ax.set_ylim(0, 112); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False)
    K.save(fig, "charts/deepinfra-latitude.svg", "Source: DeepInfra and NVIDIA, 12 February 2026, grade D. The dense model has 405 billion weights; the model of experts has 400 billion, of which 17 billion work on each token. The number format of the dense model, load, lengths and what the cost contains are not stated.",
           "Cost of a million tokens in four steps", "100 cents for a dense model on H200 with an unstated number format, 20 for an expert model on H200 in 8 bits, 10 on B200, 5 in 4 bits.")


def bill():
    text = [("already read\n(cached)", 95, C.MEMORY), ("new", 5, N)]; cost = [("cached\nprompt", .33, C.MEMORY), ("new prompt", .59, N), ("thinking", .41, C.INK2), ("not explained,\nprobably answers", .24, C.WAIT)]
    fig, axs = K.plt.subplots(2, 1, figsize=(9.6, 3.9)); fig.subplots_adjust(top=.72, bottom=.12, left=.16, right=.97, hspace=.75)
    fig.text(.03, 1 - .32 / 3.9, "95% of the prompt is a fifth of the bill", fontsize=14.5, fontweight="bold", va="center"); fig.text(.03, 1 - .62 / 3.9, "1,440 turns of a coding agent on DeepSeek V4.1 Flash 1017 at DeepInfra, November 2026: $1.57".replace("$", "\\$"), fontsize=10.5, color=C.INK2, va="center")
    for ax, items, lab, f in ((axs[0], text, "Prompt text", "{:g}%"), (axs[1], cost, "Bill", "${:.2f}")):
        x = 0; tot = sum(v for _, v, _ in items)
        for t, v, c in items:
            w = v / tot * 100; ax.barh(0, w, left=x, height=.62, color=c, edgecolor=C.SURFACE, lw=2); ax.text(x + w / 2, 0, f.format(v).replace("$", "\\$"), ha="center", va="center", color="white" if c != C.WAIT else C.INK, fontweight="bold", fontsize=11); ax.text(x + w / 2, -.42, t, ha="center", va="top", fontsize=9.5); x += w
        ax.set_yticks([0], [lab], fontweight="bold"); ax.set_xticks([]); ax.set_xlim(0, 100.2); ax.set_ylim(-.95, .4); ax.grid(False); [s.set_visible(False) for s in ax.spines.values()]
    K.save(fig, "charts/deepinfra-bill.svg", "Source: test by Keln, a rival, 3 and 4 November 2026 (grade D); list prices of that week, $0.20 new, $0.006 cached, $0.60 out; the split is our calculation.", "What an agent's bill consists of", "Prompt text: 95 percent cached, 5 percent new. Bill of 1.57 dollars: cached prompt 0.33, new prompt 0.59, thinking 0.41, not explained 0.24.")


def history():
    h = Q.calc("deepinfra_price_history.csv"); day = D.date.fromisoformat
    pick = [("GLM-5.3", "GLM-5.3", N), ("DeepSeek-V4.1-Flash", "DeepSeek V4.1 Flash", M), ("Qwen3.8-27B", "Qwen3.8 27B", C.MEMORY), ("GLM-4.6", "GLM-4.6", C.INK2), ("Kimi-K3", "Kimi K3", X)]
    fig, ax = K.figure("Most new models get cheaper within weeks. Two got dearer", "DeepInfra's list price for output, first price of each model = 100", h=4.7, bottom=.14, right=.75)
    for k, n, c in pick:
        p = [(day(q["catalog_date"]), float(q["output_usd_per_mtok"])) for q in h if q["model"] == k]; f = p[0][1]; x = [a for a, _ in p] + [D.date(2026, 12, 30)]; y = [100 * b / f for _, b in p]; y.append(y[-1])
        ax.step(x, y, where="post", color=c, lw=2.4); ax.scatter(x[:1], y[:1], s=50, color=c, zorder=4); last = p[-1][1]
        ax.text(D.date(2027, 1, 5), y[-1] + {"GLM-5.3": -3.5, "Qwen3.8-27B": 3.5}.get(k, 0), f"{n}: \\${last:g}", va="center", fontsize=10)
    ax.axhline(100, color=C.INK2, lw=1, ls=(0, (6, 4))); ax.set_ylim(0, 125); ax.set_yticks([0, 25, 50, 75, 100]); ax.set_xlim(D.date(2026, 2, 1), D.date(2027, 1, 1)); ax.set_xticks([D.date(2026, m, 1) for m in (3, 6, 9, 12)], ["Mar 2026", "Jun", "Sep", "Dec"]); ax.grid(axis="x", visible=False)
    K.save(fig, "charts/deepinfra-history.svg", "Source: the public catalog models.dev with dated entries, checked on 30 December 2026 against DeepInfra's own list (110 of 114 prices equal); data/calc/deepinfra_price_history.csv. At the right: dollars per million output tokens today.",
           "List prices at DeepInfra over time", "GLM-5.3 fell from 4.40 to 2.50 dollars in three months, DeepSeek V4.1 Flash from 1.20 to 0.42, Qwen3.8 27B from 3.00 to 1.875. GLM-4.6 rose from 1.74 to 2.00, Kimi K3 from 13.50 to 14.25.")


def own():
    q = Q.calc("b300_own_or_rent.csv"); mine = next(float(r["usd_per_gpu_hour"]) for r in K.rows("gpu_prices.csv") if r["provider"] == "DeepInfra" and "B300" in r["gpu"].split() and not any(k in r["terms"].lower() for k in ("old price", "taken back", "reserved", "spot", "cluster")))
    items = [(r["what"], float(r["usd_per_b300_hour"]), C.TINT[M] if r["kind"] == "owner" else C.WAIT) for r in q]; items.insert(4, ("Tenant without a contract at DeepInfra", mine, M))
    fig, ax = K.figure("Spread over three years owning costs 18% less, but the contract runs five", "US dollars for one hour of a B300. Light: all costs of an owner. Gray and orange: rent.", h=4.6, left=.44, bottom=.13)
    for i, (t, v, c) in enumerate(reversed(items)):
        ax.barh(i, v, height=.58, color=c, edgecolor=M if c == C.TINT[M] else "none", lw=1.4); ax.text(v + .2, i, f"\\${v:.2f}", va="center", fontweight="bold")
    ax.set_yticks(range(len(items)), [q[0] for q in reversed(items)], fontsize=10); ax.set_xlim(0, 21); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    K.save(fig, "charts/deepinfra-own.svg", "Source: DeepInfra, 28 December 2026 (a sales page, grade C), with rents from American Compute, 1 December 2026; data/calc/b300_own_or_rent.csv and gpu_prices.csv. The \\$2.80 needs a chip that stays useful and busy for five years.", "One hour of a B300, owned and rented", "; ".join(f"{t} {v:.2f} dollars" for t, v, _ in items))


def advantage():
    Q.advantage("charts/deepinfra-advantage.svg", ME, "DeepInfra", "Its own machines are the main strength; little else holds a customer")


if __name__ == "__main__":
    timeline(); doors(); stack(); ranks(); place(); latitude(); bill(); history(); own(); advantage()
