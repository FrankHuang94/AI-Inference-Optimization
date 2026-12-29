"""Rebuild the contents tables in README.md and docs/README.md from data/outline.yml. --check fails if they are stale."""
import re
import sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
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


stale = []
for f, body in [(ROOT / "README.md", short()), (ROOT / "docs/README.md", full("../"))]:
    s = f.read_text()
    n = MARK.sub(lambda m: m[1] + body + m[2], s)
    if n != s:
        stale.append(f.name)
        if "--check" not in sys.argv:
            f.write_text(n)
print("[FAIL] nav is stale: run `make nav`" if stale and "--check" in sys.argv else "[ok] nav")
sys.exit(bool(stale) and "--check" in sys.argv)
