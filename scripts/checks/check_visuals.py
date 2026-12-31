"""Rebuild every picture into a temporary folder and compare with the committed files."""
import contextlib
import multiprocessing
import os
import re
import runpy
import sys
import tempfile
from pathlib import Path

TMP = tempfile.TemporaryDirectory()                       # before matplotlib is loaded, which keeps its list of fonts here
tmp = TMP.name
os.environ["VIZ_OUT"] = tmp
os.environ.setdefault("MPLCONFIGDIR", tmp + "/mpl")
import matplotlib.pyplot
from common import ROOT, Report


def draw(p):
    """Run one script in a fresh copy of this process: nothing is carried over from the script before, and the drawing library is loaded only once."""
    sys.argv, sys.path[0] = [str(p)], str(p.parent)
    with open(os.devnull, "w") as quiet, contextlib.redirect_stdout(quiet), contextlib.redirect_stderr(quiet):
        try:
            runpy.run_path(str(p), run_name="__main__")
        except SystemExit as e:
            return f"stopped with {e.code}" if e.code else ""
        except Exception as e:
            return f"{type(e).__name__}: {e}"
    return ""


r = Report("visuals")
HELP = {"svgkit.py", "chartkit.py", "palette.py", "timeline.py", "story_kit.py", "engine_kit.py", "company_kit.py"}
names = {}
for p in sorted((ROOT / "scripts/viz").glob("*.py")):          # one picture, one script: a second script must not overwrite the first
    for f in set(re.findall(r'"((?:svg|charts|anim)/[\w.-]+\.svg)"', p.read_text(encoding="utf-8"))):
        k = f.split("/")[1]
        if k in names and names[k] != p.name and p.name not in HELP:
            r.err(f"{k}: drawn by {names[k]} and by {p.name}")
        names.setdefault(k, p.name)
scripts = [p for p in sorted((ROOT / "scripts/viz").glob("*.py")) if p.name not in HELP]
with TMP:
    with multiprocessing.get_context("fork").Pool(4, maxtasksperchild=1) as pool:
        for p, e in zip(scripts, pool.imap(draw, scripts, chunksize=1)):
            if e:
                r.err(f"{p.name}: {e.splitlines()[-1]}")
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
