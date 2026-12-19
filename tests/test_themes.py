import subprocess
import sys
import unittest

from pdf_export import PALETTES


class ThemeTests(unittest.TestCase):
    def test_palette(self):
        self.assertEqual(PALETTES["default"], ((20, 72, 94), (27, 37, 44)))
        self.assertEqual(PALETTES["osintech"][0], (35, 101, 67))

    def test_requires_export(self):
        result = subprocess.run([sys.executable, "linkedin2md.py", "convert", "--input",
                                 "examples/input", "--dry-run", "--pdf-theme", "minimal"],
                                capture_output=True, text=True)
        self.assertIn("--pdf-theme requires --pdf", result.stderr)
