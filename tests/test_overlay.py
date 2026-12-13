import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ad3ya.overlay import create_overlay


class OverlayInputTests(unittest.TestCase):
    def test_rejects_empty_text(self):
        with self.assertRaises(ValueError):
            create_overlay("  ", "missing.ttf", "out.png")

    def test_rejects_missing_font(self):
        with self.assertRaises(FileNotFoundError):
            create_overlay("اللهم اغفر لي", "missing.ttf", "out.png")

    def test_rejects_invalid_dimensions(self):
        with tempfile.TemporaryDirectory() as directory:
            font = Path(directory) / "font.ttf"
            font.touch()
            with self.assertRaises(ValueError):
                create_overlay("دعاء", str(font), str(Path(directory) / "out.png"), width=0)


if __name__ == "__main__":
    unittest.main()
