#!/usr/bin/env python3
"""Machine-check objective layout properties of a generated artwork."""

from __future__ import annotations

import argparse
import json
import statistics
from pathlib import Path

try:
    from PIL import Image, ImageChops, ImageOps, ImageStat
except ImportError as exc:
    raise SystemExit("Pillow is required: install it with `python -m pip install Pillow`") from exc


def mean_rgb(image: Image.Image) -> tuple[float, float, float]:
    return tuple(ImageStat.Stat(image.convert("RGB")).mean)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("--original", type=Path)
    parser.add_argument("--photo-fraction", type=float, default=0.40)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    with Image.open(args.output) as opened:
        image = opened.convert("RGB")
    width, height = image.size
    ratio = width / height

    # The photo/lower-panel boundary must fall between 30% and 50% of the canvas.
    probe = image.resize((64, min(320, height)))
    row_means = []
    for y in range(probe.height):
        row_image = probe.crop((0, y, probe.width, y + 1))
        pixels = row_image.load()
        row = [pixels[x, 0] for x in range(row_image.width)]
        row_means.append(tuple(statistics.fmean(px[c] for px in row) for c in range(3)))
    lo, hi = int(probe.height * 0.30), int(probe.height * 0.50)
    split = max(
        range(lo, hi),
        key=lambda y: sum(abs(row_means[y][c] - row_means[y - 1][c]) for c in range(3)),
    )
    split_fraction = split / probe.height

    lower = image.crop((0, int(height * split_fraction), width, height))
    lower_mean = mean_rgb(lower)
    neutral_spread = max(lower_mean) - min(lower_mean)
    lower_brightness = statistics.fmean(lower_mean)
    aspect_ok = abs(ratio - 0.8) <= 0.04
    split_ok = 0.30 <= split_fraction <= 0.50
    neutral_ok = lower_brightness >= 205 and neutral_spread <= 25
    photo_match = None
    if args.original:
        photo_height = round(height * args.photo_fraction)
        with Image.open(args.original) as opened:
            expected = ImageOps.fit(
                ImageOps.exif_transpose(opened).convert("RGB"),
                (width, photo_height),
                Image.Resampling.LANCZOS,
            )
        actual = image.crop((0, 0, width, photo_height))
        photo_match = ImageChops.difference(actual, expected).getbbox() is None

    report = {
        "output": str(args.output.resolve()),
        "dimensions": [width, height],
        "aspect_ratio": round(ratio, 4),
        "estimated_photo_fraction": round(split_fraction, 4),
        "lower_panel_mean_rgb": [round(value, 1) for value in lower_mean],
        "checks": {
            "portrait_4x5": aspect_ok,
            "photo_fraction_30_to_50_percent": split_ok,
            "lower_panel_bright_and_neutral": neutral_ok,
        },
        "manual_checks_required": [
            "original photograph remains faithful",
            "motif maps to named source facts and uses 70-85% negative space",
            "compose_artwork.py added exact NO. 00X at upper-right",
            "compose_artwork.py added only the exact date and phrase elsewhere",
            "no new grain, haze, tonal drift, or invented content",
        ],
    }
    if photo_match is not None:
        report["checks"]["photo_matches_deterministic_original_crop"] = photo_match
    else:
        report["manual_checks_required"].append("rerun with --original for deterministic photo comparison")
    passed = all(report["checks"].values())
    report["machine_result"] = "PASS" if passed else "FAIL"
    print(json.dumps(report, ensure_ascii=False, indent=2) if args.json else report)
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
