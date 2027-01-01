"""Run with python3 -m unittest discover -s .agents/skills/illustrate-book/scripts -p test_editing.py"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from compare_cuts import compare, inventory
from scene_review import card

ORIGINAL = """---
title: Study
---
# Lesson
> **全書座標** 第三講
**基督焦點** 行動。再說一遍。
## 經文 (Scripture)
### CUV
> ^1^甲。^2^乙。
### English
> ^1^A. ^2^B.
---
## 你看見耶穌了嗎
結語。
"""


class EditingTest(unittest.TestCase):
    def test_prose_cut(self):
        shorter = ORIGINAL.replace("再說一遍。", "")
        with redirect_stdout(StringIO()):
            self.assertFalse(compare(ORIGINAL, shorter))
        self.assertLess(inventory(shorter)[1], inventory(ORIGINAL)[1])

    def test_same_size_changes_and_losses(self):
        for change in ("title: Study", "> **全書座標** 第三講", "## 你看見耶穌了嗎", "---\n##", "乙。", "B."):
            with self.subTest(change=change), redirect_stdout(StringIO()):
                self.assertTrue(compare(ORIGINAL, ORIGINAL.replace(change, "")))
        with redirect_stdout(StringIO()):
            self.assertTrue(compare(ORIGINAL, ORIGINAL.replace("甲。^2^乙", "乙。^2^甲")))
            self.assertTrue(compare("plain text", "plain text"))

    def test_sheet(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "lesson.md"
            (path.parent / "figures").mkdir()
            (path.parent / "figures/test.jpg").write_bytes(b"\xff\xd8\xff")
            source = r"""![畫面](figures/test.jpg)
{\small\bfseries\color{CommentaryBrown} 圖說}\quad {\small 啟 1}
**基督焦點** <編者> & 註
"""
            path.write_text(source, encoding="utf-8")
            result = card(path, 1)
            for item in ("圖說", "啟 1", 'alt="畫面"', "&lt;編者&gt; &amp; 註", "data:image/jpeg;base64,"):
                self.assertIn(item, result)
            for broken in (source * 2, source.replace("畫面", ""), source.replace("基督焦點", "焦點")):
                path.write_text(broken, encoding="utf-8")
                with self.assertRaises(ValueError):
                    card(path, 1)


if __name__ == "__main__":
    unittest.main()
