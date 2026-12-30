"""Validate every CSV in data/ against data/schema.yml. Row minimums are targets until the final session (--final)."""
import re
import sys
from common import DATA, Report, rows
import yaml

FINAL = "--final" in sys.argv
r = Report("data")
schema = yaml.safe_load((DATA / "schema.yml").read_text())
tech_ids = {f"2.{i}" for i in range(1, 17)}
cache = {n: rows(n) for n in schema["files"]}
DATE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")
OURS = re.compile(r"(?<![\w/.-])((?:data|scripts|labs)/[\w./-]+\.(?:csv|json|py|md))")      # files of this repository named in a note
SCRATCH = re.compile(r"\b(?:calc_\w+\.(?:py|txt)|raw/[\w.-]+)")                            # working files that a reader cannot open


def check(spec, val, where):
    if val is None:
        return r.err(f"{where}: missing column")
    val = val.strip()
    if not val:
        if spec.get("req"):
            r.err(f"{where}: required value is empty")
        return
    if "enum" in spec and val not in spec["enum"]:
        r.err(f"{where}: '{val}' not in {spec['enum']}")
    t = spec.get("type")
    if t in ("num", "int"):
        try:
            float(val) if t == "num" else int(val)
        except ValueError:
            r.err(f"{where}: '{val}' is not a {t}")
    if t == "date" and not DATE.match(val):
        r.err(f"{where}: '{val}' is not an ISO date")
    if t == "url" and not re.match(r"^https?://\S+$", val):
        r.err(f"{where}: '{val}' is not a URL")
    if t == "sha" and not re.match(r"^[0-9a-f]{40}$", val):
        r.err(f"{where}: '{val}' is not a full commit id")
    if t == "techniques":
        for x in val.split(";"):
            if x.strip() and x.strip() not in tech_ids:
                r.err(f"{where}: unknown technique '{x}'")
    if "fk" in spec:
        f, _, c = spec["fk"].rpartition(".")
        if val not in {q[c] for q in cache[f]}:
            r.err(f"{where}: '{val}' not found in {spec['fk']}")


for name, fs in schema["files"].items():
    if not (DATA / name).exists():
        r.warn(f"{name}: not created yet (target {fs['min_rows']} rows)")
        continue
    cols = dict(fs["columns"])
    if fs.get("common", True):
        cols |= schema["common"]
    data = cache[name]
    if data and set(data[0]) != set(cols):
        r.err(f"{name}: header mismatch; missing {set(cols) - set(data[0])}, unexpected {set(data[0]) - set(cols)}")
        continue
    seen = set()
    for i, row in enumerate(data, 2):
        if None in row:
            r.err(f"{name}:{i}: too many cells (quote commas)")
            continue
        k = row[fs["key"]]
        if k in seen:
            r.err(f"{name}:{i}: duplicate key {k}")
        seen.add(k)
        for c, spec in cols.items():
            check(spec, row[c], f"{name}:{i} [{k}].{c}")
        if "audit" not in name:                            # the audit tables name files of the earlier repositories
            text = re.sub(r"https?://\S+", "", row.get("notes") or "")
            for f in [f for f in OURS.findall(text) if not (DATA.parent / f).exists()] + SCRATCH.findall(text):
                r.err(f"{name}:{i} [{k}].notes: names {f}, which is not in this repository")
    msg = f"{name}: {len(data)} rows (final target {fs['min_rows']})"
    (r.err if FINAL and len(data) < fs["min_rows"] else r.note)(msg)

co = cache.get("companies.csv") or []
if co:
    share = sum(c["software_or_services"] == "yes" for c in co) / len(co)
    (r.note if share >= .7 else r.err)(f"companies.csv: {share:.0%} software or services (minimum 70%)")
r.finish()
