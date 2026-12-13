"""Create a transparent Arabic RTL text overlay for vertical dua videos."""
from __future__ import annotations

import argparse
from pathlib import Path


def _shape_arabic(text: str) -> str:
    try:
        import arabic_reshaper
        from bidi.algorithm import get_display
    except ImportError as exc:
        raise RuntimeError(
            "Install requirements.txt (arabic-reshaper and python-bidi) for Arabic shaping"
        ) from exc
    return get_display(arabic_reshaper.reshape(text))


def create_overlay(
    text: str,
    font_path: str,
    output: str,
    *,
    width: int = 1080,
    height: int = 1920,
    font_size: int = 76,
    fill: tuple[int, int, int, int] = (255, 255, 255, 255),
    max_text_width: int = 920,
    line_spacing: int = 28,
) -> None:
    if not text.strip():
        raise ValueError("Arabic overlay text must not be empty")
    if width <= 0 or height <= 0 or font_size <= 0 or max_text_width <= 0:
        raise ValueError("image dimensions, font size, and text width must be positive")
    if not Path(font_path).is_file():
        raise FileNotFoundError(f"font file does not exist: {font_path}")

    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError as exc:
        raise RuntimeError("Install Pillow from requirements.txt") from exc

    shaped_lines = [_shape_arabic(line) for line in text.splitlines() if line.strip()]
    font = ImageFont.truetype(font_path, font_size)
    probe = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(probe)

    # Wrap on whitespace while measuring the shaped RTL line.
    lines: list[str] = []
    for original, shaped in zip(
        [line for line in text.splitlines() if line.strip()], shaped_lines
    ):
        words = original.split()
        current = ""
        for word in words:
            candidate = f"{current} {word}".strip()
            measured = _shape_arabic(candidate)
            if current and draw.textbbox((0, 0), measured, font=font)[2] > max_text_width:
                lines.append(_shape_arabic(current))
                current = word
            else:
                current = candidate
        if current:
            lines.append(_shape_arabic(current))

    boxes = [draw.textbbox((0, 0), line, font=font) for line in lines]
    line_heights = [bottom - top for _, top, _, bottom in boxes]
    total_height = sum(line_heights) + line_spacing * max(0, len(lines) - 1)
    if total_height > height:
        raise ValueError("Arabic text does not fit; reduce font_size or split the text")

    y = (height - total_height) // 2
    for line, (left, top, right, bottom), line_height in zip(lines, boxes, line_heights):
        line_width = right - left
        x = (width - line_width) // 2 - left
        draw.text((x, y - top), line, font=font, fill=fill, direction="rtl")
        y += line_height + line_spacing

    Path(output).parent.mkdir(parents=True, exist_ok=True)
    probe.save(output, format="PNG")


def main() -> None:
    parser = argparse.ArgumentParser(description="Render properly shaped Arabic text to a transparent PNG.")
    parser.add_argument("--text", required=True, help="Approved Arabic dua text")
    parser.add_argument("--font", required=True, help="Path to a licensed Arabic TTF/OTF font")
    parser.add_argument("--output", required=True)
    parser.add_argument("--font-size", type=int, default=76)
    args = parser.parse_args()
    create_overlay(args.text, args.font, args.output, font_size=args.font_size)


if __name__ == "__main__":
    main()
