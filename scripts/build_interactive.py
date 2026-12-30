"""Build the offline pages in docs/interactive from scripts/interactive: shared style + page + data from data/*.csv, in one file each.

    python scripts/build_interactive.py           # write the pages
    python scripts/build_interactive.py --check   # fail if a page is out of date
"""
import csv
import json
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
    rs = [r for r in rows("milestones.csv") if r["technique_id"] or not r["milestone_id"].startswith("bt-ms-")]      # Baseten's corporate events belong to its own page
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


DATA = {"GRIDS": grids, "READ": read_time, "CURVE": curve, "MODELS": models, "CHIPS": chips, "EVENTS": events}


def build(p):
    s = p.read_text(encoding="utf-8").replace("/*BASE*/", (SRC / "base.css").read_text(encoding="utf-8").strip()).replace("/*LIB*/", (SRC / "lib.js").read_text(encoding="utf-8").strip())
    for k, f in DATA.items():
        if f"/*{k}*/" in s:
            s = s.replace(f"/*{k}*/", json.dumps(f(), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
    return s


bad = 0
for p in sorted(SRC.glob("*.html")):
    s, o = build(p), OUT / p.name
    if "--check" in sys.argv:
        if not o.exists() or o.read_text(encoding="utf-8") != s:
            print(f"  ERROR: {o.relative_to(ROOT)} is out of date; run `make interactive`"); bad += 1
    else:
        o.write_text(s, encoding="utf-8"); print("wrote", o)
if "--check" in sys.argv:
    print(f"[{'FAIL' if bad else 'ok'}] interactive pages match their sources")
sys.exit(1 if bad else 0)
