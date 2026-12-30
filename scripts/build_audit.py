"""Fill the generated parts of docs/reference/audit-of-earlier-repos.md from data/audit_pages.csv and data/audit_findings.csv.

    python scripts/build_audit.py           # write
    python scripts/build_audit.py --check   # fail if out of date
"""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "docs/reference/audit-of-earlier-repos.md"
rows = lambda n: list(csv.DictReader((ROOT / "data" / n).open(newline="", encoding="utf-8")))
pages, finds = rows("audit_pages.csv"), rows("audit_findings.csv")
repos = list(dict.fromkeys(p["repo"] for p in pages))
cell = lambda s: s.replace("|", "\\|").replace("<", "&lt;").replace("*", "\\*").replace("_", "\\_").replace("$", "\\$")
short = lambda p: p.split("/")[-1].removesuffix(".md")
LABEL = {"yes": "Yes", "yes_with_notes": "With notes", "no": "**No**"}


def overview():
    out = ["| Repository | Pages checked | Safe to link | With notes | Do not link | Errors | Outdated | No source found |", "|---|---|---|---|---|---|---|---|"]
    tot = Counter()
    for r in repos:
        v, k = Counter(p["verdict"] for p in pages if p["repo"] == r), Counter(f["kind"] for f in finds if f["repo"] == r)
        row = [sum(v.values()), v["yes"], v["yes_with_notes"], v["no"], k["error"], k["outdated"], k["unverified"]]
        tot.update(dict(enumerate(row)))
        out.append(f"| `{r}` | " + " | ".join(map(str, row)) + " |")
    out.append("| **Total** | " + " | ".join(f"**{tot[i]}**" for i in range(7)) + " |")
    return "\n".join(out)


def page_tables():
    out = []
    for r in repos:
        ps = [p for p in pages if p["repo"] == r]
        out += [f"<details><summary><code>{r}</code>: {len(ps)} pages</summary>", "", "| Page | Link? | Read it for | Do not rely on |", "|---|---|---|---|"]
        for p in ps:
            name = f"`{p['path']}`" if p["verdict"] == "no" else f"[{cell(short(p['path']))}](https://github.com/FrankHuang94/{r}/blob/HEAD/{p['path'].replace(' ', '%20')})"
            out.append(f"| {name} | {LABEL[p['verdict']]} | {cell(p['read_for'])} | {cell(p['do_not_rely_on'])} |")
        out += ["", "</details>", ""]
    return "\n".join(out).strip()


def high():
    out = []
    for r in repos:
        fs = [f for f in finds if f["repo"] == r and f["severity"] == "high"]
        if not fs:
            continue
        out += [f"<details><summary><code>{r}</code>: {len(fs)} serious findings</summary>", "", "| Id | Page | Kind | It says | What we found | Source |", "|---|---|---|---|---|---|"]
        for f in fs:
            src = f"[link]({f['source_url']})" if f["source_url"] else "none found" if f["kind"] == "unverified" else "arithmetic"
            out.append(f"| {f['finding_id']} | `{short(f['path'])}` | {f['kind']} | {cell(f['says'])} | {cell(f['correct'])} | {src} |")
        out += ["", "</details>", ""]
    return "\n".join(out).strip()


t = PAGE.read_text(encoding="utf-8")
new = t
for k, f in {"overview": overview, "pages": page_tables, "high": high}.items():
    new, n = re.subn(rf"(<!-- {k}:start -->\n).*?(\n<!-- {k}:end -->)", lambda m: m[1] + f() + m[2], new, flags=re.S)
    if n != 1:
        raise SystemExit(f"marker {k} not found once in {PAGE.name}")
if "--check" in sys.argv:
    print("[ok] audit" if new == t else "  ERROR: audit page is out of date; run `make audit`\n[FAIL] audit")
    sys.exit(new != t)
PAGE.write_text(new, encoding="utf-8")
print("wrote", PAGE)
