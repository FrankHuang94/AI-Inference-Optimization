"""Cuts, rises and the index of the best model, for page 5.2 and the price-history explorer.

    python scripts/calc/price_moves.py       # rewrites price_moves.csv and the lines "best model" of price_index.csv

One and the same model: rows of data/calc/price_history.csv with the same seller and the same name, in order of date; ALIAS joins names that mean one model. The off-peak rows of DeepSeek
are left out, its peak rows continue the line of the same model. A change of the price for three tokens read and one written counts once.
A new model against the one that it follows: data/calc/model_successors.csv, for the nine labs since 2025. The one it follows is the last model of the same line, or the former top model if it
opens a line above all others. Its price is the one of the day before. Dearer or cheaper: by more than 2%, three tokens read and one written. A model that opens a smaller or a new line has no row,
nor has one whose forerunner is not in our price table (GLM-4.5, GLM-4.5-Air, kimi-k2, qwen-max, qwen-plus). For Mistral Medium 3 and qwen3-max the table has no price of the day before; the nearest known one is used.
Rises: data/calc/price_rises.csv, by one rule: every step up of the two counts above since 2025, customers who were moved to a dearer model, and more tokens for the same text at an
unchanged price. A price that covers two models at one lab stands in one row.
Best model: geometric mean of the top models of OpenAI and Anthropic (frontier_prices.csv). Google sold no top model at the end of 2023, only its smaller Gemini Pro, so it is left out.
"""
import csv
import math
from collections import defaultdict
from pathlib import Path

CALC = Path(__file__).resolve().parents[2] / "data/calc"
ALIAS = {"DeepSeek-V4-Pro-0813": "DeepSeek-V4-Pro", "DeepSeek-V4-Pro (preview)": "DeepSeek-V4-Pro", "DeepSeek-V4-Flash (preview)": "DeepSeek-V4-Flash", "DeepSeek-V3 (deepseek-chat), opening price": "DeepSeek-V3 (deepseek-chat)",
         "DeepSeek-V2 and V2.5 (deepseek-chat)": "DeepSeek-V2 (deepseek-chat)", "Gemini 2.5 Flash (preview), without thinking": "Gemini 2.5 Flash", "Mistral Large 2 (2407)": "Mistral Large 2", "Claude 2": "Claude 2 and 2.1",
         "models of 40 to 70 billion weights (Llama 2 70B)": "Llama 2 70B", "models of 16 to 80 billion weights (Llama 3 70B)": "models above 16 billion weights (Llama 3.3 70B)"}
LABS = ("OpenAI", "Anthropic")
CALL = (94000, .91, 1000)                                  # tokens read, share of them stored, tokens written: a typical call of an agent


