"""Parts 5 and 6: the calculators in the offline pages use the formulas of scripts/calc/token_cost.py, and the numbers on the pages are those of the tables."""
import csv
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/calc"))
import token_cost as T  # noqa: E402


def rows(name):
    with (ROOT / "data" / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def page(name):
    return re.sub(r"\s+", " ", (ROOT / "docs" / name).read_text(encoding="utf-8"))


def js(name, expression):
    """Evaluate an expression with the exported functions `m` of an offline page."""
    s = re.search(r"<script>(.*)</script>", (ROOT / f"docs/interactive/{name}.html").read_text(encoding="utf-8"), re.S)[1].split("if(typeof document")[0]
    with tempfile.NamedTemporaryFile("w", suffix=".cjs", delete=False) as f:
        f.write(s)
    try:
        return json.loads(subprocess.run(["node", "-e", f"const m=require(process.argv[1]);console.log(JSON.stringify({expression}))", f.name], capture_output=True, text=True, check=True).stdout)
    finally:
        Path(f.name).unlink()


@unittest.skipUnless(shutil.which("node"), "node not installed")
class Calculators(unittest.TestCase):
    P = T.point(); POINT = json.dumps(dict(n=P["new"], c=P["cached"], w=P["written"], i=P["read"], o=P["out"], f=P["found"]))

    def test_chip_hour_and_call(self):
        v = T.inputs(); o = dict(price=v["all_in_usd_chip"], years=v["life_years"], interest=v["interest"], kw=v["kw_average"], rated=v["kw_rated"], pue=v["pue"], kwh=v["usd_kwh"], space=v["space_usd_kw_month"], upkeep=v["parts_share"] + v["insurance_share"], hands=v["hands_usd_server_month"] / 8, people=v["people"] * v["person_usd_year"] / v["fleet_chips"])
        got = js("cost-per-token-model", f"[m.chipHour({json.dumps(o)}),m.callsPerHour({self.POINT}),m.callCost(3.55,.5,{self.POINT}),m.income({self.POINT},{json.dumps(list(T.OFFPEAK))})]")
        for k, x in T.example().items():
            self.assertAlmostEqual(got[0][k], x, places=9, msg=k)
        for a, b in zip(got[1:], (T.calls_per_hour(self.P), T.call_cost(3.55, .5, self.P), T.call_income(self.P, *T.OFFPEAK))):
            self.assertAlmostEqual(a / b, 1, places=9)

    def test_four_ways(self):
        v = T.inputs(); own = sum(T.example().values()) - T.example()["people"]; people = 3 * v["person_usd_year"] / 12
        for calls in (1e5, 5e6, 2.3e8, 3e9):
            a = T.ways(calls, self.P, T.OFFPEAK, 2.5, .25, 8, v["hourly"], v["contract"], own, people)
            b = js("build-against-buy-calculator", f"m.ways({calls},{self.POINT},{json.dumps(list(T.OFFPEAK))},{json.dumps(dict(peak=2.5, spare=.25, least=8, hourly=v['hourly'], contract=v['contract'], own=own, people=people))})")
            for k in a:
                self.assertAlmostEqual(b[k] / a[k], 1, places=9, msg=(k, calls))

    def test_price_of_a_job(self):
        got = js("price-history-explorer", "[m.jobCost([0,0,0,0,0,2,.2,10],1e6,.9,1e5),m.jobCost([0,0,0,0,0,2,null,10],1e6,.9,1e5),m.priceOf([0,0,0,0,0,2,null,10],'mix')]")
        for a, b in zip(got, (.2 + .18 + 1, 2 + 1, 4)):
            self.assertAlmostEqual(a, b, places=9)


class Numbers(unittest.TestCase):
    def has(self, p, *texts):
        s = page(p)
        for t in texts:
            self.assertIn(t, s, p)

    def test_cost_page(self):
        h = T.example(); full = sum(h.values()); use = T.inputs()["use"]; m = T.by_time(full / use); s = {r["change"]: r["index"] for r in T.sensitivity()}
        self.has("part-5-economics/5.1-cost-per-token.md", f"An owned chip costs about ${full:.2f} an hour", f"are {round(100 * (h['wear'] + h['interest']) / full)}% of the sum", f"about {round(100 * m['written'])} cents written, {round(100 * m['new'])} cents new and {100 * m['stored']:.3f} cents stored",
                 f"moves the cost of a call by {s['Electricity at 18 cents'] - 100}%", f"raise the cost by {s['Five people for 64 chips'] - 100}%")
        c = {(r["model"][:7], r["speed_9_of_10"]): r["cost_share_of_list_pct"] for r in T.chat()}
        self.has("part-5-economics/5.1-cost-per-token.md", f"costs {c[('MiniMax', '48.1')]}% of its usual list price at 48 tokens a second and {c[('MiniMax', '100.0')]}% at 100", f"costs {c[('Qwen3.5', '59.5')]}% of DeepInfra's price at 60 tokens a second, {c[('Qwen3.5', '140.7')]}% at 141 and {c[('Qwen3.5', '267.0')]}% at 267")

    def test_saved_results_are_fresh(self):
        for name, t in (("cost_chat.csv", T.chat()), ("cost_sensitivity.csv", T.sensitivity()), ("breakeven.csv", T.breakeven()), ("breakeven_team.csv", T.team()), ("one_customer.csv", T.one_customer())):
            self.assertEqual([{k: str(v) for k, v in r.items()} for r in t], rows(f"calc/{name}"), f"{name}: run scripts/calc/token_cost.py")

    def test_buy_page(self):
        b = {r["way"]: r for r in T.breakeven()}; mid = "against_the_middle_seller_pct"; t = {(r["way"], r["people"], r["use_pct"]): r["api_bill_usd_year"] for r in T.team()}
        self.has("part-5-economics/5.6-build-rent-buy.md", f"own chips pay from {b['Own chips, five years'][mid]} percent use, chips rented for three years from {b['Rented for three years'][mid]} percent, for one year from {b['Rented for one year'][mid]}, by the hour from {b['Rented by the hour'][mid]}",
                 f"an own one only at {b['Own chips, five years']['against_the_cheapest_seller_pct']}% use", f"three engineers then need a bill of ${t[('own chips, five years', 3, 75)] / 1e6:.1f} to ${t[('own chips, five years', 3, 50)] / 1e6:.1f} million", f"they would need ${t[('own chips, five years', 3, 25)] / 1e6:.0f} million")

    def test_price_page(self):
        x = {(r["line"], r["date"][:4]): float(r["index_first_100"]) for r in rows("calc/price_index.csv")}; rises = rows("calc/price_rises.csv")
        self.has("part-5-economics/5.2-prices.md", f"All {len(rows('calc/price_history.csv'))} dated prices", f"We found {len(rises)} since 2025, {sum(r['date'] >= '2026' for r in rises)} of them in 2026 or on the first day of 2027",
                 f"A token of the best model {x[('best model of the day, chat mix', '2026')]:.0f}.", f"The same ability {x[('same ability: MMLU of about 69% at DeepInfra', '2026')]:g}.")
        chain = [float(r["times_cheaper"]) for r in rows("calc/price_decomposition.csv") if r["chain"].startswith("A") and r["step"] != "0"]; whole = 1
        for v in chain:
            whole *= v
        self.assertAlmostEqual(whole, 363, delta=4)

    def test_synthesis_pages(self):
        t = rows("techniques.csv"); self.assertEqual((sum(float(r["gain_low_x"]) < 1 for r in t), len(t)), (11, 16)); self.has("part-6-synthesis/6.5-nine-answers.md", "We follow 278 firms in twelve groups"); self.assertEqual(len(rows("companies.csv")), 278)
        self.has("part-6-synthesis/6.3-scenarios.md", f"All {len(rows('calc/signposts.csv'))} signposts", f"{len(rows('calc/forecasts.csv'))} forecasts")
        self.has("part-6-synthesis/6.2-ai-written-optimization.md", f"All {len(rows('calc/ai_code_evidence.csv'))} facts")
        self.has("part-4-companies/comparisons/04-private-vs-open-engines.md", f"Of {len(rows('calc/engine_comparisons.csv'))} comparisons since 2023")

    def test_fourteen_offline_pages(self):
        self.assertEqual(len(list((ROOT / "docs/interactive").glob("*.html"))), 14)


if __name__ == "__main__":
    unittest.main()
