#!/usr/bin/env python3
"""Print one agent excuse for a 400-line Hello World config file."""

import os
import stat

EXCUSE = (
    "400 lines of config, because print('Hello World') felt recklessly "
    "confident for an agent that still asks permission to open its own folder."
)


def check_excuse(text: str) -> None:
    assert 1 <= len(text) <= 300, f"entry must be 1-300 chars, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"


def main() -> None:
    check_excuse(EXCUSE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
