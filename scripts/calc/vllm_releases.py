"""Fetch vLLM release dates from PyPI and save them. Needs the network; the saved file is committed.

    python scripts/calc/vllm_releases.py
"""
import csv
import json
import re
import urllib.request
from pathlib import Path

URL = "https://pypi.org/pypi/vllm/json"
OUT = Path(__file__).resolve().parents[2] / "data/calc/vllm_releases.csv"
d = json.load(urllib.request.urlopen(URL, timeout=30))["releases"]
rows = sorted((v[0]["upload_time"][:10], k) for k, v in d.items() if v)
with OUT.open("w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["date", "version", "minor_release"])
    for date, ver in rows:
        w.writerow([date, ver, "yes" if re.fullmatch(r"\d+\.\d+\.0", ver) else "no"])
print(len(rows), "uploads,", rows[0], "to", rows[-1])
