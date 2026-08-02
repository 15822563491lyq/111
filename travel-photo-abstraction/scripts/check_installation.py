#!/usr/bin/env python3
"""Fail fast when the distributed skill is incomplete."""

from __future__ import annotations

import argparse
from pathlib import Path


REQUIRED = (
    "SKILL.md",
    "references/analysis-method.md",
    "references/style-guide.md",
    "references/run-log-template.md",
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("skill_dir", nargs="?", default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    root = Path(args.skill_dir).resolve()

    missing = [name for name in REQUIRED if not (root / name).is_file()]
    refs = sorted((root / "assets" / "style-references").glob("memory-reference-*"))
    refs = [path for path in refs if path.is_file()]

    if missing or not refs:
        if missing:
            print("FAIL missing required files: " + ", ".join(missing))
        if not refs:
            print("FAIL bundled memory-reference-* library is missing or empty")
        return 1

    print(f"PASS complete installation with {len(refs)} bundled reference images")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
