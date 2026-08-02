#!/usr/bin/env python3
"""Compose a full-frame source photo with a generated CLEAN lower panel."""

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


def resize_full_frame(image: Image.Image, width: int) -> Image.Image:
    image = ImageOps.exif_transpose(image).convert("RGB")
    height = round(image.height * width / image.width)
    return image.resize((width, height), Image.Resampling.LANCZOS)


def fit_lower_panel(image: Image.Image, size: tuple[int, int]) -> Image.Image:
    return ImageOps.fit(ImageOps.exif_transpose(image).convert("RGB"), size, Image.Resampling.LANCZOS)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("original", type=Path)
    parser.add_argument("lower_panel", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--number", required=True, help='Exact form: "NO. 001"')
    parser.add_argument("--date", required=True, help='Exact form: "02 AUG 2026"')
    parser.add_argument("--phrase", required=True, help="One to three uppercase words")
    parser.add_argument("--lower-ratio", type=float, default=1.25, help="Abstract-panel dimension divided by corresponding photo dimension")
    parser.add_argument("--width", type=int)
    parser.add_argument("--layout", choices=("auto", "horizontal", "vertical"), default="auto")
    parser.add_argument("--font", type=Path)
    args = parser.parse_args()

    if not NUMBER_RE.fullmatch(args.number):
        raise SystemExit('Invalid --number; expected exact form "NO. 001"')
    if not DATE_RE.fullmatch(args.date):
        raise SystemExit('Invalid --date; expected exact form "02 AUG 2026"')
    if not PHRASE_RE.fullmatch(args.phrase):
        raise SystemExit("Invalid --phrase; expected one to three uppercase words")
    if not 1.10 <= args.lower_ratio <= 1.60:
        raise SystemExit("--lower-ratio must be between 1.10 and 1.60")

    with Image.open(args.original) as opened:
        source = ImageOps.exif_transpose(opened).convert("RGB")
    with Image.open(args.lower_panel) as opened:
        panel = ImageOps.exif_transpose(opened).convert("RGB")

    layout = args.layout
    if layout == "auto":
        layout = "vertical" if source.height / source.width >= 1.15 else "horizontal"

    if layout == "horizontal":
        width = args.width or source.width
        photo = resize_full_frame(source, width)
        photo_height = photo.height
        lower_height = round(photo_height * args.lower_ratio)
        height = photo_height + lower_height
        lower = fit_lower_panel(panel, (width, lower_height))
        canvas = Image.new("RGB", (width, height), "white")
        canvas.paste(photo, (0, 0))
        canvas.paste(lower, (0, photo_height))
        lower_origin = (0, photo_height)
        lower_size = (width, lower_height)
    else:
        photo = resize_full_frame(source, args.width or source.width)
        height = photo.height
        photo_width = photo.width
        lower_width = round(photo_width * args.lower_ratio)
        width = photo_width + lower_width
        lower = fit_lower_panel(panel, (lower_width, height))
        canvas = Image.new("RGB", (width, height), "white")
        canvas.paste(photo, (0, 0))
        canvas.paste(lower, (photo_width, 0))
        lower_origin = (photo_width, 0)
        lower_size = (lower_width, height)

    draw = ImageDraw.Draw(canvas)
    base = min(width, height)
    font = load_font(max(10, round(base * 0.012)), args.font)
    color = (145, 145, 140)
    lower_x, lower_y = lower_origin
    lower_width, lower_height = lower_size
    inset_x = round(lower_width * 0.045)
    inset_y = round(lower_height * 0.055)
    draw.text((lower_x + lower_width - inset_x, lower_y + inset_y), args.number, font=font, fill=color, anchor="ra")
    archive = f"{args.date}\n{args.phrase}"
    draw.multiline_text(
        (lower_x + inset_x, lower_y + lower_height - inset_y),
        archive,
        font=font,
        fill=color,
        anchor="ld",
        spacing=max(2, round(width * 0.004)),
    )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(args.output, format="PNG", optimize=True)
    print(f"PASS composed {args.output.resolve()} at {width}x{height} layout={layout}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
