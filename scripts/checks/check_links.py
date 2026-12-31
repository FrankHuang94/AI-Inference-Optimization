"""Links. Default: internal files and anchors, old-repo link style, pinned source links have valid form.
--external also opens every outside URL (slow; blocked sites are listed, not failed) and checks pinned source lines."""
import re
import sys
from concurrent.futures import ThreadPoolExecutor
import urllib.request
from common import FENCE, ROOT, Report, rows, slug

r = Report("links")
EXT = "--external" in sys.argv
LINK = re.compile(r"\[(?:[^\[\]]|\[[^\]]*\])*\]\(([^)\s]+)\)|<(https?://[^>\s]+)>")
pins = {}                                # one repository can hold several frameworks, each with its own pinned commit
for f in rows("frameworks.csv"):
    if f["pinned_commit"]:
        pins.setdefault(f["repo_url"].rstrip("/").lower(), set()).add(f["pinned_commit"])
# Old versions that a case study quotes on purpose. Name the version in the text beside the link.
HISTORIC = {"0b3ba88f165976e77ca5e6a7a3f5bba4562b80af": "vLLM 0.22.0, case 3.19.1", "2ccd9fd8c5331ee5bd53185772d7ed615a3a8c30": "SGLang 0.1.3, case 3.19.2",
            "bde25e62b33b05113519e5dbf75abda06a03328e": "TGI 1.0.0, case 3.19.3", "v3.0.0": "TGI 3.0.0, page 3.16 and case 3.19.3",
            "986edc858a13d92aa9bd2731710bd95e9e5c672d": "vLLM repair of May 2026, case 3.19.5", "c188749bcdaa2c72cc3c8a4a28e722af2abc4bb8": "vLLM change 35850, case 3.19.6",
            "de9edcc0d6f3c7c83b96275e75bf95c51c827bfb": "Ray on 30 December 2026, page 4.3.12: its rules with the seat of 28 December, newer than release 2.61.0"}
OLD = ["ai_inference_claude", "vllm_sglang_claude", "model_quantization_claude", "ML_AI_Algorithm_Calude_Sonet_5",
       "datacenter_networking_claude", "nvidia_deep_dive_claude", "custom_asic_claude_opus"]
files = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts and p.name != "BUILD_SPEC_inference.md" and "node_modules" not in p.parts]
urls, anchors = {}, {}


def anchor_set(p):
    if p not in anchors:
        seen, out = {}, set()
        t = p.read_text(encoding="utf-8")
        for h in re.findall(r"^#{1,6} (.+)$", FENCE.sub("", t), flags=re.M):
            a = slug(h)
            out.add(a if a not in seen else f"{a}-{seen[a]}")
            seen[a] = seen.get(a, 0) + 1
        out |= set(re.findall(r'<a (?:id|name)="([^"]+)"', t))
        anchors[p] = out
    return anchors[p]


for f in files:
    rel = f.relative_to(ROOT)
    s = FENCE.sub("", f.read_text(encoding="utf-8"))
    s = re.sub(r"`[^`\n]*`", "", s)
    for m in LINK.finditer(s):
        u = m.group(1) or m.group(2)
        if u.startswith(("http://", "https://")):
            urls.setdefault(u, set()).add(str(rel))
            g = re.match(r"https://github\.com/FrankHuang94/([^/]+)/(?:blob|tree)/([^/]+)/", u)
            if g and g.group(1) in OLD and g.group(2) != "HEAD":
                r.err(f"{rel}: link earlier repos with /blob/HEAD/: {u}")
            g = re.match(r"(https://github\.com/[^/]+/[^/]+)/(?:blob|tree)/([^/]+)/", u)
            if g and g.group(1).lower() in pins and g.group(2) not in pins[g.group(1).lower()] and g.group(2) not in HISTORIC:
                r.err(f"{rel}: source link is not at the pinned commit: {u}")
        elif u.startswith("mailto:"):
            r.err(f"{rel}: mailto link")
        else:
            path, _, frag = u.partition("#")
            tgt = (f.parent / path).resolve() if path else f
            if not tgt.exists():
                r.err(f"{rel}: broken link {u}")
            elif frag and tgt.suffix == ".md" and frag not in anchor_set(tgt):
                r.err(f"{rel}: no heading '#{frag}' in {tgt.relative_to(ROOT)}")
r.note(f"{len(files)} files, {len(urls)} different outside links")


def fetch(u):
    q = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (link check)"})
    try:
        with urllib.request.urlopen(q, timeout=25) as h:
            return h.status, h.read(4_000_000) if "raw.githubusercontent" in u else b""
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:  # noqa: BLE001
        return type(e).__name__, b""


if EXT:
    for d in ("companies", "funding", "revenue", "deals", "benchmarks", "milestones", "frameworks", "framework_features",
              "case_studies", "prices", "gpu_prices", "techniques", "hardware_generations"):
        for q in rows(d + ".csv"):
            urls.setdefault(q["source_url"].split("#")[0], set()).add(f"data/{d}.csv")
    jobs = {}
    for u in urls:
        g = re.match(r"https://github\.com/([^/]+/[^/]+)/blob/([^/]+)/([^#]+)(?:#L(\d+)(?:-L(\d+))?)?", u)
        jobs[u] = f"https://raw.githubusercontent.com/{g[1]}/{g[2]}/{g[3]}" if g else u.split("#")[0]
    with ThreadPoolExecutor(12) as ex:
        res = dict(zip(jobs, ex.map(fetch, jobs.values())))
    blocked = []
    for u, (code, body) in res.items():
        if code == 200:
            g = re.search(r"#L(\d+)(?:-L(\d+))?$", u)
            if g and "github.com" in u and body and int(g[2] or g[1]) > body.count(b"\n") + 1:
                r.err(f"line range beyond end of file: {u}")
        elif code in (404, 410):
            r.err(f"{code} {u}  <- {', '.join(sorted(urls[u]))}")
        else:
            blocked.append(f"{code} {u}")
    for b in sorted(blocked):
        r.warn("could not open: " + b)
r.finish()
