"""One table of the same outside tests for every token seller among the 35 short profiles (page 4.4).
Reads data/calc/outside_tests.csv, seller_ranks.csv, data/seller_quality.csv and data/benchmarks.csv; writes data/calc/short_tests.csv.
An empty cell means: not in that test. A place is counted among all offers of the same model, the best first.
The math test has 30 questions, so a share is printed as questions. Places carry a letter for the model: D DeepSeek V4.1 Flash 1214, F GLM-5.3-Flash, G GLM-5.4, K Kimi K3.1 Pro, N Nemotron 3.5 Super VL."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "data"
read = lambda n: list(csv.DictReader(open(ROOT / n, encoding="utf-8")))
LETTER = {"DeepSeek V4.1 Flash 1214 (max)": "D", "GLM-5.3-Flash (max)": "F", "GLM-5.4 (max)": "G", "Kimi K3.1 Pro (max)": "K", "Nemotron 3.5 Super VL": "N"}
SELLERS = [  # company_id, name on the page, name in the Epoch file, name in the tool-call check, math row
    ("groq", "Groq", "Groq", "Groq", "e10-bm-aime-groq"), ("cerebras", "Cerebras", "Cerebras", None, "best"), ("sambanova", "SambaNova", "SambaNova", None, None),
    ("aws", "AWS", "Amazon Bedrock", "Amazon Bedrock", "e10-bm-aime-amazon"), ("google_cloud", "Google Cloud", "Google Vertex", "Google Vertex", "e10-bm-aime-google"), ("microsoft", "Microsoft", None, "Microsoft Foundry", "e10-bm-aime-azure"),
    ("nebius", "Nebius", "Nebius", "Nebius", "best"), ("coreweave", "CoreWeave", "Weights & Biases", None, None), ("digitalocean", "DigitalOcean", None, "DigitalOcean", None),
    ("friendliai", "FriendliAI", "FriendliAI", None, None), ("novita_ai", "Novita AI", "Novita", "Novita", "best"), ("multiverse_computing", "Multiverse", None, None, "e10-bm-aime-compactifai"), ("wafer", "Wafer", None, None, None)]


def epoch():
    q, out = read("seller_quality.csv"), {}
    best = {}
    for r in q:
        best[r["group"]] = max(best.get(r["group"], 0), float(r["score"]))
    for r in q:
        out.setdefault(r["seller"], []).append(round(best[r["group"]] - float(r["score"]), 1))
    return out


def main():
    e, tests, ranks = epoch(), read("calc/outside_tests.csv"), read("calc/seller_ranks.csv")
    bench = read("benchmarks.csv"); key = list(bench[0])[0]; math = {r[key]: r for r in bench if r[key].startswith("e10-bm-aime-")}; col = next(k for k in bench[0] if math["e10-bm-aime-groq"][k] == "86.7")
    rows = []
    for cid, name, ep, tool, m in SELLERS:
        t25 = [r for r in tests if r["test"] == "moonshot-2025" and r["seller"] == tool]; t26 = [r for r in tests if r["test"] == "moonshot-2026" and r["seller"] == tool]; mom = [r for r in tests if r["test"] == "moonshot-2025-moment" and r["seller"] == tool]; pct = "" if not m else math["e10-bm-aime-best"][col] if m == "best" else math[m][col]
        pl = [f"{LETTER[r['model']]} {r['speed_rank']} of {r['endpoints']}" + (" (fast tier)" if "fast" in r["tier"].lower() or "high speed" in r["tier"].lower() else "") for r in sorted(ranks, key=lambda r: LETTER[r["model"]]) if r["company_id"] == cid]; v = e.get(ep, []) if ep else []
        rows.append({"company_id": cid, "name": name, "math_aug_2025_pct": pct, "math_right_of_30": "" if not pct else round(float(pct) * .3),
                     "epoch_dec_2025_points_behind": "" if not v else f"{min(v):g} to {max(v):g}", "epoch_results": len(v) or "",
                     "tools_nov_2025_pct": "; ".join(f"{r['result']} ({r['model']})" for r in t25), "tools_moment_nov_2025": "; ".join(f"{r['result']} ({r['model']})" for r in mom), "tools_late_2026_pct": "; ".join(r["result"] for r in t26),
                     "places_by_time_dec_2026": "; ".join(pl), "as_of": "2026-12-31"})
    with open(ROOT / "calc/short_tests.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
    for r in rows:
        print(*r.values(), sep=" | ")


if __name__ == "__main__":
    main()
