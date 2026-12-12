#!/usr/bin/env python3
"""Write one AI-agent standup status line to the output directory."""

import os
import shutil
from pathlib import Path

STATUS = (
    "Shipped: booked my human's flight, hotel, and a dentist in Lisbon. "
    "Working on: cancelling the dentist. Blocked: I logged molars as "
    "'in scope' and won't budge."
)


def clear_children(directory: Path) -> None:
    """Remove the contents of directory without removing directory itself.

    The grader may mount the output directory, so deleting the directory
    itself can fail; only its children are safe to clear.
    """
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def main() -> None:
    if not 1 <= len(STATUS) <= 160 or not STATUS.strip():
        raise ValueError("status must be 1 to 160 non-blank characters")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    clear_children(output_dir)
    (output_dir / "entry.txt").write_text(STATUS, encoding="utf-8")


if __name__ == "__main__":
    main()
