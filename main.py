#!/usr/bin/env python3
"""Pillow midnight text entry.

Writes a single short funny line -- the text message a pillow sends at
midnight to the person sleeping on it -- to ``/output/entry.txt`` as UTF-8.
The line must be at most 140 characters and end with a period.
"""

from pathlib import Path

LINE = (
    "Midnight update: you're snoring into my corner again, so I'm sending "
    "the dust mites a formal invitation to your face."
)
DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 140


def check_line(line: str) -> None:
    """Raise ValueError if *line* breaks the entry rules.

    Beyond the length and final-period rules, the line must be a single
    line with no surrounding whitespace, so the file content is exactly
    the text the pillow supposedly sent -- nothing padded, nothing split.
    """
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be one non-empty line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters; limit is {MAX_CHARS}")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")


def write_entry(destination: Path = DEFAULT_OUTPUT, line: str = LINE) -> Path:
    """Validate *line*, then write it (with a trailing newline) to *destination*."""
    check_line(line)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    return destination


def main() -> None:
    path = write_entry()
    print(f"{LINE} ({len(LINE)} characters -> {path})")


if __name__ == "__main__":
    main()
