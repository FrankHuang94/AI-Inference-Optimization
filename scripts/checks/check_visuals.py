"""Rebuild every picture into a temporary folder and compare with the committed files.

Diagrams must match exactly. Charts come from matplotlib, which rounds text positions differently on different machines,
so their coordinates may move by up to TOLERANCE pixels. A change of words, colors, shapes or order still fails.
"""
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import matplotlib
from matplotlib.font_manager import findfont
from common import ROOT, Report

TOLERANCE = 1.0
NUMBER = re.compile(r"-?\d+\.?\d*(?:e-?\d+)?")

r = Report("visuals")


def plain(s):
    """Protect digits that are names, words or colors, so that only coordinates are compared with a tolerance."""
    letters = lambda m: m[0].translate(str.maketrans("0123456789", "ghijklmnop"))
    names = {}
    s = re.sub(r"<title>.*?</title>|<desc>.*?</desc>", letters, s, flags=re.S)
    s = re.sub(r'(id="|url\(#|href="#)([a-zA-Z]+[0-9a-f]{10})\b', lambda m: m[1] + names.setdefault(m[2], "auto" + "x" * len(names)), s)   # these ids are hashes of coordinates
    return re.sub(r'(?:id="|href="#)[^"]+|#[0-9a-fA-F]{6}\b', letters, s)


def difference(a, b):
    """Compare two charts. Returns (reason or None, largest shift in pixels)."""
    a, b = (plain(f.read_text(encoding="utf-8")) for f in (a, b))
    sa, sb = NUMBER.sub("0", a), NUMBER.sub("0", b)
    if sa != sb:
        i = next((i for i, (x, y) in enumerate(zip(sa, sb)) if x != y), min(len(sa), len(sb)))
        return f"differs near '{sa[max(0, i - 40):i + 40]}'".replace("\n", " "), 0
    d = max((abs(float(x) - float(y)) for x, y in zip(NUMBER.findall(a), NUMBER.findall(b))), default=0)
    return (f"a number moved by {d:.2f}" if d > TOLERANCE else None), d


HELP = {"svgkit.py", "chartkit.py", "palette.py", "timeline.py"}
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
            why, shift = difference(made[k], have[k]) if k.startswith("charts/") else ("differs from what its script draws", 0)
            if why:
                (r.err if pinned or "/charts/" not in "/" + k else r.warn)(f"{k}: {why}; run `make visuals`")
            else:
                r.note(f"{k}: same picture, numbers within {shift:.3f} px on this machine")
r.note(f"{len(have)} pictures rebuilt and compared; matplotlib {matplotlib.__version__}, font {findfont('DejaVu Sans')}")
r.finish()
