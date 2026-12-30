"""Rebuild every picture into a temporary folder and compare with the committed files."""
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import matplotlib
from common import ROOT, Report

r = Report("visuals")
HELP = {"svgkit.py", "chartkit.py", "palette.py", "timeline.py", "story_kit.py", "engine_kit.py"}
names = {}
for p in sorted((ROOT / "scripts/viz").glob("*.py")):          # one picture, one script: a second script must not overwrite the first
    for f in set(re.findall(r'"((?:svg|charts|anim)/[\w.-]+\.svg)"', p.read_text(encoding="utf-8"))):
        k = f.split("/")[1]
        if k in names and names[k] != p.name and p.name not in HELP:
            r.err(f"{k}: drawn by {names[k]} and by {p.name}")
        names.setdefault(k, p.name)
scripts = [p for p in sorted((ROOT / "scripts/viz").glob("*.py")) if p.name not in HELP]
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, VIZ_OUT=tmp, MPLCONFIGDIR=os.environ.get("MPLCONFIGDIR", tmp + "/mpl"))
    with ThreadPoolExecutor(4) as ex:
        for p, q in zip(scripts, ex.map(lambda p: subprocess.run([sys.executable, str(p)], env=env, capture_output=True, text=True), scripts)):
            if q.returncode:
                r.err(f"{p.name}: {(q.stderr or q.stdout).strip().splitlines()[-1]}")
    made = {f.relative_to(tmp).as_posix(): f for f in Path(tmp).rglob("*.svg")}
    have = {f.relative_to(ROOT / "docs/assets").as_posix(): f for f in (ROOT / "docs/assets").rglob("*.svg")}
    for k in sorted(set(have) - set(made)):
        r.err(f"{k}: no script draws this file")
    for k in sorted(set(made) - set(have)):
        r.err(f"{k}: drawn by a script but not committed; run `make visuals`")
    pinned = (ROOT / "requirements.txt").read_text().split("matplotlib==")[1].split()[0] == matplotlib.__version__
    for k in sorted(set(made) & set(have)):
        if made[k].read_bytes() != have[k].read_bytes():
            (r.err if pinned or "/charts/" not in "/" + k else r.warn)(f"{k}: differs from what its script draws; run `make visuals`")
r.note(f"{len(have)} pictures rebuilt and compared")
r.finish()
