"""The Chinese reference translation: the status script finds what it should, and every page says what it is."""
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "checks"))
import zh_status  # noqa: E402


class Status(unittest.TestCase):
    def test_scan_and_stamp(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d); (root / "docs").mkdir(); (root / "zh-CN").mkdir()
            (root / "docs" / "a.md").write_text("one\n", encoding="utf-8")
            mark = "<!-- source: docs/%s sha256:%s -->\n"
            page = lambda name, src, text: (root / "zh-CN" / name).write_text(mark % (src, zh_status.fingerprint(text)), encoding="utf-8")
            page("a.md", "a.md", "one\n"); page("gone.md", "gone.md", "x"); (root / "zh-CN" / "plain.md").write_text("no mark\n", encoding="utf-8")
            self.assertEqual(zh_status.scan(root), (["zh-CN/a.md"], [], ["zh-CN/gone.md", "zh-CN/plain.md"]))
            (root / "docs" / "a.md").write_text("two\n", encoding="utf-8")
            self.assertEqual(zh_status.scan(root)[1], ["zh-CN/a.md"])
            zh_status.stamp("zh-CN/a.md", root)
            self.assertEqual(zh_status.scan(root)[0], ["zh-CN/a.md"])


class Pages(unittest.TestCase):
    def test_every_page_names_its_source_and_its_limits(self):
        pages = sorted((ROOT / "zh-CN").rglob("*.md")); self.assertGreater(len(pages), 130); self.assertEqual(zh_status.scan()[2], [])
        for p in pages:
            head = p.read_text(encoding="utf-8")[:900]; src = zh_status.MARK.search(head)
            with self.subTest(page=p.relative_to(ROOT).as_posix()):
                self.assertIsNotNone(src); self.assertIn("仅供参考", head)
                link = re.search(r"英文(?:原文|目录)\]\(([^)]+)\)", head)
                self.assertEqual(os.path.normpath(p.parent / link.group(1)), str(ROOT / src.group(1)))


if __name__ == "__main__":
    unittest.main()
