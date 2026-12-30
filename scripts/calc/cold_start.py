"""Chapter 3.11: shares of a cold start, and what slow help costs. Inputs: data/calc/cold_phases.csv (NVIDIA, 10 November 2026) and data/gpu_prices.csv.

The second part is a model: load grows by 5% a minute (our assumption), and help arrives after one cold start. NVIDIA's times leave out the machine and the image."""
import csv
import statistics as st
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"
GROWTH = .05


def rows(name):
    with (DATA / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def phases():
    q = [{k: (float(v) if k not in ("model", "engine") else v) for k, v in r.items()} for r in rows("calc/cold_phases.csv")]
    three = lambda f: (min(map(f, q)), st.median(map(f, q)), max(map(f, q)))
    P = ("start_s", "load_s", "init_s", "compile_s")
    return dict(n=len(q), cold=three(lambda r: r["cold_s"]), thaw=three(lambda r: r["restore_s"]), faster=three(lambda r: r["cold_s"] / r["restore_s"]), freeze=three(lambda r: r["checkpoint_s"]),
                compile_share=three(lambda r: 100 * r["compile_s"] / r["cold_s"]), weights_share=three(lambda r: 100 * r["load_s"] / r["cold_s"]),
                compile_largest=sum(r["compile_s"] == max(r[p] for p in P) for r in q), weights_largest=sum(r["load_s"] == max(r[p] for p in P) for r in q),
                freeze_and_thaw_shorter=sum(r["checkpoint_s"] + r["restore_s"] < r["cold_s"] for r in q))


def spare(seconds, growth=GROWTH):
    """Share of extra chips that must stand ready, so that a load growing by `growth` a minute is met until help arrives."""
    return (1 + growth) ** (seconds / 60) - 1


if __name__ == "__main__":
    p = phases()
    for k, v in p.items():
        print(k, v if isinstance(v, int) else [round(x, 1) for x in v])
    for n, s in (("one user's case before", 921), ("the same after", 350), ("NVIDIA, middle", p["cold"][1]), ("thawed, middle", p["thaw"][1])):
        print(f"{n}: {s:.0f} s, spare chips {100 * spare(s):.1f}%")
