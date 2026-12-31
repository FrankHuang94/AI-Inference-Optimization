"""Rebuild the contents tables in README.md and docs/README.md from data/outline.yml, and the counts of words, pictures and rows in PROGRESS.md. --check fails if the contents tables are stale."""
import csv
import re
import sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/checks"))
from common import minutes, pictures, words  # noqa: E402
o = yaml.safe_load((ROOT / "data/outline.yml").read_text())
MARK = re.compile(r"(<!-- nav:start -->\n).*?(<!-- nav:end -->)", re.S)
BADGE = {"sample": "sample, ready for review", "draft": "draft", "planned": "planned"}


def head(p):
    """Question and reading time from the first lines of a page."""
    t = (ROOT / p["path"]).read_text(encoding="utf-8")[:2000]; q = re.search(r"\*\*Question:\*\* (.*?)(?: ·|\n)", t); m = re.search(r"\*\*Reading time:\*\* (?:about )?(\d+) minutes", t)
    q = p.get("question") or (q[1] if q else ""); return q[:1].upper() + q[1:], m[1] if m else ""


def full(prefix):
    out = []
    for k, name in o["parts"].items():
        pages = [p for p in o["pages"] if p["part"] == k]
        out.append(f"### {'Reference' if k == 9 else f'Part {k}. {name}'}\n\n| Page | Title | What it answers | Minutes |\n|---|---|---|---|")
        for p in pages:
            t = f"[{p['title']}]({prefix}{p['path']})" if p["status"] != "planned" else p["title"]; q, m = head(p) if p["status"] != "planned" else ("", "")
            out.append(f"| {p['id']} | {t}{'' if p['status'] == 'final' else ' (' + BADGE[p['status']] + ')'} | {q} | {m} |")
        out.append("")
    return "\n".join(out)


def short():
    out = ["| Part | Focus | Pages | Words |", "|---|---|---|---|"]
    for k, name in o["parts"].items():
        pages = [p for p in o["pages"] if p["part"] == k]
        n = round(sum(words((ROOT / p["path"]).read_text(encoding="utf-8")) for p in pages if p["status"] != "planned"), -3)
        out.append(f"| {'Reference' if k == 9 else k} | {'Glossary, papers, timeline, conversation guide, flashcards' if k == 9 else name + (' ★' if k in (2, 3, 4) else '')} | {len(pages)} | {n:,} |")
    return "\n".join(out) + "\n"


def progress():
    """The table "Pages against target": words and pictures counted as the checks count them. Rows are matched by the page number at their start."""
    f = ROOT / "PROGRESS.md"; s = f.read_text(); page = {str(p["id"]): p for p in o["pages"]}; known = set(re.findall(r"^\| ((?:\d|R\.)[\d.]*) [^|]*\| [\d,]+ \|", s, re.M))

    def row(m):
        t = (ROOT / page[m[2]]["path"]).read_text()
        return f"{m[1]}| {words(t):,} |{m[4]}| {pictures(t)} |"
    size = lambda n: f"{sum(1 for _ in csv.DictReader((ROOT / 'data' / n).open(encoding='utf-8'))):,}"
    s = re.sub(r"^\| ((?:[a-z_]+\.csv(?:, )?)+) \| [\d, ]+ \|", lambda m: f"| {m[1]} | {', '.join(size(n) for n in m[1].split(', '))} |", s, flags=re.M)
    f.write_text(re.sub(r"^(\| ((?:\d|R\.)[\d.]*) [^|]*)\| ([\d,]+) \|([^|]*)\| (\d+) \|", lambda m: row(m) if m[2] in page else m[0], s, flags=re.M))
    return [i for i, p in page.items() if p["status"] != "planned" and i not in known]


def times():
    """Reading time in the head of each page. Page 6.4 and the reference lists get theirs from build_reference.py."""
    out = []
    for p in o["pages"]:
        f = ROOT / p["path"]
        if p["status"] == "planned" or p["type"] == "reference" or str(p["id"]) == "6.4":
            continue
        s = f.read_text(encoding="utf-8"); n = re.sub(r"(\*\*Reading time:\*\* )[^·|\n]*\d+ minutes", lambda m: f"{m[1]}{minutes(s)} minutes", s, count=1)
        if n != s:
            out.append(f.name)
            if "--check" not in sys.argv:
                f.write_text(n, encoding="utf-8")
    return out


stale = times()
for f, body in [(ROOT / "README.md", short()), (ROOT / "docs/README.md", full("../"))]:
    s = f.read_text()
    n = MARK.sub(lambda m: m[1] + body + m[2], s)
    if n != s:
        stale.append(f.name)
        if "--check" not in sys.argv:
            f.write_text(n)
if "--check" not in sys.argv:
    missing = progress()
    if missing:
        print("  not in the table of PROGRESS.md:", ", ".join(missing))
print("[FAIL] nav is stale: run `make nav`" if stale and "--check" in sys.argv else "[ok] nav")
sys.exit(bool(stale) and "--check" in sys.argv)
