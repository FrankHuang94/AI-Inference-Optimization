"""Build the offline pages in docs/interactive from scripts/interactive: shared style + page + data from data/*.csv, in one file each.

    python scripts/build_interactive.py           # write the pages
    python scripts/build_interactive.py --check   # fail if a page is out of date
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC, OUT = ROOT / "scripts/interactive", ROOT / "docs/interactive"


def rows(name):
    with (ROOT / "data" / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


num = lambda v: float(v) if v not in ("", None) else None


def models():
    """Models with a published configuration. Cache size per token follows the attention type."""
    return [dict(id=r["model_id"], name=r["name"], params=num(r["total_params_b"]), active=num(r["active_params_b"]), kv=num(r["kv_bytes_per_token"]), fixed=num(r["kv_fixed_bytes"]) or 0, width=num(r["attn_width"]),
                 bytes=num(r["bytes_per_weight"]), context=num(r["context_tokens"]), kind=r["attention"], simple=r["simple_formula"], url=r["source_url"]) for r in rows("models.csv")]


def chips():
    out = []
    for r in rows("hardware_generations.csv"):
        if r["memory_gb"] and r["bandwidth_tb_s"] and (r["fp8_tflops"] or r["fp16_tflops"]):
            out.append(dict(id=r["hardware_id"], name=r["name"], memory=num(r["memory_gb"]), bw=num(r["bandwidth_tb_s"]), fp16=num(r["fp16_tflops"]), fp8=num(r["fp8_tflops"]), fp4=num(r["fp4_tflops"]), status=r["status"], url=r["source_url"]))
    return out


def events():
    company = ("bt-ms-", "fw8-", "tg8-", "md8-", "fal8-", "di8-", "en8-", "tm8-", "h8-", "rt8-", "lb8-")      # corporate events without a technique belong to the company pages
    rs = [r for r in rows("milestones.csv") if r["technique_id"] or not r["milestone_id"].startswith(company)]
    name = {r["milestone_id"]: r["event"].split(":")[0] for r in rows("milestones.csv")}
    built = lambda s: "; ".join(name.get(x.strip(), x.strip()) for x in s.split(";") if x.strip())
    return [dict(id=r["milestone_id"], d=r["date"], e=r["event"], t=r["type"], o=r["organization"], s=r["significance"], b=built(r["built_on"]), q=r["technique_id"], u=r["source_url"], g=r["evidence"])
            for r in sorted(rs, key=lambda r: r["date"])]


def curve():
    """One measured machine at nine loads: InferenceX, MiniMax-M2.5 on four H200 chips."""
    r = [q for q in rows("curves.csv") if q["curve_id"] == "f-cv-m25-h200"]
    return sorted((dict(n=int(q["concurrency"]), u=num(q["speed_per_user_tps"]), first=num(q["ttft_median_s"]), cost=num(q["cost_usd_per_mtok_total"])) for q in r), key=lambda q: q["n"])


def read_time():
    """A fixed start and a cost for each prompt token, from two measured prompt lengths on the same idle machine (seconds)."""
    t8, t1 = (num([q for q in rows("curves.csv") if q["curve_id"] == c and q["concurrency"] == "1"][0]["ttft_median_s"]) for c in ("f-cv-m25-h200", "f-cv-m25-h200-short"))
    per = (t8 - t1) / (.9 * (8192 - 1024))
    return dict(start=round(t1 - .9 * 1024 * per, 4), per=round(per, 9))


def grids():
    """Measured pairs of techniques, as written by labs/technique-stacking/lab.py."""
    r = json.loads((ROOT / "labs/technique-stacking/results.json").read_text())
    cut = lambda ps: [{k: round(v, 4) for k, v in p.items()} for p in ps]
    return [dict(name=g["name"], size=g["size"], second="speculation", points=cut(g["points"])) for g in r["grids"]] + [dict(name="MiniMax-M3 on MI355X", size=g["size"], second="a split fleet", points=cut(g["points"])) for g in r["split"]]


def companies():
    """Every company with its rounds, revenue figures and deals. Reported talks are kept apart from announced rounds."""
    import sys
    import yaml
    sys.path.insert(0, str(ROOT / "scripts/calc"))
    from industry import KINDS, new_money
    by = lambda name, key="company_id": {k: [r for r in rows(name) if r[key] == k] for k in {r[key] for r in rows(name)}}
    fund, rev = by("funding.csv"), by("revenue.csv"); deals = rows("deals.csv")
    page = {p["path"].split("/")[-1][:-3].replace("-", "_"): p["path"] for p in yaml.safe_load((ROOT / "data/outline.yml").read_text())["pages"] if p["type"] == "company_deep_dive" and p["status"] != "planned"}
    out = []; line = {r["company_id"]: r["line_since"] for r in rows("calc/company_life.csv")}
    for c in sorted(rows("companies.csv"), key=lambda r: r["name"].lower()):
        i = c["company_id"]; f = sorted(fund.get(i, []), key=lambda r: r["date"]); done = [r for r in f if r["status"] != "reported"]
        val = [num(r["valuation_usd_m"]) for r in done if r["valuation_usd_m"]]
        words = [w for w in (c["name"], c["name"].split(" (")[0]) if w]
        mine = [d for d in deals if any(re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", d["buyer"] + " | " + d["target"]) for w in words)]
        r = dict(i=i, n=c["name"], g=c["group"], c=c["country"], f=c["founded"], p=c["product"], q=c["techniques"].replace(" ", ""), l=c["open_source_link"], b=c["business_model"], o=c["compute_ownership"], cu=c["customers"], h=c["headcount"], t=c["status"],
                 w=c["software_or_services"] == "yes", e=c["ended"], u=c["source_url"], gr=c["evidence"], d=c["as_of"], r=round(sum(num(x["amount_usd_m"]) for x in f if new_money(x)), 1) or None, v=val[-1] if val else None,
                 pg="https://github.com/FrankHuang94/AI-Inference-Optimization/blob/main/" + page[i] if i in page else "",
                 rs=[dict(d=x["date"], n=x["round"], a=num(x["amount_usd_m"]), v=num(x["valuation_usd_m"]), vb=x["valuation_basis"], l=x["lead_investors"], s=x["status"], u=x["source_url"], g=x["evidence"]) for x in f],
                 re=[dict(a=num(x["figure_usd_m"]), q=x["qualifier"], t=x["type"], p=x["period"], w=x["said_by"], u=x["source_url"], g=x["evidence"], **({"o": 1} if re.search(r"\bonly\b", " ".join((x["period"], x["qualifier"], x["notes"][:60]))) else {})) for x in sorted(rev.get(i, []), key=lambda x: x["as_of"])],
                 ds=[dict(d=x["date"], b=x["buyer"], t=x["target"], k=x["structure"], a=num(x["price_usd_m"]), s=x["status"], u=x["source_url"], g=x["evidence"]) for x in sorted(mine, key=lambda x: x["date"])])
        trace = [int(d[:4]) for d in [x["date"] for x in f] + [x["date"] for x in mine] + [c["ended"]] if d]
        if line.get(i):
            r["ls"] = line[i]                                                     # a large firm: since when it runs this business
        r["y0"] = int((line.get(i) or c["founded"])[:4]) if c["founded"] else min(trace + [2026])      # first year on the map; without a year of founding the first trace in our files, and the page marks it
        sale = [d for d in sorted(mine, key=lambda x: x["date"]) if any(d["target"].startswith(w) for w in words) and d["structure"] in ("acquisition", "asset_purchase", "license_and_hire", "hire", "merger") and d["status"] in ("completed", "announced")]
        if sale and c["status"] in ("acquired", "license_and_hire", "acquisition_pending"):
            r["sb"] = dict(b=sale[-1]["buyer"], d=sale[-1]["date"], k=sale[-1]["structure"])
        r["x"] = " ".join([r["n"], r["p"], r["c"], r["b"], r["cu"], r["q"], c["group"].replace("_", " ")]).lower()
        out.append(r)
    return out


SIX = ("vllm", "sglang", "tensorrt-llm", "llama-cpp", "dynamo", "llm-d")


def matrix():
    return [dict(t=r["technique_id"], n=r["short_name"], **{i: r[i] for i in SIX}) for r in rows("calc/engine_matrix.csv")]


def features():
    return [dict(e=r["framework_id"], t=r["technique_id"], f=r["feature"], s=r["supported"], v="" if r["since_version"] == "not checked" else r["since_version"], m=r["maturity"], u=r["doc_link"]) for r in rows("framework_features.csv") if r["framework_id"] in SIX and r["technique_id"]]


def frameworks():
    return [dict(id=r["framework_id"], n=r["name"], l=r["layer"], f=r["first_release"][:7], v=r["latest_version"], d=r["latest_version_date"], p=r["pinned_version"] or r["latest_version"], i=r["licence"], o=r["lead_organization"], c=r["chips_supported"], s=r["status"], u=r["repo_url"])
            for r in sorted(rows("frameworks.csv"), key=lambda r: r["name"].lower())]


def pairs():
    """Pairs of public runs of two engines: work of the first divided by work of the second at a low, a middle and a high speed for each user."""
    out = [dict(k="SGLang against vLLM", m=r["model"], c=r["chip"].upper(), l=r["layout"], v=[round(num(r[x + "_speed_tps"])) for x in ("low", "middle", "high")], r=[num(r[x + "_ratio"]) for x in ("low", "middle", "high")], d=f"{r['sglang_run']} and {r['vllm_run']}")
           for r in rows("calc/sglang_vllm_pairs.csv")]
    g = {}
    for r in rows("calc/trt_ratios.csv"):
        g.setdefault((r["test"], r["trt_series"], r["rival"] if r["rival"] in ("vLLM", "SGLang") else "SGLang" if "sglang" in r["rival_series"] else "vLLM", r["trt_date"], r["rival_date"]), []).append((num(r["speed_per_user"]), num(r["ratio"])))
    for (test, series, rival, d1, d2), v in g.items():
        v.sort(); q = (v[0], v[len(v) // 2], v[-1]); model, *rest = test.split(", ")
        out.append(dict(k=f"TensorRT-LLM against {rival}", m=model + (", chat" if "k in" in test else ""), c=series.split("_")[0].upper() + (", no guessing" if "no speculation" in test else ", guessing" if "MTP" in test else ""), l="split" if "dynamo" in series else "one server", v=[round(x[0]) for x in q], r=[x[1] for x in q], d=f"{d1} and {d2}"))
    return out


MACHINES = [("B200, vLLM, 17 December", "b200", "vllm", "2026-12-17", ("4", "8")), ("B300, vLLM, 10 November", "b300", "vllm", "2026-11-10", ("4", "8")), ("GB300 rack, Dynamo with SGLang, 23 December", "gb300", "dynamo-sglang", "2026-12-23", None), ("GB300, four chips, vLLM, 10 November", "gb300", "vllm", "2026-11-10", None),
            ("AMD MI355X, vLLM, 21 December", "mi355x", "vllm", "2026-12-21", None), ("H200, vLLM, 12 December", "h200", "vllm", "2026-12-12", None), ("H100, vLLM, 16 December", "h100", "vllm", "2026-12-16", None)]
OFFPEAK = [.15, .003, .60]            # DeepSeek's own price for V4.1 Flash 1214 outside its peak hours, row w-pr-ds-02 of prices.csv


def work():
    """Measured work of one chip, coding sessions with DeepSeek V4.1 Flash. A point that another one beats in speed and in work is left out."""
    out = []; q = [r for r in rows("calc/work_points.csv") if r["load"] == "coding agent"]; sys.path.insert(0, str(ROOT / "scripts/calc")); from token_cost import example, machine; know = {r["chip"]: r for r in rows("calc/machine_defaults.csv")}
    for name, chip, engine, date, _ in MACHINES:
        pts, most = [], 0
        for r in sorted((r for r in q if (r["chip"], r["engine"], r["date"]) == (chip, engine, date)), key=lambda r: -num(r["speed_9_of_10"])):
            if num(r["total_tps_chip"]) > most:
                most = num(r["total_tps_chip"]); pts.append(dict(s=round(num(r["speed_9_of_10"])), n=num(r["new_tps_chip"]), c=num(r["cached_tps_chip"]), w=num(r["written_tps_chip"]), i=num(r["mean_input"]), o=num(r["mean_output"]), f=num(r["found_share"]), k=int(num(r["chips"])), id=r["result_id"]))
        h = example(**machine(chip)); m = know[chip]; d = dict(price=num(m["all_in_usd_chip"]), kw=num(m["kw_average"]), rated=num(m["kw_rated"]), hour=num(m["by_the_hour"]), three=num(m["three_years"]), own=round(sum(h.values()) - h["people"], 2), left=m["worth_2030"], note=f"{m['price_from']} (grade {m['evidence']}). Rents: {m['rents_from'][0].lower() + m['rents_from'][1:]}.")
        out.append(dict(name=name, chip=chip, model="DeepSeek V4.1 Flash", date=f"{int(date[8:])} {'November' if date[5:7] == '11' else 'December'} 2026", price=OFFPEAK, d=d, pts=pts[::-1]))
    return out


def cost_inputs():
    return dict({r["input"]: num(r["value"]) for r in rows("calc/cost_inputs.csv")}, old=[m[1] for m in MACHINES].index("h200"))


def offers():
    """Price tags for DeepSeek V4.1 Flash 1214 at OpenRouter on 31 December 2026, each with its measured speed and discount."""
    q = {r["offer"]: r for r in rows("calc/price_round_offers.csv")}; tag = lambda r: [num(r["input"]), num(r["cached"] or r["input"]), num(r["output"])]; cut = lambda r: num(r["discount"] or 0); speed = lambda r: num(r["tokens_per_s"] or 0)
    order = [q[x["offer"]] for x in rows("calc/price_war_offers.csv") if x["offer"] in q]; best = {}
    for r in order:                                                         # the cheapest offer of each seller, then the seller in the middle
        best.setdefault(r["seller"], r)
    best = list(best.values()); mid = best[len(best) // 2]; low = order[0]; steady = next(r for r in order if not cut(r) and not re.search("spot|flex|batch", r["offer"])); fast = next(r for r in order if speed(r) >= 390 and not cut(r)); top = order[-1]
    one = lambda n, r: dict(n=n, p=tag(r), s=round(speed(r)))
    return [one(f"Cheapest offer: {low['seller']}, {100 * cut(low):.0f}% off for now", low), one(f"Cheapest without a discount: {steady['seller']}", steady), one(f"In the middle of {len(best)} sellers: {mid['seller']}", mid), dict(n="The maker, cheap hours", p=OFFPEAK, s=round(speed(q["deepseek"]))), dict(n="The maker, dear hours", p=[2 * x for x in OFFPEAK], s=round(speed(q["deepseek"]))),
            one(f"Cheapest steady offer above 390 tokens a second: {fast['seller']}", fast), one(f"Dearest offer: {top['seller']}", top)]


def price_history():
    """Dated list prices of 13 sellers since November 2021. An empty end means: still on the list, or the end is not known."""
    out = []
    for r in rows("calc/price_history.csv"):
        if not r["input_usd_per_mtok"] or not r["output_usd_per_mtok"] or not r["date_from"] or r["date_from"] > "2026-12-31":
            continue
        out.append([r["provider"].replace(" (international)", ""), r["model"], r["kind"], r["date_from"], r["date_to"] or (r["as_of"] if "END NOT KNOWN" in r["notes"] else ""), num(r["input_usd_per_mtok"]), num(r["cached_input_usd_per_mtok"]), num(r["output_usd_per_mtok"]), r["change_note"], r["source_url"], r["evidence"], int(r["reads_up_to"] or 0)])
    return sorted(out, key=lambda r: (r[3], r[0], r[1]))


def tops():
    """The top standard model of nine labs by date, as on page 5.2: [lab, model, first day, new, stored, written, most tokens that it reads if fewer than 100,000]. Google had none before May 2024."""
    most = {r["price_id"]: int(r["reads_up_to"] or 0) for r in rows("calc/price_history.csv")}
    return [[r["lab"].replace(" (international)", ""), r["model"], r["date_from"], num(r["input_usd_per_mtok"]), num(r["cached_input_usd_per_mtok"]), num(r["output_usd_per_mtok"]), most.get(r["price_id"], 0)] for r in rows("calc/frontier_prices.csv") if not r["model"].startswith("Gemini 1.0")]


def abilities():
    """The cheapest model that reached a fixed share of right answers, by date (Epoch AI 2026)."""
    g = {}
    for r in rows("calc/same_ability.csv"):
        if r["study"] == "Epoch AI 2026":
            g.setdefault((r["test"], r["level"]), []).append([r["date"], num(r["price"]), r["model"]])
    for k, p in g.items():                                                 # only what was the cheapest of its day
        p.sort(); g[k] = [x for i, x in enumerate(p) if all(x[1] < y[1] for y in p[:i])]
    return [dict(t=t, l=l, p=p) for (t, l), p in g.items() if len(p) > 1]


DATA = {"PRICES": price_history, "TOPS": tops, "ABILITY": abilities, "WORK": work, "COSTIN": cost_inputs, "OFFERS": offers, "MATRIX": matrix, "FEATURES": features, "FRAMEWORKS": frameworks, "PAIRS": pairs, "COMPANIES": companies, "GRIDS": grids, "READ": read_time, "CURVE": curve, "MODELS": models, "CHIPS": chips, "EVENTS": events}


def build(p):
    s = p.read_text(encoding="utf-8").replace("/*BASE*/", (SRC / "base.css").read_text(encoding="utf-8").strip()).replace("/*LIB*/", (SRC / "lib.js").read_text(encoding="utf-8").strip())
    for k, f in DATA.items():
        if f"/*{k}*/" in s:
            s = s.replace(f"/*{k}*/", json.dumps(f(), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
    return s


bad = 0
for p in sorted(SRC.glob("*.html")):
    s, o = build(p), ROOT / "docs/database.html" if p.name == "database.html" else OUT / p.name
    if "--check" in sys.argv:
        if not o.exists() or o.read_text(encoding="utf-8") != s:
            print(f"  ERROR: {o.relative_to(ROOT)} is out of date; run `make interactive`"); bad += 1
    else:
        o.write_text(s, encoding="utf-8"); print("wrote", o)
if "--check" in sys.argv:
    print(f"[{'FAIL' if bad else 'ok'}] interactive pages match their sources")
sys.exit(1 if bad else 0)
