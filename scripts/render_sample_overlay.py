"""Render a known Quranic dua as a CI visual sample using the official Amiri font."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ad3ya.overlay import create_overlay

TEXT = "رَبَّنَا آتِنَا فِي الدُّنْيَا حَسَنَةً وَفِي الْآخِرَةِ حَسَنَةً وَقِنَا عَذَابَ النَّارِ"


def main() -> None:
    font = ROOT / ".ci-assets" / "Amiri-Regular.ttf"
    output = ROOT / "artifacts" / "amiri-overlay-sample.png"
    create_overlay(
        TEXT,
        str(font),
        str(output),
        width=1080,
        height=1920,
        font_size=82,
        max_text_width=920,
        line_spacing=36,
    )
    print(f"Created {output}")


if __name__ == "__main__":
    main()
