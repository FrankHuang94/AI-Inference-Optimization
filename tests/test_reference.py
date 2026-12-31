"""The list pages (glossary, papers, timeline, fast path, flashcards, questions) hold what they promise and agree with the pages that they point to."""
import csv
import re
import subprocess
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
PAGE = {str(p["id"]): p for p in yaml.safe_load((ROOT / "data/outline.yml").read_text(encoding="utf-8"))["pages"]}
WORDS = dict(zero=0, three=3, four=4, five=5, six=6, seven=7, eight=8, nine=9, ten=10, eleven=11, twelve=12, fourteen=14, fifteen=15, seventeen=17, fifty=50)


def rows(name):
    with (ROOT / "data" / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def numbers(s):
    s = re.sub(r"(?<=\d),(?=\d{3})", "", s)
    return set(re.findall(r"\d+(?:\.\d+)?", s)) | {str(v) for k, v in WORDS.items() if re.search(rf"\b{k}\b", s, re.I)}


class Reference(unittest.TestCase):
    def test_pages_are_built_from_the_data(self):
        r = subprocess.run([sys.executable, str(ROOT / "scripts/build_reference.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_glossary(self):
        g = rows("glossary.csv")
        self.assertGreaterEqual(len(g), 300)
        self.assertEqual(len({r["term"].lower() for r in g}), len(g))
        for r in g:
            self.assertTrue(not r["page"] or r["page"] in PAGE, r)
            self.assertLessEqual(len(r["meaning"].split()), 32, r["term"])

    def test_papers(self):
        p = rows("key_papers.csv"); m = {r["milestone_id"]: r for r in rows("milestones.csv")}
        self.assertEqual(len(p), 60)
        self.assertEqual(len({r["source_url"] for r in p}), 60)
        for r in p:
            self.assertTrue((ROOT / r["page"]).exists(), r["page"])
            if r["paper_id"] in m and "arxiv" in r["source_url"]:                 # the date of the first version, as in the history
                self.assertEqual(r["date"][:7], m[r["paper_id"]]["date"][:7], r["paper_id"])

    def test_timeline_uses_known_events(self):
        m = {r["milestone_id"] for r in rows("milestones.csv")}; t = rows("master_timeline.csv")
        self.assertEqual(len({r["milestone_id"] for r in t}), len(t))
        for r in t:
            self.assertIn(r["milestone_id"], m); self.assertIn(r["page"], PAGE); self.assertIn(r["lane"], ("technique", "engine", "model", "price", "company", "chip"))

    def test_questions(self):
        q = rows("diligence.csv")
        self.assertEqual(len(q), 100)
        self.assertEqual(sum(r["key"] == "yes" for r in q), 30)
        for r in q:
            self.assertIn(r["page"], PAGE)
            self.assertEqual(bool(r["strong_answer"]) and bool(r["evasive_answer"]), r["key"] == "yes", r["question_id"])

    def test_flashcards(self):
        """200 cards, and every number of a card stands on the page that it names."""
        if not (ROOT / "data/flashcards.csv").exists():
            self.skipTest("not written yet")
        c = rows("flashcards.csv"); self.assertEqual(len(c), 200); self.assertEqual(len({r["question"] for r in c}), 200)
        for r in c:
            text = numbers((ROOT / PAGE[r["page"]]["path"]).read_text(encoding="utf-8")) | {"2022", "2023", "2024", "2025", "2026"}
            self.assertFalse(numbers(r["question"] + " " + r["answer"]) - text, (r["page"], r["question"]))

    def test_front_door(self):
        """The counts in README.md are those of the files."""
        s = (ROOT / "README.md").read_text(encoding="utf-8"); n = {k: len(rows(f"{k}.csv")) for k in ("companies", "funding", "revenue", "deals", "benchmarks", "prices", "milestones", "frameworks", "visuals")}
        play = sum(r["kind"] == "interactive" for r in rows("visuals.csv"))
        self.assertIn(f"{len(PAGE)} pages, {n['visuals'] - play} pictures, {play} pages to play with", s)
        self.assertIn(f"{n['companies']} companies, {n['funding']} funding rounds, {n['revenue']} revenue figures, {n['deals']} deals, {n['benchmarks']:,} measurements, {n['prices']} token prices, {n['milestones']:,} dated events and {n['frameworks']} programs", s)

    def test_framework_rules(self):
        """The rules of the framework comparison explorer follow page 3.15."""
        js = 'const {fits}=require(process.argv[1]);const f=(o)=>Object.fromEntries(fits(o).map(x=>[x.id,x.s]));console.log(JSON.stringify([f({where:"server",chip:"nvidia",load:"chat",owner:false}),f({where:"server",chip:"amd",load:"chat",owner:false}),f({where:"one",chip:"apple",load:"chat",owner:false}),f({where:"many",chip:"nvidia",load:"agent",owner:true})]))'
        s = re.search(r"<script>(.*)</script>", (ROOT / "docs/interactive/framework-comparison-explorer.html").read_text(encoding="utf-8"), re.S)[1].split("if(typeof document")[0]
        import json, tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".cjs", delete=False) as f:
            f.write(s)
        a, b, c, d = json.loads(subprocess.run(["node", "-e", js, f.name], capture_output=True, text=True, check=True).stdout); Path(f.name).unlink()
        self.assertEqual((a["vllm"], a["sglang"]), ("y", "y"))
        self.assertEqual(b["tensorrt-llm"], "n")
        self.assertEqual(c["llama-cpp"], "y")
        self.assertEqual({k for k, v in d.items() if v == "y"}, {"vllm", "llm-d"})


if __name__ == "__main__":
    unittest.main()
