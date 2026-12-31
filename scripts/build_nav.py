"""Rebuild the contents tables in README.md and docs/README.md from data/outline.yml, and the counts of words, pictures and rows in PROGRESS.md. --check fails if the contents tables are stale."""
import csv
import re
import sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/checks"))
from common import FENCE, words  # noqa: E402
o = yaml.safe_load((ROOT / "data/outline.yml").read_text())
MARK = re.compile(r"(<!-- nav:start -->\n).*?(<!-- nav:end -->)", re.S)
BADGE = {"sample": "sample, ready for review", "draft": "draft", "final": "finished"}


def full(prefix):
    out = []
    for k, name in o["parts"].items():
        pages = [p for p in o["pages"] if p["part"] == k]
        done = sum(p["status"] != "planned" for p in pages)
        out.append(f"### {'Reference' if k == 9 else f'Part {k}. {name}'}\n\n{done} of {len(pages)} pages written.\n\n| Page | Title | Status | Session |\n|---|---|---|---|")
        for p in pages:
            t = f"[{p['title']}]({prefix}{p['path']})" if p["status"] != "planned" else p["title"]
            out.append(f"| {p['id']} | {t} | {BADGE.get(p['status'], 'planned')} | {p['session']} |")
        out.append("")
    return "\n".join(out)


def short():
    out = ["| Part | Focus | Pages written | Planned words |", "|---|---|---|---|"]
    for k, name in o["parts"].items():
        pages = [p for p in o["pages"] if p["part"] == k]
        out.append(f"| {'Reference' if k == 9 else k} | {name}{' ★' if k in (2, 3, 4) else ''} | {sum(p['status'] != 'planned' for p in pages)} of {len(pages)} | {sum(p['target_words'] for p in pages):,} |" if k != 9 else
                   f"| Reference | Glossary, papers, timeline, conversation guide | {sum(p['status'] != 'planned' for p in pages)} of {len(pages)} | |")
    return "\n".join(out) + "\n"


def progress():
    """The table "Pages against target": words and pictures counted as the checks count them. Rows are matched by the page number at their start."""
    f = ROOT / "PROGRESS.md"; s = f.read_text(); page = {str(p["id"]): p for p in o["pages"]}; known = set(re.findall(r"^\| (\d[\d.]*) [^|]*\| [\d,]+ \|", s, re.M))

    def row(m):
        t = (ROOT / page[m[2]]["path"]).read_text()
        pics = len(re.findall(r"!\[[^\]]*\]\([^)]*\)", t)) + sum(b[0].startswith("```mermaid") for b in FENCE.finditer(t))
        return f"{m[1]}| {words(t):,} |{m[4]}| {pics} |"
    size = lambda n: f"{sum(1 for _ in csv.DictReader((ROOT / 'data' / n).open(encoding='utf-8'))):,}"
    s = re.sub(r"^\| ((?:[a-z_]+\.csv(?:, )?)+) \| [\d, ]+ \|", lambda m: f"| {m[1]} | {', '.join(size(n) for n in m[1].split(', '))} |", s, flags=re.M)
    f.write_text(re.sub(r"^(\| (\d[\d.]*) [^|]*)\| ([\d,]+) \|([^|]*)\| (\d+) \|", lambda m: row(m) if m[2] in page else m[0], s, flags=re.M))
    return [i for i, p in page.items() if p["status"] != "planned" and i not in known]


stale = []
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
