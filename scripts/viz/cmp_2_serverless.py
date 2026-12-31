"""Pictures for comparison 4.5.2 (serverless platforms). Data: data/calc/serverless_bill.csv, serverless_same_machine.csv, serverless_starts.csv, host_security.csv; the sum in scripts/calc/serverless_bill.py."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parents[1] / "calc"))
import palette as C
import chartkit as K
import mini_kit as Z
import serverless_bill as S
from company_kit import calc

N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD
r0 = lambda v: f"${int(v + .5)}"


def bill():
    q = sorted(((s, lo[1], hi[1] if hi else None) for s, _, lo, hi, _ in S.table()), key=lambda t: t[2] or t[1]); items = []
    for s, lo, hi in q:
        items.append((s, hi or lo, B if (hi or lo) > 500 else N, f"{r0(lo)} or more" if hi is None else r0(lo) if hi == lo else f"{r0(lo)} to {r0(hi)}"))
    Z.bars("charts/sls-bill.svg", "Twelve dollars or 770 for the same five hours of work", "A month of 20 calls a day on a small chip, by each seller's default rules", items, "Source: list prices and rules of 31 December 2026, our arithmetic, scripts/calc/serverless_bill.py. Each call: 60 seconds of loading (assumed), 30 of work, then the seller's waiting time. Red: a machine stays on.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.24)


def h100():
    q = [r for r in calc("serverless_same_machine.csv") if r["machine"].startswith("H100")]; have = sorted((r for r in q if r["chip"] == "H100" and r["all_in_usd"]), key=lambda r: float(r["all_in_usd"])); items = [(r["seller"], float(r["all_in_usd"]), N, f"${float(r['all_in_usd']):.2f}") for r in have] + [("Google, AWS, Azure", None, B, "no H100 offered")]
    Z.bars("charts/sls-h100.svg", "For a program that runs all day the hourly price decides", "Dollars for an hour of one H100 with processor and memory", items, "Source: price lists of 31 December 2026, machines of similar size (13 to 16 processor units), data/calc/serverless_same_machine.csv, grade B.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.22)


def starts():
    q = calc("serverless_starts.csv"); pick = lambda p, w, what: next(r for r in q if r["platform"] == p and r["told_by"].startswith(w) and r["what_started"].startswith(what)); rng = lambda r: (float(r["seconds_low"]), float(r["seconds_high"] or r["seconds_low"]))
    rows = [("Runpod, advertised", (.2, .2), M), ("Beam, its own ranking", rng(pick("Beam", "itself", "model")), M), ("Modal, from a copy of memory", rng(pick("Modal", "itself", "model, woken")), M), ("Google Cloud Run, small model", rng(pick("Google Cloud Run", "itself", "model, to the first word")), M), ("Runpod, full start, its own test", rng(pick("Runpod", "itself", "model, full start")), N), ("Runpod, first start of a new endpoint", rng(pick("Runpod", "itself", "model, first start")), N), ("Google Cloud Run, one outsider", rng(pick("Google Cloud Run", "outside", "model")), X), ("AWS Lambda, one outsider", rng(pick("AWS Lambda", "volunteer", "from publishing")), X)]
    items = [(n, b, c, f"{a:g} to {b:g}" if a != b else f"{b:g}") for n, (a, b), c in rows]; low = {n: a for n, (a, b), _ in rows}
    Z.dots("charts/sls-starts.svg", "The advertised start and the real one are minutes apart", "Seconds until a model on a chip answers. Each line to the right is ten times as long", [(a, ([(low[a], c, "o", "")] if low[a] != v else []) + [(v, c, "o", t)]) for a, v, c, t in items], "Source: Runpod, Beam, Modal and Google, 2025 and 2026, own claims (orange, grade D) and own test (blue, grade C); two outsiders with single runs (violet, grades C and E). Models and chips differ.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.36, log=True, ticks=[1, 10, 100], fmt="{:g} s")


def security():
    rows = [("Northflank", "October 2026", [("Break-in", "customers' stored keys taken", B)]), ("Runpod", "September 2026", [("Hole at one site", "other customers' storage could be reached", B)]), ("Beam", "November 2026", [("Three critical holes", "in its open engine beta9", B)]), ("Modal", "July 2026", [("A customer's program misused", "by a test agent of OpenAI; Modal itself not entered", M)]), ("Replicate, Google, Azure", "2024 and 2025", [("Older holes", "found and closed by researchers or the seller", None)]), ("Cloudflare, Google", "parents, September and December", [("Cases at the parent", "the notices do not name Replicate or Cloud Run", None)]), ("Koyeb, Cerebrium, AWS Lambda", "", [("None found", "one search by name", None)])]
    have = {r["host"] for r in calc("host_security.csv")}; need = {"Northflank", "Runpod", "Beam", "Modal", "Replicate", "Koyeb", "Cerebrium", "AWS Lambda"}
    if need - have: raise SystemExit(f"host_security.csv lacks {need - have}")
    Z.grid("svg/sls-security.svg", "Four of ten had a security case in half a year", "Sellers that run strangers' programs, July to December 2026", "; ".join(f"{a} {b}: {p[0][0]}, {p[0][1]}" for a, b, p in rows), ("What was told",), rows, "Source: notices of the sellers, finders and the public list of holes, to 31 December 2026, data/calc/host_security.csv.", legend=[(B, "customers' data at risk or taken"), (M, "case without entry into the seller")], first=250)


if __name__ == "__main__":
    bill(); h100(); starts(); security()
