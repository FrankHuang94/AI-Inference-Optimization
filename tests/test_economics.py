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
        v = T.inputs(); o = dict(price=v["all_in_usd_chip"], years=v["life_years"], interest=v["interest"], kw=v["kw_average"], rated=v["kw_rated"], pue=v["pue"], kwh=v["usd_kwh"], space=v["space_usd_kw_month"], upkeep=v["parts_share"] + v["insurance_share"], hands=v["hands_usd_server_month"] / 8, people=v["people"] * v["person_usd_year"] / v["fleet_chips"], left=.24)
        got = js("cost-per-token-model", f"[m.chipHour({json.dumps(o)}),m.callsPerHour({self.POINT}),m.callCost(3.55,.5,{self.POINT}),m.income({self.POINT},{json.dumps(list(T.OFFPEAK))})]")
        for k, x in T.example(resale_share=.24).items():
            self.assertAlmostEqual(got[0][k], x, places=9, msg=k)
        for a, b in zip(got[1:], (T.calls_per_hour(self.P), T.call_cost(3.55, .5, self.P), T.call_income(self.P, *T.OFFPEAK))):
            self.assertAlmostEqual(a / b, 1, places=9)

    def test_four_ways(self):
        v = T.inputs(); own = sum(T.example().values()) - T.example()["people"]; people = 3 * v["person_usd_year"] / 12
        for calls in (1e5, 5e6, 2.3e8, 3e9):
            a = T.ways(calls, self.P, T.OFFPEAK, 2.5, .25, 8, v["hourly"], v["contract"], own, people, more=2 * v["machine_person_usd_year"] / 12)
            b = js("build-against-buy-calculator", f"m.ways({calls},{self.POINT},{json.dumps(list(T.OFFPEAK))},{json.dumps(dict(peak=2.5, spare=.25, least=8, hourly=v['hourly'], contract=v['contract'], own=own, people=people, more=2 * v['machine_person_usd_year'] / 12, unit=8))})")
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
        self.has("part-5-economics/5.1-cost-per-token.md", f"An owned chip costs about ${full:.2f} an hour", f"are {round(100 * (h['wear'] + h['interest']) / full)}% of the sum", f"about {round(100 * m['written'])} cents written, {round(100 * m['new'])} cents new and {100 * m['stored']:.3f} to {100 * T.by_time(full / use, kv_bytes=T.KV_BYTES_VLLM[1])['stored']:.3f} cents stored",
                 f"moves the cost of a call by {s['Electricity at 18 cents'] - 100}%", f"raise the cost by {s['Five people for 64 chips'] - 100}%")
        c = {(r["model"][:7], r["speed_9_of_10"]): r["cost_share_of_list_pct"] for r in T.chat()}
        self.has("part-5-economics/5.1-cost-per-token.md", f"costs {c[('MiniMax', '48.1')]}% of its usual list price at 48 tokens a second and {c[('MiniMax', '100.0')]}% at 100", f"with guesses, costs {c[('Qwen3.5', '59.5')]}% of DeepInfra's price at 60 tokens a second, {c[('Qwen3.5', '140.7')]}% at 141 and {c[('Qwen3.5', '267.0')]}% at 267")

    def test_saved_results_are_fresh(self):
        for name, t in (("cost_chat.csv", T.chat()), ("cost_sensitivity.csv", T.sensitivity()), ("breakeven.csv", T.breakeven()), ("breakeven_team.csv", T.team()), ("breakeven_volume.csv", T.crossings()), ("breakeven_peak.csv", T.peaks()), ("one_customer.csv", T.one_customer())):
            self.assertEqual([{k: str(v) for k, v in r.items()} for r in t], rows(f"calc/{name}"), f"{name}: run scripts/calc/token_cost.py")

    def test_buy_page(self):
        b = {r["way"].split(",")[0]: r for r in T.breakeven()}; mid, low = "against_the_middle_seller_pct", "against_the_cheapest_firm_price_pct"; t = {(r["way"], r["engineers"], r["use_pct"]): r["api_bill_usd_year"] / 1e6 if r["api_bill_usd_year"] else None for r in T.team()}; v = [r["calls_a_month"] / 1e6 for r in T.crossings()]; own, year = "own chips, five years", "rented for one year"
        m = T.middle_seller(); per = 1000 / T.calls_per_hour(T.point()); keep = sum(T.example(life_years=3).values()) - T.example()["people"]
        self.has("part-5-economics/5.6-build-rent-buy.md", f"own chips pay from {b['Own chips'][mid]} percent, chips rented for three years from {b['Rented for three years'][mid]} percent, for one year from {b['Rented for one year'][mid]}, by the hour and never given back from {b['Rented by the hour'][mid]}",
                 f"An own chip needs {b['Own chips'][low]}% of its full work, one rented for a year {b['Rented for one year'][low]}%", f"a three-year contract at {b['Rented for three years'][low]}%", f"One engineer, rented chips: {t[year, 1, 75]:.1f} to {t[year, 1, 50]:.1f} million dollars, own chips {t[own, 1, 75]:.1f} to {t[own, 1, 50]:.1f}. Three: {t[year, 3, 75]:.1f} to {t[year, 3, 50]:.1f} and {t[own, 3, 75]:.1f} to {t[own, 3, 50]:.1f}",
                 f"own chips would need a bill of ${t[own, 3, 25]:.0f} million", f"about {round(v[0], -1):.0f} million calls of a coding agent a month", f"only from about {round(v[2], -1):.0f} million calls", f"Own chips, with two more people for the machines, need about {round(v[2], -1):.0f} million calls", "the work of about 145,000 people", f"asks {100 * m['lowest'] * per:.0f} cents for 1,000 calls", f"cheapest *firm price*, neither a discount nor for spare chips that can be taken away, is {100 * m['steady_lowest'] * per:.0f} cents", f"${m['middle'] * per:.2f} for 1,000 calls, middle of {m['sellers']} sellers", f"it costs ${keep:.2f} if the machine is worth nothing then", f"the middle is {100 * (m['steady_middle'] / m['middle'] - 1):.0f}% higher", f"it would be {100 * (m['list_middle'] / m['middle'] - 1):.0f}% higher, and own chips would pay from {100 * (sum(T.example().values()) - T.example()['people']) / m['list_middle']:.0f}%")
        k = {(r["peak"], r["engineers"]): r for r in T.peaks()}; late = T.three_years(); best = T.best_models()
        self.has("part-5-economics/5.6-build-rent-buy.md", f"only from {k[2.5, 0]['hourly'] / 1e6:.0f} million calls a month or more, engineers not counted", f"twice the average own chips pay from about {round(k[2, 3]['own'] / 1e6, -1):.0f} million calls, with 3 times from {round(k[3, 3]['own'] / 1e6, -1):.0f} million", f"it costs ${late[.16]:.2f} to ${late[.46]:.2f}", f"ask {100 * best['gpt-6.3-astra']:.0f} and {100 * best['Claude Fable 5.2']:.0f} cents for as many tokens", f"That makes ${round(390000 * best['gpt-6.3-astra'], -3):,.0f} and ${round(390000 * best['Claude Fable 5.2'], -3):,.0f}")

    def test_price_page(self):
        import price_moves as M
        x = {(r["line"], r["date"][:4]): r for r in rows("calc/price_index.csv")}; rises = rows("calc/price_rises.csv"); years, models = M.same_model(); y = next(r for r in years if r["year"] == "2026"); late = [r for r in rises if r["date"] >= "2026"]; one = M.one_score(); best = "best model of the day, "
        for f, n in ((M.mix, "chat mix"), (M.call, "one call of an agent")):
            for d, v, i in M.best(f):
                self.assertAlmostEqual(float(x[best + n, d[:4]]["value"]), v, places=3, msg="run scripts/calc/price_moves.py")
        k = M.new_models(); late26, early26 = M.new_models("2026-09-01"), M.new_models(last="2026-08-31"); word = {20: "Twenty", 8: "eight"}; kind = lambda t: sum(r["kind"].startswith(t) for r in rises)
        self.has("part-5-economics/5.2-prices.md", f"All {sum(bool(r['date_from'] and r['input_usd_per_mtok'] and r['output_usd_per_mtok']) and r['date_from'] <= '2026-12-31' for r in rows('calc/price_history.csv'))} prices that began by the end of 2026", f"of the {len(rows('calc/price_history.csv'))} prices", f"we count {y['rises']} rises and {y['cuts']} cuts at 13 sellers, but {models['deepinfra_cuts']} of the cuts come from one host, DeepInfra", f"new models {k['dearer']} opened dearer than the one before and {k['cheaper']} cheaper, {late26['cheaper']} of these since September",
                 f"Until the end of August {early26['dearer']} new models of that year opened dearer and {early26['cheaper']} cheaper, since September {late26['dearer']} and {late26['cheaper']}", f"{sum(float(r['output_times']) <= 2 for r in rises)} of the {len(rises)} rises were a doubling or less, and {len(late)} came in 2026", f"for {len(rises)} price rises since 2025. {word[kind('same model')]} for the same model, {kind('new model')} for a new model dearer than the last, {word[kind('opening')]} where an opening price ended",
                 f"only {sum(not r['reason_given'].lower().startswith(('none', 'not looked')) for r in rises)} of the {len(rises)} rises we know a reason of the seller, and for {sum(r['reason_given'].startswith('Not looked') for r in rises)} we did not look", f"{len(rows('calc/model_successors.csv'))} pairs",
                 f"Of {models['models']} models at 13 sellers we found no second price for {models['kept']}.** For {models['cut']} there were only cuts, for {models['rise']} only rises, for {models['both']} both", f"fell {one['openai_times']:.0f} times in fifteen and a half months", f"for the same score fell {one['market_times_first']:.0f} or {one['market_times']:.0f} times",
                 f"A token of the best model {float(x[best + 'chat mix', '2026']['index_first_100']):.0f}.", f"A call of an agent to the best model {float(x[best + 'one call of an agent', '2026']['index_first_100']):.0f}.", f"The same ability {float(x['same ability: MMLU of about 69% at DeepInfra', '2026']['index_first_100']):g}.", f"With that model the line would stand at {M.best(M.mix, M.LABS + ('Google',))[-1][2]:.0f}")
        up = {r["rise_id"] for r in rises if r["kind"].startswith("new model")}; self.assertEqual(len(up), sum(r["direction"] == "dearer" for r in rows("calc/model_successors.csv")))
        chain = [float(r["times_cheaper"]) for r in rows("calc/price_decomposition.csv") if r["chain"].startswith("A") and r["step"] != "0"]; whole = 1
        for v in chain:
            whole *= v
        self.assertAlmostEqual(whole, 363, delta=4)

    def test_synthesis_pages(self):
        t = rows("techniques.csv"); u = {r["technique_id"]: r for r in rows("calc/usual_gains.csv")}; self.assertEqual((sum(float(r["gain_low_x"]) < 1 or bool(u[r["technique_id"]]["loss_elsewhere"]) for r in t), len(t)), (14, 16))
        p = rows("technique_pairs.csv"); n = lambda *v: sum(r["verdict"] in v for r in p); self.assertEqual((len(p), n("depends"), n("helps", "adds", "needs"), n("overlaps"), n("fights")), (35, 12, 11, 6, 3)); self.assertEqual(len(rows("companies.csv")), 278)
        self.has("part-6-synthesis/6.5-nine-answers.md", "We list 278 businesses in twelve groups", "Of the 35 pairs with public evidence twelve depend on the load or the model. Eleven get along, six overlap, and three spoil each other")
        f = rows("calc/forecasts.csv"); self.has("part-6-synthesis/6.3-scenarios.md", f"Our table holds {sum(r['checkable_now'] == 'no' or r['result'].startswith('open') for r in f)} that are open"); self.assertEqual(sum(r["checkable_now"] in ("yes", "partly") for r in f), 10)
        self.has("part-6-synthesis/6.3-scenarios.md", f"All {len(rows('calc/signposts.csv'))} signposts", f"{len(rows('calc/forecasts.csv'))} forecasts")
        self.has("part-6-synthesis/6.2-ai-written-optimization.md", f"All {len(rows('calc/ai_code_evidence.csv'))} facts")
        self.has("part-4-companies/comparisons/04-private-vs-open-engines.md", f"Of {len(rows('calc/engine_comparisons.csv'))} comparisons since 2023")

    def test_fourteen_offline_pages(self):
        self.assertEqual(len(list((ROOT / "docs/interactive").glob("*.html"))), 14)


if __name__ == "__main__":
    unittest.main()
