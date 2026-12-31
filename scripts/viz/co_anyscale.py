"""Pictures for the Anyscale deep dive. Data: milestones, funding, deals, benchmarks; data/calc/anyscale_control.csv, anyscale_fee.csv, advantage_scores.csv; the case from scripts/calc/anyscale_case.py."""
import sys
from pathlib import Path
from statistics import median
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parents[1] / "calc"))
import palette as C
import chartkit as K
import company_kit as Q
import mini_kit as Z
import anyscale_case as A
from timeline import column_timeline

ME = "anyscale"
N, M, X, B, G = C.COMPUTE, C.MONEY, C.NETWORK, C.BAD, C.GOOD


def doors():
    q = Q.calc("anyscale_fee.csv"); h, f = (median(float(r[k]) for r in q) for k in ("hosted_to_list", "fee_to_list"))
    Q.doors("svg/anyscale-doors.svg", "The fee follows the price of the machine, not the work done on it", "List prices of 31 December 2026", [
        ("In the customer's cloud", "The customer pays the cloud, plus a fee", f"{100 * f:.0f}% of the list price", "On top of the cloud's own bill"),
        ("With machines", "In Anyscale's accounts at AWS, Google, Microsoft", f"{h:.2f} times the list price", "New chips: on request"),
        ("Tokens", "Two DeepSeek models on OpenRouter", "$0.135 and $0.32", "Read and written, a million, after 50% off")],
        "Source: Anyscale price list and the price feed of AWS, December 2026, our division; OpenRouter, 31 December 2026.")


def stack():
    Q.stack("svg/anyscale-stack.svg", "A closed version of its own free program, on engines of others", "Only parts that Anyscale has documented", "The customer's programs in Python",
            [("Own, closed", "sold", N, [("Anyscale Runtime", "faster version of Ray"), ("Control", "machines, users, bills"), ("Workspaces, jobs", "tools for teams")]),
             ("Own, open", "led by Anyscale", G, [("Ray", "spreads work over machines"), ("Ray Serve", "copies, places, routes engines"), ("SkyRL", "with Berkeley's laboratory")]),
             ("Open, by others", "used inside", C.INK2, [("vLLM, SGLang", "compute the answers"), ("HAProxy", "front door"), ("Dynamo's index", "who knows which text")]),
             ("Suppliers", "machines", M, [("The customer's cloud", "or its own hall"), ("AWS, Google, Microsoft", "for the hosted version"), ("First own rentals", "December 2026")])],
            "Source: Anyscale documentation; Ray at commit de9edcc, 30 December 2026.", "Own and closed: Anyscale Runtime. Own and open: Ray, Ray Serve, and SkyRL with Berkeley. Open by others: vLLM, SGLang, HAProxy, Dynamo's index. Suppliers: clouds.")


def control():
    lab = {"Seats on Ray's steering committee": ("seats on the steering committee", X), "Lead maintainers, who break a tie": ("lead maintainers", X), "Changes to Ray, July to December 2026, by address": ("changes, by the address", N), "The same, by person": ("changes, by the person", N)}; q = {r["what"]: r for r in Q.calc("anyscale_control.csv")}
    items = [(n, float(q[w]["share_pct"]), c, f"{float(q[w]['share_pct']):.0f}%  ({int(q[w]['of_which_anyscale']):,} of {int(q[w]['total']):,})") for w, (n, c) in lab.items()]
    Z.bars("charts/anyscale-control.svg", "Ray belongs to a foundation. Its makers still steer it", "Share held by Anyscale's people, founders included", items, "Source: rules and history of Ray, 1 July to 30 December 2026, our count, grade A. By the person: all changes of somebody who used a company address in 2026.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.29)


def scale():
    r = next(q for q in K.rows("benchmarks.csv") if q["benchmark_id"] == "an9-bm-exa-start"); nodes = [64, 128, 256]; sec = [float(x.replace(",", "")) for x in r["throughput"].split("/")]
    items = [(f"{n} machines, {n * 12:,} copies", s, B if s == max(sec) else N, f"{s:,.0f} seconds") for n, s in zip(nodes, sec)] + [("512 machines", None, B, "the start failed")]
    Z.bars("charts/anyscale-scale.svg", "Four times the machines, eleven times the wait", "Seconds until all copies of the engine serve, free Ray in an outside test", items, "Source: ExaServe, 9 September 2026, changed Ray 2.53.0 with vLLM 0.15.0, Llama 3 8B on Intel chips, grade C. Once started, 256 machines answered 27,100 requests a second.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.3)


def case():
    b = [A.blend(*v) for v in A.PRICES.values()]; own = [A.own(v) for v in A.CHIP.values()]; p = list(A.CHIP.values())
    lab = [("Bought: Claude Opus 5.5", C.WAIT), ("Bought: GLM-5.3 at its maker's list price", N), ("Bought: GLM-5.3 at DeepInfra", N), ("Bought: GLM-5.3 at Modular on OpenRouter", N), (f"Own chips, reserved for a year, ${p[0]:.2f} an hour", G), (f"The same with Anyscale's listed fee, ${p[1]:.2f}", G), (f"Anyscale's list price by the hour, ${p[2]:.2f}", M)]
    items = [(n, v, c, f"${v:.2f}") for (n, c), v in zip(lab, b + own)]
    Z.bars("charts/anyscale-case.svg", "The saving hangs on two prices: that of the chip and that of the seller", "Dollars for a million tokens, read and written together, own chips always busy", items, "Source: Anyscale, 10 December 2026: 142 tokens read for each one written, 95% from the cache, 64.3 tokens a second for each B200. Prices of DeepInfra, OpenRouter and Anyscale, December 2026, our arithmetic.", "; ".join(f"{a}: {t}" for a, _, _, t in items), left=.43)


def advantage():
    Q.advantage("charts/anyscale-advantage.svg", ME, "Anyscale", "It steers a widely used program, and little else is hard to copy")


TIMELINE = [("an9-ms-rayfirst16", "First code of Ray, at Berkeley", N), ("an9-ms-raypaper17", "Paper", N), ("rt8-fund-anyscale-a", "Company, $20.7M", M), ("fund_anyscale_2021-12-08_69", "Series C, $1 billion value", M), ("h8-ms-anyscaleep23", "Sells tokens", N), ("an9-ms-keerti24", "Chief executive from outside", C.INK2), ("h8-ms-anyscaleend24", "Closes the token service", B), ("an9-ms-raypytorch25", "Ray goes to a foundation", X),
            ("deal_nscale_anyscale", "Sale to Nscale signed", X), ("an9-ms-kev26", "Hole in Ray on the US list", B), ("rt8-ms-anyscale26", "Sale ended; will rent chips", B), ("or9-ms-anyscaleback26", "Sells tokens again", N), ("an9-ms-raytsc26", "A seat for Google", X)]


def timeline():
    column_timeline("svg/anyscale-timeline.svg", "Twice a seller of tokens, once nearly sold", "Blue: product. Orange: money. Violet: another company or a foundation. Red: trouble or an end.", "Timeline of Ray and Anyscale from February 2016 to December 2026.", TIMELINE, "Source: data/milestones.csv, data/funding.csv and data/deals.csv; code history, prospectus, company posts, 2016 to 2026.")


if __name__ == "__main__":
    doors(); stack(); control(); scale(); case(); advantage(); timeline()
