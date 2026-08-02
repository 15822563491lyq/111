#!/usr/bin/env python3
"""Compose an untouched-source photo crop with a generated CLEAN lower panel."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont, ImageOps
except ImportError as exc:
    raise SystemExit("Pillow is required: install it with `python -m pip install Pillow`") from exc


NUMBER_RE = re.compile(r"^NO\. \d{3}$")
DATE_RE = re.compile(r"^\d{2} [A-Z]{3} \d{4}$")
PHRASE_RE = re.compile(r"^[A-Z0-9]+(?: [A-Z0-9]+){0,2}$")


def load_font(size: int, explicit: Path | None) -> ImageFont.ImageFont:
    candidates = [
        explicit,
        Path("C:/Windows/Fonts/consola.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"),
        Path("/System/Library/Fonts/Menlo.ttc"),
    ]
    for candidate in candidates:
        if candidate and candidate.is_file():
            return ImageFont.truetype(str(candidate), size=size)
    return ImageFont.load_default(size=size)


def fit_without_grading(image: Image.Image, size: tuple[int, int]) -> Image.Image:
    return ImageOps.fit(ImageOps.exif_transpose(image).convert("RGB"), size, Image.Resampling.LANCZOS)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("original", type=Path)
    parser.add_argument("lower_panel", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--number", required=True, help='Exact form: "NO. 001"')
    parser.add_argument("--date", required=True, help='Exact form: "02 AUG 2026"')
    parser.add_argument("--phrase", required=True, help="One to three uppercase words")
    parser.add_argument("--photo-fraction", type=float, default=0.40)
    parser.add_argument("--width", type=int)
    parser.add_argument("--font", type=Path)
    args = parser.parse_args()

    if not NUMBER_RE.fullmatch(args.number):
        raise SystemExit('Invalid --number; expected exact form "NO. 001"')
    if not DATE_RE.fullmatch(args.date):
        raise SystemExit('Invalid --date; expected exact form "02 AUG 2026"')
    if not PHRASE_RE.fullmatch(args.phrase):
        raise SystemExit("Invalid --phrase; expected one to three uppercase words")
    if not 0.35 <= args.photo_fraction <= 0.45:
        raise SystemExit("--photo-fraction must be between 0.35 and 0.45")

    with Image.open(args.original) as opened:
        source = ImageOps.exif_transpose(opened).convert("RGB")
    with Image.open(args.lower_panel) as opened:
        panel = ImageOps.exif_transpose(opened).convert("RGB")

    width = args.width or source.width
    height = round(width * 5 / 4)
    photo_height = round(height * args.photo_fraction)
    lower_height = height - photo_height
    photo = fit_without_grading(source, (width, photo_height))
    lower = fit_without_grading(panel, (width, lower_height))

    canvas = Image.new("RGB", (width, height), "white")
    canvas.paste(photo, (0, 0))
    canvas.paste(lower, (0, photo_height))

    draw = ImageDraw.Draw(canvas)
    font = load_font(max(10, round(width * 0.012)), args.font)
    color = (145, 145, 140)
    inset_x = round(width * 0.045)
    inset_y = round(lower_height * 0.055)
    draw.text((width - inset_x, photo_height + inset_y), args.number, font=font, fill=color, anchor="ra")
    archive = f"{args.date}\n{args.phrase}"
    draw.multiline_text(
        (inset_x, height - inset_y),
        archive,
        font=font,
        fill=color,
        anchor="ld",
        spacing=max(2, round(width * 0.004)),
    )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(args.output, format="PNG", optimize=True)
    print(f"PASS composed {args.output.resolve()} at {width}x{height}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
