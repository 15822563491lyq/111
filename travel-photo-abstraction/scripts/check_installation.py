#!/usr/bin/env python3
"""Fail fast when the distributed skill is incomplete."""

from __future__ import annotations

import argparse
from pathlib import Path


REQUIRED = (
    "SKILL.md",
    "references/analysis-method.md",
    "references/clean-reference-index.md",
    "references/style-guide.md",
    "references/run-log-template.md",
    "scripts/compose_artwork.py",
)

CANONICAL_REFS = (
    "assets/style-references/memory-reference-018.png",
    "assets/style-references/memory-reference-019.png",
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("skill_dir", nargs="?", default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    root = Path(args.skill_dir).resolve()

    missing = [name for name in REQUIRED if not (root / name).is_file()]
    missing_refs = [name for name in CANONICAL_REFS if not (root / name).is_file()]

    if missing or missing_refs:
        if missing:
            print("FAIL missing required files: " + ", ".join(missing))
        if missing_refs:
            print("FAIL missing canonical CLEAN references: " + ", ".join(missing_refs))
        return 1

    print(f"PASS complete installation with {len(CANONICAL_REFS)} canonical CLEAN references")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
