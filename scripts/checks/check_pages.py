"""Page checks: template headings, picture counts and captions, word ranges, excerpts, quotes, tags, privacy."""
import hashlib
import re
import yaml
from common import DATA, FENCE, ROOT, Report, built_pages, rows, words

r = Report("pages")
T = yaml.safe_load((DATA / "templates.yml").read_text())
IMG = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")
reg = {v["visual_id"]: v for v in rows("visuals.csv")}
total = {}

for p in built_pages():
    f = ROOT / p["path"]
    if not f.exists():
        r.err(f"{p['id']}: status is {p['status']} but {p['path']} does not exist")
        continue
    s, tag = f.read_text(encoding="utf-8"), p["path"].split("/", 1)[1]
    n = words(s)
    total[p["id"]] = n
    t = T.get(p["type"], {})
    # 1 template headings, in order
    heads = re.findall(r"^## (.+)$", FENCE.sub("", s), flags=re.M)
    pos = -1
    for want in t.get("headings", []):
        idx = next((i for i, h in enumerate(heads) if h.startswith(want)), None)
        if idx is None:
            r.err(f"{tag}: missing section '{want}'")
        elif idx < pos:
            r.err(f"{tag}: section '{want}' is out of order")
        else:
            pos = idx
    # 2 words
    lo, hi = t.get("words", [0, 10**9])
    if not lo <= n <= hi:
        r.err(f"{tag}: {n} words, allowed {lo}-{hi}")
    # 3 visuals: each picture or Mermaid block is followed by a caption with takeaway, source and date
    pics = [(m.start(), m.end(), m.group(1), m.group(2)) for m in IMG.finditer(s)]
    mer = [(m.start(), m.end(), None, None) for m in FENCE.finditer(s) if m.group(0).startswith("```mermaid")]
    for st, en, alt, src in sorted(pics + mer):
        after = s[en:en + 1200].lstrip()
        cap = after.split("\n\n")[0]
        name = src or "mermaid block"
        if not cap.startswith("**Figure "):
            r.err(f"{tag}: no caption after {name}")
        else:
            if "Source" not in cap:
                r.err(f"{tag}: caption of {name} has no source")
            if not re.search(r"20\d\d", cap):
                r.err(f"{tag}: caption of {name} has no date")
        if alt is not None and len(alt) < 40:
            r.err(f"{tag}: alt text of {name} is too short to stand in for the picture")
    nums = [int(x) for x in re.findall(r"^\*\*Figure (\d+)\.", s, flags=re.M)]
    if nums != list(range(1, len(nums) + 1)):
        r.err(f"{tag}: figures are numbered {nums}")
    nv = len(pics) + len(mer)
    if nv < t.get("visuals", 0):
        r.err(f"{tag}: {nv} visuals, needs {t['visuals']}")
    needs = t.get("needs", [])
    if "animation" in needs and not any("/anim/" in (q[3] or "") for q in pics):
        r.err(f"{tag}: no animation")
    if "timeline" in needs and not any(re.search(r"timeline|history|family", q[3] or "") for q in pics):
        r.err(f"{tag}: no timeline or family tree picture")
    if "interactive" in needs and "/interactive/" not in s:
        r.err(f"{tag}: no link to an interactive page")
    if "evidence_table" in needs and not re.search(r"\|\s*(Grade|Evidence)\s*\|", s):
        r.err(f"{tag}: no table with a Grade or Evidence column")
    if "pinned_version" in needs and not re.search(r"\*\*Version read:\*\*.*[0-9a-f]{40}", s):
        r.err(f"{tag}: must state '**Version read:**' with the full commit id")
    # 4 code excerpts under 25 lines
    for m in FENCE.finditer(s):
        if not m.group(0).startswith("```mermaid") and m.group(0).count("\n") - 1 >= 25:
            r.err(f"{tag}: code excerpt of {m.group(0).count(chr(10)) - 1} lines (limit: under 25)")
    # 5 quotes under 15 words
    body = FENCE.sub("", s)
    for line in re.sub(r"\]\([^)]*\)|<[^>]+>", "", body).split("\n"):
        for q in re.split(r"[“”\"]", line)[1::2]:                     # every second piece of a line stands between quotation marks
            if len(q.split()) < 15:
                continue
            r.err(f"{tag}: quote of {len(q.split())} words: {q[:60]}…")
    # 6 header line, privacy, leftovers
    if "**Checked:**" not in s[:1500]:
        r.err(f"{tag}: header needs a '**Checked:**' date")
    if re.search(r"[\w.+-]+@[\w-]+\.\w{2,}", body):
        r.err(f"{tag}: contains an email address")
    if re.search(r"\bTODO\b|lorem ipsum|TKTK", s):
        r.err(f"{tag}: leftover placeholder")
    k = s.count("[VERIFY]")
    r.note(f"{tag}: {n} words, {nv} visuals" + (f", {k} [VERIFY]" if k else ""))

# registry matches pages
used = {}
for p in built_pages():
    f = ROOT / p["path"]
    if f.exists():
        for m in IMG.finditer(f.read_text(encoding="utf-8")):
            q = (f.parent / m.group(2)).resolve()
            if q.is_relative_to(ROOT):
                used[str(q.relative_to(ROOT))] = p["path"]
regf = {v["file"]: v["page"] for v in reg.values() if v["file"]}
for f, pg in used.items():
    if f not in regf:
        r.err(f"visuals.csv: {f} (used in {pg}) is not registered")
for f, pg in regf.items():
    if not (ROOT / f).exists():
        r.err(f"visuals.csv: {f} does not exist")
    elif f.endswith(".svg") and f not in used:
        r.err(f"visuals.csv: {f} is registered but no page uses it")
for v in reg.values():
    if not v["viewed"]:
        r.err(f"visuals.csv: {v['visual_id']} has not been viewed")
    elif v["file"] and (ROOT / v["file"]).exists() and hashlib.sha256((ROOT / v["file"]).read_bytes()).hexdigest()[:12] != v["viewed_hash"]:
        r.err(f"visuals.csv: {v['visual_id']} changed after it was last viewed")
    for sc in v["script"].split(";"):
        if not (ROOT / sc.strip()).exists():
            r.err(f"visuals.csv: script {sc} for {v['visual_id']} does not exist")
r.note(f"total: {sum(total.values())} words on {len(total)} pages; {len(reg)} registered visuals")
r.finish()
