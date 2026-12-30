"""The chart helper must refuse a picture whose words collide or run off the edge, and accept one that just fits."""
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "viz"))
import chartkit as K


class ChartChecks(unittest.TestCase):
    def draw(self, *labels):
        fig, ax = K.figure("Test", "Test")
        ax.set_xlim(0, 100); ax.set_ylim(0, 100)
        for x, y, s in labels:
            ax.text(x, y, s)
        old = os.environ.get("VIZ_OUT")
        with tempfile.TemporaryDirectory() as d:
            os.environ["VIZ_OUT"] = d
            try:
                K.save(fig, "charts/t.svg", "Source: test.", "t", "d")
            finally:
                K.plt.close(fig)
                os.environ.pop("VIZ_OUT") if old is None else os.environ.update(VIZ_OUT=old)

    def test_words_apart_pass(self):
        self.draw((10, 50, "left label"), (60, 50, "right label"))

    def test_words_on_top_of_each_other_fail(self):
        with self.assertRaisesRegex(SystemExit, "overlap"):
            self.draw((10, 50, "left label"), (14, 51, "right label"))

    def test_words_off_the_edge_fail(self):
        with self.assertRaisesRegex(SystemExit, "outside"):
            self.draw((95, 50, "a label that is far too long for the space that is left"))


if __name__ == "__main__":
    unittest.main()
