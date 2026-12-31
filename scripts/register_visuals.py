"""Keep data/visuals.csv in step with the pages.

    python scripts/register_visuals.py                 # sync takeaways, sources, scripts and hashes from page captions
    python scripts/register_visuals.py --viewed FILE.. # record that you looked at these pictures today (after rendering them)

A picture that changes after it was viewed fails `make check` until someone looks at it again.
"""
import csv
import datetime
import hashlib
import re
import sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/visuals.csv"
COLS = ["visual_id", "page", "file", "kind", "script", "takeaway", "sources", "as_of", "viewed", "viewed_hash"]
IMG = re.compile(r"!\[[^\]]*\]\(([^)\s]+)\)|^```mermaid\n.*?^```", re.S | re.M)
scripts = {p.relative_to(ROOT).as_posix(): p.read_text() for p in (ROOT / "scripts/viz").glob("*.py") if p.name not in ("svgkit.py", "chartkit.py", "palette.py", "timeline.py", "story_kit.py", "engine_kit.py", "company_kit.py", "mini_kit.py")}


def clean(s):
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    return re.sub(r"\s+", " ", re.sub(r"[*`]", "", s)).strip()


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()[:12]


old = {r["visual_id"]: r for r in csv.DictReader(OUT.open())} if OUT.exists() else {}
today = datetime.date.today().isoformat()
viewed = {Path(a).resolve() for a in sys.argv[sys.argv.index("--viewed") + 1:]} if "--viewed" in sys.argv else set()
rows = []
for pg in yaml.safe_load((ROOT / "data/outline.yml").read_text())["pages"]:
    f = ROOT / pg["path"]
    if pg["status"] == "planned" or not f.exists():
        continue
    s = f.read_text(encoding="utf-8")
    for n, m in enumerate(IMG.finditer(s), 1):
        cap = re.match(r"\s*\*\*Figure \d+\. (.*?)\*\*(.*?)(?:\n\n|\Z)", s[m.end():], re.S)
        if not cap:
            raise SystemExit(f"{pg['path']}: picture {n} has no caption")
        src = clean(cap[2].split("Source:", 1)[-1])
        yr = re.findall(r"20\d\d", src)
        if m[1]:
            p = (f.parent / m[1]).resolve(); rel = p.relative_to(ROOT).as_posix(); vid = p.stem
            kind = "animation" if "/anim/" in rel else "chart" if "/charts/" in rel else "svg"
            sc = [k for k, t in scripts.items() if p.name in t]
            if not sc:
                raise SystemExit(f"{rel}: no script in scripts/viz draws this file")
            h, script = digest(p), sc[0]
        else:
            p, rel, vid, kind, script = f, "", f"{f.stem}-mermaid-{n}", "mermaid", pg["path"]
            h = hashlib.sha256(m[0].encode()).hexdigest()[:12]
        o = old.get(vid, {})
        v, vh = o.get("viewed", ""), o.get("viewed_hash", "")
        if p in viewed or (kind == "mermaid" and f.resolve() in viewed):
            v, vh = today, h
        rows.append(dict(visual_id=vid, page=pg["path"], file=rel, kind=kind, script=script, takeaway=clean(cap[1]), sources=src, as_of=max(yr) if yr else "", viewed=v, viewed_hash=vh))
for p in sorted((ROOT / "docs/interactive").glob("*.html")):
    o = old.get(p.stem, {}); h = digest(p)
    v, vh = (today, h) if p.resolve() in viewed else (o.get("viewed", ""), o.get("viewed_hash", ""))
    rel = p.relative_to(ROOT).as_posix()
    title = re.search(r"<h1>(.*?)</h1>", p.read_text())[1]
    rows.append(dict(visual_id=p.stem, page=rel, file=rel, kind="interactive", script=rel, takeaway=title, sources="formulas and sources are stated on the page", as_of=today[:4], viewed=v, viewed_hash=vh))
with OUT.open("w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, COLS, lineterminator="\n"); w.writeheader(); w.writerows(rows)
left = [r["visual_id"] for r in rows if not r["viewed"] or (r["kind"] != "mermaid" and r["viewed_hash"] != digest(ROOT / r["file"]))]
print(f"{len(rows)} visuals registered; not viewed since last change: {left or 'none'}")
