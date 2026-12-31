"""What a chip-hour costs, what one call of a coding agent costs on it, and which of four ways to get tokens is cheapest.

    python scripts/calc/token_cost.py       # prints the worked example of pages 5.1 and 5.6

The offline pages docs/interactive/cost-per-token-model.html and build-against-buy-calculator.html use the same formulas; tests/test_economics.py compares them.
Inputs with their sources: data/calc/cost_inputs.csv. Measured work: data/calc/work_points.csv (InferenceX, December 2026).

A chip-hour that you own = wear + interest + electricity + space + upkeep + people:
    wear and interest   price of the chip with its share of server, network, storage and installation, paid back in equal yearly parts with interest; in the example nothing is left at the end
    electricity         average draw x PUE (power of the hall for each unit of power of the machines) x price of a kilowatt-hour
    space               most that the server may draw x price of a kilowatt and month
    upkeep              repairs and insurance as a share of the price each year, plus hands and lines by the month
    people              dollars for each chip and year
One call = chip-hour / share of the hours that make paid tokens / calls in a full hour.
"""
import csv
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "data"
HOURS = 8760
WORK = "449742"          # 512 sessions on eight B200, nine of ten users at 148.4 tokens a second or more; the same point as in case 4.6.5


def rows(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def inputs():
    return {r["input"]: float(r["value"]) for r in rows("calc/cost_inputs.csv")}


def chip_hour(price, years, interest, kw, rated, pue, kwh, space, upkeep, hands, people, left=0):
    """Parts of one owned chip-hour in dollars. hands: dollars a month for each chip; people: dollars a year for each chip; left: share of the price that the machine still brings at the end."""
    wear = price * (1 - left) / years; yearly = (price - price * left / (1 + interest) ** years) * interest / (1 - (1 + interest) ** -years) if interest else wear
    return dict(wear=wear / HOURS, interest=(yearly - wear) / HOURS, electricity=kw * pue * kwh, space=rated * space * 12 / HOURS, upkeep=(price * upkeep + hands * 12) / HOURS, people=people / HOURS)


def example(**changes):
    v = {**inputs(), **changes}
    return chip_hour(v["all_in_usd_chip"], v["life_years"], v["interest"], v["kw_average"], v["kw_rated"], v["pue"], v["usd_kwh"], v["space_usd_kw_month"], v["parts_share"] + v["insurance_share"], v["hands_usd_server_month"] / 8, v["people"] * v["person_usd_year"] / v["fleet_chips"], v["resale_share"])


def point(result_id=WORK):
    """Work of one chip in a second (new, stored and written tokens) and the size of one call at a measured point."""
    r = next(r for r in rows("calc/work_points.csv") if r["result_id"] == result_id)
    return dict(new=float(r["new_tps_chip"]), cached=float(r["cached_tps_chip"]), written=float(r["written_tps_chip"]), read=float(r["mean_input"]), out=float(r["mean_output"]), found=float(r["found_share"] or 0), speed=float(r["speed_9_of_10"]))


def calls_per_hour(p):
    return 3600 * (p["new"] + p["cached"]) / p["read"]


def call_cost(hour, use, p):
    return hour / use / calls_per_hour(p)


def call_income(p, new, cached, written):
    """Dollars for one call at a price list (dollars for a million tokens)."""
    return (p["read"] * (1 - p["found"]) * new + p["read"] * p["found"] * cached + p["out"] * written) / 1e6


def ways(calls, p, price, peak, spare, least, hourly, contract, own, people, more=0, unit=8):
    """Dollars a month of four ways to serve `calls` calls a month.
    peak: busiest hour divided by the average hour; spare: room kept free; least: smallest number of chips that the service may shrink to; unit: chips in one server.
    A contract and an owned machine are paid for the peak, in whole servers. Chips by the hour follow the load, never below `least`; they are given back in every empty hour.
    people: dollars a month for the engine, needed with all chips; more: for the machines, needed with own chips and with a contract."""
    mean = calls / 730 / calls_per_hour(p); top = max(least, unit * math.ceil(mean * peak * (1 + spare) / unit)); follow = max(least, mean * (1 + spare))
    return dict(api=calls * call_income(p, *price), hourly=follow * hourly * 730 + people, contract=top * contract * 730 + people + more, own=top * own * 730 + people + more, chips=top, use=mean / top)


SPLIT = ("450337", "450336")          # fleets of B300 servers with separate readers and writers, nine of ten users at 127.2 and 189.8 tokens a second
KV_BYTES, CHIP_GB, CHIPS = 890, 180, 8   # notes for each token by the paper (models.csv), memory of a B200, chips in the tested server
KV_BYTES_VLLM = (1697, 3004)             # what vLLM reserved for a token of this model in the server logs of InferenceX (models.csv, notes)
OFFPEAK = (.15, .003, .60)               # DeepSeek's own price for V4.1 Flash 1214 outside its peak hours (row w-pr-ds-02): new, stored, written


def by_time(cost, result_id=WORK, kv_bytes=KV_BYTES):
    """Share one full chip-hour among three kinds of text. Stored text pays for the memory that it fills; new and written text share the rest by machine time.
    A chip that only reads handles k new tokens in the time in which a chip that only writes makes one; k is read from fleets that do the two jobs apart."""
    t = {r["result_id"]: r for r in rows("calc/work_points.csv")}; p = point(result_id); a, b = (t[x] for x in SPLIT)
    k = [(float(x["speed_9_of_10"]), float(x["new_tps_reading_chip"]) / float(x["written_tps_writing_chip"])) for x in (a, b)]; k = k[0][1] + (k[1][1] - k[0][1]) * (p["speed"] - k[0][0]) / (k[1][0] - k[0][0])
    held = float(t[result_id]["sessions"]) / CHIPS * p["read"] * kv_bytes / 1e9 / CHIP_GB; rest = cost * (1 - held); units = p["new"] / k + p["written"]; M = 3600 / 1e6
    return dict(new=rest * (p["new"] / k) / units / (p["new"] * M), stored=cost * held / (p["cached"] * M), written=rest * p["written"] / units / (p["written"] * M), reads_for_one_written=k, memory_held=held)


def by_price(cost, p, price=OFFPEAK):
    """The same hour shared so that each kind costs the same part of a price list."""
    bill = (p["new"] * price[0] + p["cached"] * price[1] + p["written"] * price[2]) * 3600 / 1e6
    return dict(new=price[0] * cost / bill, stored=price[1] * cost / bill, written=price[2] * cost / bill, bill=bill)


def machine(chip):
    """Price and power of another chip, for example(**machine("gb300"))."""
    r = next(r for r in rows("calc/machine_defaults.csv") if r["chip"] == chip); return {k: float(r[k]) for k in ("all_in_usd_chip", "kw_average", "kw_rated")}


def middle_seller():
    """What a full B200 hour of these tokens brings, by the cheapest offer of each seller at OpenRouter on 31 December 2026.
    lowest and middle count discounts and spare capacity that can be taken away; steady_* (on the pages: firm prices) leave out all offers with either; list_middle is the middle if every discount ended."""
    off = {r["offer"]: float(r["discount"] or 0) for r in rows("calc/price_round_offers.csv")}; cut = {o for o, d in off.items() if d > 0}; best, firm, full = {}, {}, {}
    for r in rows("calc/price_war_offers.csv"):
        v = float(r["b200_income_usd_per_hour"])
        for d in (best, firm) if r["offer"] not in cut and not re.search("spot|flex|batch", r["offer"]) else (best,):
            d[r["seller"]] = min(v, d.get(r["seller"], 1e9))
        full[r["seller"]] = min(v / (1 - off.get(r["offer"], 0)), full.get(r["seller"], 1e9))
    mid = lambda d: (sorted(d.values())[(len(d) - 1) // 2] + sorted(d.values())[len(d) // 2]) / 2
    return dict(sellers=len(best), lowest=min(best.values()), middle=mid(best), steady_sellers=len(firm), steady_lowest=min(firm.values()), steady_middle=mid(firm), list_middle=mid(full))


def sensitivity():
    """Cost of one call if one thing changes and all others stay; the start is 100."""
    v = inputs(); use = v["use"]; start = call_cost(sum(example().values()), use, point()); full = sum(example().values()); out = [("Start: own B200, 50% use, 148 tokens a second", start)]
    soft = {r["date"]: float(r["tokens_s_chip_at_150"]) for r in rows("calc/software_gain.csv") if r["chip"] == "B200" and r["engine"] == "vLLM"}
    out += [(n, call_cost(full, use, point(i))) for n, i in (("Text at 229 tokens a second", "449739"), ("Text at 394 tokens a second", "449736"))]
    out += [(f"The same engine on {n}", start * soft["2026-12-17"] / soft[d]) for n, d in (("27 October", "2026-10-27"), ("15 September", "2026-09-15"))]
    out += [("Use 25%", call_cost(full, .25, point())), ("Use 80%", call_cost(full, .80, point()))]
    c = by_time(full / use); p = point(); step = lambda found: (p["read"] * (1 - found) * c["new"] + p["read"] * found * c["stored"] + p["out"] * c["written"]) / 1e6
    out += [("91% of the text found in the store", start * step(.91) / step(p["found"])), ("85% of the text found in the store", start * step(.85) / step(p["found"]))]
    out += [(n, call_cost(sum(example(**ch).values()), use, point())) for n, ch in (("Five people for 64 chips", dict(fleet_chips=64)), ("Machine worn out after 3 years", dict(life_years=3)), ("Machine worn out after 6 years", dict(life_years=6)), ("Machine 25% dearer", dict(all_in_usd_chip=1.25 * v["all_in_usd_chip"])),
                                                                                     ("Interest 15%", dict(interest=.15)), ("Interest 6%", dict(interest=.06)), ("Electricity at 18 cents", dict(usd_kwh=.18)), ("Electricity at 4 cents", dict(usd_kwh=.04)))]
    out += [("A quarter of the price left after 5 years", call_cost(sum(example(resale_share=.24).values()), use, point()))]
    rack = sum(example(**machine("gb300")).values()); out += [("GB300 rack, reading split off", call_cost(rack, use, point("450442")))]
    ppl = example()["people"]; out += [(n, call_cost(v[k] + ppl, use, point())) for n, k in (("Rented for three years", "contract"), ("Rented for one year", "contract_one_year"), ("Rented by the hour, never switched off", "hourly"))]
    return [dict(change=n, usd_per_1000_calls=round(1000 * x, 3), index=round(100 * x / start)) for n, x in out]


TERMS = (("Own chips, five years", None), ("Rented for four to five years", "contract_long"), ("Rented for three years", "contract"), ("Rented for one year", "contract_one_year"), ("Rented by the hour, never given back", "hourly"))


def breakeven():
    """From which share of full use a chip beats the price for each token. People of an engine team are left out."""
    v = inputs(); h = example(); m = middle_seller(); own = sum(h.values()) - h["people"]; bill = by_price(1, point())["bill"]; out = []
    for way, k in TERMS:
        usd = v[k] if k else own
        out.append(dict(way=way, usd_chip_hour=round(usd, 2), **{f"against_{n}_pct": round(100 * usd / x) for n, x in (("the_middle_seller", m["middle"]), ("the_cheapest_firm_price", m["steady_lowest"]), ("the_largest_discount", m["lowest"]), ("deepseek_cheap_hours", bill), ("deepseek_dear_hours", 2 * bill))}))
    return out


def team():
    """API bill a year from which chips with a team of their own cost less. Middle seller's price. engineers: for the engine, needed with all chips; own chips and chips on a contract need two more people for the machines, at lower pay (cost_inputs.csv)."""
    v = inputs(); h = example(); m = middle_seller()["middle"]; out = []
    for way, usd, more in (("rented for one year", v["contract_one_year"], v["people_machines"]), ("rented for three years", v["contract"], v["people_machines"]), ("own chips, five years", sum(h.values()) - h["people"], v["people_machines"])):
        for n in (1, 3, 5):
            for use in (.25, .5, .75):
                gain = m * use - usd; pay = n * v["person_usd_year"] + more * v["machine_person_usd_year"]                    # dollars that one chip saves in an hour; the people of a year
                out.append(dict(way=way, engineers=n, people=round(n + more), use_pct=round(100 * use), chips=math.ceil(pay / (gain * HOURS)) if gain > 0 else "", api_bill_usd_year=round(pay / gain * m * use) if gain > 0 else ""))
    return out


def crossings(engineers=3, peak=2.5, spare=.25, least=8):
    """Smallest number of calls a month at which each way with chips costs less than tokens of the middle seller, and stays below up to three billion."""
    v = inputs(); p = point(); h = example(); own = sum(h.values()) - h["people"]; one = middle_seller()["middle"] / calls_per_hour(p); month = v["person_usd_year"] / 12
    cost = lambda x: ways(x, p, (0, 0, 0), peak, spare, least, v["hourly"], v["contract"], own, engineers * month, v["people_machines"] * v["machine_person_usd_year"] / 12 if engineers else 0); xs = [10 ** (5 + i / 1000) for i in range(4478)]; out = []
    for k, name in (("hourly", "by the hour, following the load"), ("contract", "on contract for three years"), ("own", "own chips")):
        last = max((i for i, x in enumerate(xs) if cost(x)[k] >= x * one), default=-1); x = xs[last + 1] if last + 1 < len(xs) else None; r = cost(x or xs[-1])
        out.append(dict(way=name, calls_a_month=round(x, -6) if x else "never below three billion", chips=r["chips"], use_pct=round(100 * r["use"]), token_bill_usd_year=round(12 * x * one, -5) if x else ""))
    return out


def peaks():
    """The same crossings if the busiest hour is another multiple of the average, with three engineers; and chips by the hour without any people."""
    out = [dict(peak=x, engineers=3, **{r["way"].split(",")[0].replace("on contract for three years", "contract").replace("by the hour", "hourly").replace("own chips", "own"): r["calls_a_month"] for r in crossings(peak=x)}) for x in (1.5, 2, 2.5, 3, 3.2, 3.3, 4)]
    return out + [dict(peak=2.5, engineers=0, **{r["way"].split(",")[0].replace("on contract for three years", "contract").replace("by the hour", "hourly").replace("own chips", "own"): r["calls_a_month"] for r in crossings(engineers=0)})]


def three_years():
    """An owned B200 without people if it is written off over three years and still brings a share of its price then."""
    return {left: round(sum(x for n, x in example(life_years=3, resale_share=left).items() if n != "people"), 2) for left in (0, .16, .46)}


def best_models():
    """Dollars for one call of the tested size at the top models of OpenAI and Anthropic, without the charge for storing."""
    last = {r["lab"]: r for r in rows("calc/frontier_prices.csv") if r["lab"] in ("OpenAI", "Anthropic")}; return {r["model"]: call_income(point(), *(float(r[c]) for c in ("input_usd_per_mtok", "cached_input_usd_per_mtok", "output_usd_per_mtok"))) for r in last.values()}


def chat():
    """The same chip-hour with chat of fixed length (8,192 in, 1,024 out) and no stored text, against the usual list price of the model.
    MiniMax M3 without guesses (two B200, vLLM, 4 August 2026) and Qwen3.5 397B with guesses, in the 8 bits in which DeepInfra sells it (four B200, SGLang, 18 September 2026)."""
    full = sum(example().values()) / inputs()["use"]; out = []
    price = next((float(r["input_usd_per_mtok"]), float(r["output_usd_per_mtok"])) for r in rows("prices.csv") if r["price_id"] == "di8-pr-now-q35")
    todo = [("MiniMax M3, 4-bit, no guesses", (.30, 1.20), [r for r in rows("calc/work_points.csv") if r["load"].startswith("chat")]), ("Qwen3.5 397B, 8-bit, guesses", price, [r for r in rows("calc/chat_points.csv") if (r["precision"], r["speculation"]) == ("fp8", "mtp")])]
    for name, usd, points in todo:
        for r in sorted((r for r in points if r["speed_9_of_10"]), key=lambda r: float(r["speed_9_of_10"])):
            bill = 3600 * (float(r["new_tps_chip"]) * usd[0] + float(r["written_tps_chip"]) * usd[1]) / 1e6
            out.append(dict(model=name, result_id=r["result_id"], speed_9_of_10=r["speed_9_of_10"], tokens_at_list_price_usd_per_hour=round(bill, 2), cost_share_of_list_pct=round(100 * full / bill)))
    return out


def one_customer(calls=1e8, peak=2.5, spare=.25):
    """Page 5.4: the same customer sold in two ways. 100 million calls a month, busiest hour 2.5 times the average, a quarter kept free on machines of its own."""
    p = point(); cph = calls_per_hour(p); cost = sum(example().values()); price = middle_seller()["middle"]; host = next(float(r["usd_per_gpu_hour"]) for r in rows("gpu_prices.csv") if r["gpu_price_id"] == "bt-gpu-06")
    chips = 8 * math.ceil(calls / 730 / cph * peak * (1 + spare) / 8); tokens = calls / cph * price; machine = chips * 730 * host; shared = calls / cph / inputs()["use"] * cost
    return [dict(way="by the token, middle of 48 sellers", customer_pays_usd_month=round(tokens), seller_cost_usd_month=round(shared), left_pct=round(100 * (1 - shared / tokens)), chips="shared, half full"), dict(way="machines of its own at Baseten's list price", customer_pays_usd_month=round(machine), seller_cost_usd_month=round(chips * 730 * cost), left_pct=round(100 * (1 - cost / host)), chips=chips)]


def save(name, t):
    with (ROOT / "calc" / name).open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, t[0], lineterminator="\n"); w.writeheader(); w.writerows(t)


if __name__ == "__main__":
    h = example(); full = sum(h.values()); p = point(); use = inputs()["use"]
    print({k: round(v, 3) for k, v in h.items()}, round(full, 3)); print("calls in a full hour", round(calls_per_hour(p)), "cents a call", round(100 * call_cost(full, use, p), 4), "at DeepSeek's price in cheap hours", round(100 * call_income(p, *OFFPEAK), 4)); print("middle seller", middle_seller())
    a, b = by_time(full / use), by_price(full / use, p); print("by time", {k: round(v, 5) for k, v in a.items()}, "stored, if vLLM's own memory counts:", [round(by_time(full / use, kv_bytes=b)["stored"], 5) for b in KV_BYTES_VLLM]); print("by price", {k: round(v, 5) for k, v in b.items()})
    save("cost_hour.csv", [dict(part=k, usd_per_chip_hour=round(v, 3), share_pct=round(100 * v / full)) for k, v in h.items()])
    save("cost_for_a_million.csv", [dict(way=n, **{k: round(x[k], 5) for k in ("new", "stored", "written")}) for n, x in (("by machine time, always full", by_time(full)), ("by machine time, 50% use", a), ("the same, with the memory that vLLM reserved", by_time(full / use, kv_bytes=KV_BYTES_VLLM[1])), ("by price list, 50% use", b), ("DeepSeek's price, cheap hours", dict(zip(("new", "stored", "written"), OFFPEAK))))])
    for n, t in (("one_customer.csv", one_customer()), ("cost_chat.csv", chat()), ("cost_sensitivity.csv", sensitivity()), ("breakeven.csv", breakeven()), ("breakeven_team.csv", team()), ("breakeven_volume.csv", crossings()), ("breakeven_peak.csv", peaks())):
        save(n, t); [print(r) for r in t]
