"""Comparison 4.5.2: a month of the same small job at ten platforms, by each seller's own default rules. Prices and waiting times: data/calc/serverless_bill.csv (list prices of 31 December 2026).

The job is ours: 20 calls a day, more than ten minutes apart, so each one starts from zero. 60 seconds to load the model (assumed equal for all), 30 seconds of work, 30 days.
"""
import csv
from pathlib import Path

CALLS, LOAD, WORK = 20 * 30, 60, 30
ROOT = Path(__file__).resolve().parents[2]


def bill(rate, wait):
    """(hours billed, dollars) for a month; wait = seconds that a machine stays on after a call. None = it never stops."""
    h = 720 if wait is None else CALLS * (LOAD + WORK + wait) / 3600
    return h, h * rate


def table():
    out = []
    for r in csv.DictReader((ROOT / "data" / "calc" / "serverless_bill.csv").open()):
        rate = float(r["usd_per_hour"]); w = r["default_wait_s"]
        if w:
            hi = bill(rate, float(w)); lo = bill(rate, 0) if r["billed_hours_low"] != r["billed_hours_high"] else hi
        elif r["billed_hours_low"] == "720":
            lo = hi = bill(rate, None)
        else:
            lo, hi = bill(rate, 0), None                       # waiting time billed, length not published
        out.append((r["seller"], rate, lo, hi, r))
    return out


if __name__ == "__main__":
    print(f"pure work: {CALLS * WORK / 3600:.0f} hours a month")
    for s, rate, lo, hi, r in table():
        ok = abs(lo[1] - float(r["usd_month_low"])) < .6
        print(f"{s:22} ${rate:.2f} an hour  {lo[0]:5.1f} h  ${lo[1]:6.1f}" + (f" to ${hi[1]:.1f}" if hi and hi != lo else "" if hi else " or more") + ("" if ok else "  DIFFERS FROM THE TABLE"))
