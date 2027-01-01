import argparse
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import build_trial as trial


class TrialTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = trial.SKILL.parents[2]
        cls.source = trial.SKILL / "assets/reading-trial.json"

    def setUp(self):
        self.data = json.loads(self.source.read_text(encoding="utf-8"))

    def test_bilingual_examples(self):
        built = trial.prepare(self.root, self.data)
        self.assertEqual(len(built["pages"]), 3)
        self.assertTrue(built["pages"][0]["image"].startswith("data:image/png;base64,"))
        self.assertTrue(built["pages"][1]["image"].startswith("data:image/jpeg;base64,"))
        self.assertEqual(len(built["pages"][2]["zh"]["table"]), 6)

    def letters(self):
        return json.loads((self.source.parent / "seven-letters.json").read_text(encoding="utf-8"))

    def test_pairs_cover_all_seven_churches(self):
        data = trial.prepare(self.root, self.letters())
        comparisons = data["closing"]["comparisons"]
        self.assertEqual(len(comparisons), 4)
        self.assertEqual(len(data["pages"]), 7)
        self.assertEqual({page["key"] for page in data["pages"]},
                         {key for pair in comparisons for key, ref in pair["readings"]})

    def test_reference_visible_on_page_is_checked(self):
        data = self.letters()
        data["pages"][0]["en"]["evidence"][0][0] = "2:8"
        with self.assertRaisesRegex(ValueError, "en selection"):
            trial.prepare(self.root, data)

    def test_both_languages_need_same_paired_locator(self):
        data = self.letters()
        data["pages"][-1]["en"]["evidence"][-1][0] = "3:19–20"
        with self.assertRaisesRegex(ValueError, "one en summary"):
            trial.prepare(self.root, data)

    def test_cannot_pair_with_self_or_unknown_reading(self):
        for key, error in [("03b-philadelphia", "different readings"), ("absent", "Unknown reading")]:
            data = self.letters()
            data["closing"]["comparisons"][0]["readings"][1][0] = key
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, error):
                trial.prepare(self.root, data)

    def test_missing_english_selection(self):
        self.data["pages"][0]["en"]["need"] = ["13:3-5"]
        with self.assertRaisesRegex(ValueError, "en selection"):
            trial.prepare(self.root, self.data)

    def test_missing_lookup_anchor(self):
        self.data["pages"][2]["anchors"] = ["missing-table-test"]
        with self.assertRaisesRegex(ValueError, "source changed"):
            trial.prepare(self.root, self.data)

    def test_mismatched_art(self):
        self.data["pages"][0]["image"] = self.data["pages"][1]["image"]
        with self.assertRaisesRegex(ValueError, "image reference"):
            trial.prepare(self.root, self.data)

    def test_script_text_is_escaped(self):
        value = "</script><script>test</script>"
        self.assertNotIn(value, trial.render({"note": value}))

    def test_preserve_existing_proof(self):
        with TemporaryDirectory() as folder:
            out = Path(folder) / "proof.html"
            out.write_text("existing", encoding="utf-8")
            argv = ["build_trial.py", "--root", str(self.root), "-o", str(out)]
            with patch.object(sys, "argv", argv), redirect_stderr(StringIO()), redirect_stdout(StringIO()):
                with self.assertRaises(SystemExit) as failure:
                    trial.main()
                self.assertEqual(failure.exception.code, 2)
            self.assertEqual(out.read_text(encoding="utf-8"), "existing")


if __name__ == "__main__":
    unittest.main()