def rows(name):
    with (CALC / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def mix(r):
    return (3 * float(r["input_usd_per_mtok"]) + float(r["output_usd_per_mtok"])) / 4


def same_model():
    """Cuts and rises of one and the same model, by year, by model, and in 2026 at DeepInfra alone, whose prices we could follow by the day."""
    line = defaultdict(list)
    for r in rows("price_history.csv"):
        if "off-peak" in r["model"] or "prompts over" in r["model"] or not (r["date_from"] or r["date_to"]) or not r["input_usd_per_mtok"] or not r["output_usd_per_mtok"]:
            continue
        name = r["model"].split(", peak hours")[0]; line[r["provider"], ALIAS.get(name, name)].append((r["date_from"] or r["date_to"], mix(r)))
    year = defaultdict(lambda: [0, 0]); host = [0, 0]; models = {"kept": 0, "cut": 0, "rise": 0, "both": 0}
    for (seller, _), v in line.items():
        v.sort(); step = [b[1] / a[1] for a, b in zip(v, v[1:]) if abs(b[1] / a[1] - 1) > 1e-6]
        for a, b in zip(v, v[1:]):
            if abs(b[1] / a[1] - 1) > 1e-6:
                year[b[0][:4]][b[1] > a[1]] += 1; host[b[1] > a[1]] += seller == "DeepInfra" and b[0][:4] == "2026"
        models["both" if min(step, default=1) < 1 < max(step, default=1) else "cut" if min(step, default=1) < 1 else "rise" if max(step, default=1) > 1 else "kept"] += 1
    return [dict(year=y, cuts=year[y][0], rises=year[y][1]) for y in sorted(year)], dict(models, models=len(line), deepinfra_cuts=host[0], deepinfra_rises=host[1])


def new_models(first="2026-01-01", last="2026-12-31"):
    """How many new models opened dearer, cheaper or at the same price as the one that they follow."""
    q = [r["direction"] for r in rows("model_successors.csv") if first <= r["date"] <= last]; return {k: q.count(k) for k in ("dearer", "cheaper", "same")}


def top(lab, day):
    return [r for r in rows("frontier_prices.csv") if r["lab"] == lab and r["date_from"] <= day][-1]


def call(r):
    """One call of an agent, without the charge for storing."""
    read, found, out = CALL; new, old, written = float(r["input_usd_per_mtok"]), float(r["cached_input_usd_per_mtok"] or r["input_usd_per_mtok"]), float(r["output_usd_per_mtok"])
    return (read * (1 - found) * new + read * found * old + out * written) / 1e6


def best(value, labs=LABS):
    out = [(f"{y}-12-31", math.prod(value(top(lab, f"{y}-12-31")) for lab in labs) ** (1 / len(labs))) for y in (2023, 2024, 2025, 2026)]
    return [(d, v, 100 * v / out[0][1]) for d, v in out]


def one_score():
    """The price of 75% above guessing on the test GPQA: OpenAI's o3 at its first price, the cheapest model on the market that day, and the cheapest at list prices in July 2026."""
    q = {r["model"] + r["date"]: float(r["price"]) for r in rows("same_ability.csv") if r["series_id"] == "epoch26-gpqa-75"}; end = float(next(r["after"] for r in rows("price_decomposition.csv") if r["chain"].startswith("A") and r["step"] == "0"))
    first, market = q["o3 (high)2025-04-16"], q["Gemini 2.5 Pro2025-04-04"]; early = (254.1 * 1.25 + 1234.4 * 10) / 1e6      # the first version, experimental of 25 March: tokens by the file, at the list price of 4 April
    return dict(openai_first=first, market_then=market, market_first=early, end=end, openai_times=first / end, market_times=market / end, market_times_first=early / end)


def save(name, t):
    with (CALC / name).open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, t[0], lineterminator="\n"); w.writeheader(); w.writerows(t)


if __name__ == "__main__":
    years, models = same_model(); print(years, models); print("new models", {k: new_models(*v) for k, v in (("2025", ("2025-01-01", "2025-12-31")), ("2026", ()), ("to August", ("2026-01-01", "2026-08-31")), ("since September", ("2026-09-01",)))}); save("price_moves.csv", years); index = [r for r in rows("price_index.csv") if not r["line"].startswith("best model")]; new = []
    for name, f, unit in (("best model of the day, chat mix", mix, "USD per million tokens, three read to one written"), ("best model of the day, one call of an agent", call, "USD for 94,000 tokens read, 91% of them stored, and 1,000 written, without the charge for storing")):
        for d, v, i in best(f):
            new.append(dict(line=name, date=d, value=round(v, 4), unit=unit, index_first_100=round(i, 1), source_url="frontier_prices.csv", source_type="estimate", as_of=d, evidence="D" if d < "2024" else "B", notes="Geometric mean of the strongest standard models of OpenAI and Anthropic. Google sold no top model at the end of 2023. Newer models of Anthropic cut a text into about 30% more tokens." + (" Before stored text had a price it counts in full." if f is call else "")))
    save("price_index.csv", [{k: r.get(k, "") for k in index[0]} for r in new + index]); r = rows("price_rises.csv"); print(len(r), "rises,", sum(x["date"] >= "2026" for x in r), "of them in 2026 or on the first day of 2027"); print([(d, round(v, 3), round(i, 1)) for d, v, i in best(mix) + best(call)]); print("with Google", [round(i, 1) for *_, i in best(mix, LABS + ("Google",))]); print(one_score())
