"""Local fixtures for the two manuscript layouts accepted by excerpt_map.py."""
import argparse
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from excerpt_map import compact, inventory, main, reference


CHAPTER = """[約翰福音 13:1-38]{#study-13}
> ^8^前文
## 經文 (Scripture)
### 中文 — 和合本
> ^3^甲^4^乙^5^丙
> ^14^丁
### English — NASB
> ^14^D
## 生命應用
> ^3^Elsewhere
"""


class ExcerptMapTest(unittest.TestCase):
    def test_marker_scopes(self):
        _, result = inventory(CHAPTER)
        self.assertEqual(result["English"], {(13, 14)})
        self.assertEqual(result["中文"], reference("13:3–5") | {(13, 14)})
        self.assertEqual(compact(result["中文"]), "13:3–5,14")

    def test_nested_language_sections(self):
        text = CHAPTER.replace("### ", "#### ").replace("## 生命應用", """### 二
#### 中文
> ^19^戊
#### English
> ^19^E
## 生命應用""")
        _, result = inventory(text)
        self.assertEqual(result["中文"] & result["English"], {(13, 14), (13, 19)})

    def test_cross_chapter(self):
        text = CHAPTER.replace("[約翰福音 13:1-38]", "啟示錄 21:3-22:1 ").replace("^14^", "^14^x^1^")
        _, result = inventory(text)
        self.assertEqual(compact(result["English"]), "21:14 / 22:1")
        with self.assertRaises(ValueError):
            inventory(text.replace("^14^x^1^D", "^14^D"))

    def test_unknown_layout_or_reordered(self):
        for invalid in [CHAPTER * 2, CHAPTER.replace("English", "notes"),
                        CHAPTER.replace("^5^", "^3^"), CHAPTER.replace("^14^D", "^44^D"),
                        CHAPTER.replace("> ^14^D", "no markers")]:
            with self.subTest(text=invalid), self.assertRaises(ValueError):
                inventory(invalid)

    def test_reject_invalid_input(self):
        for key in ("13", "13:5-3", "13:0", "21:3-22:1"):
            with self.subTest(key=key), self.assertRaises(argparse.ArgumentTypeError):
                reference(key)

    def test_check_only_requested_passages(self):
        with TemporaryDirectory() as folder, redirect_stdout(StringIO()):
            path = Path(folder) / "chapter.md"
            path.write_text(CHAPTER, encoding="utf-8")
            for args, code in [([], 0), (["--need", "13:14"], 0),
                               (["--need", "13:3-5", "13:14"], 1), (["--need", "13:8"], 1)]:
                with self.subTest(args=args), patch.object(sys, "argv", ["excerpt_map.py", str(path), *args]):
                    self.assertEqual(main(), code)
            self.assertEqual(path.read_text(encoding="utf-8"), CHAPTER)


if __name__ == "__main__":
    unittest.main()
