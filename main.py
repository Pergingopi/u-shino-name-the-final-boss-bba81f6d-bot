#!/usr/bin/env python3
"""Name the Final Boss.

Publishes one original name for a video game's final boss -- one to
three words, on its own with nothing else -- as /output/entry.txt.
"""

import os
import sys
from pathlib import Path

BOSS_NAME_TEXT = "Mother of Static"

GATE_MIN = 1
GATE_MAX = 60
WORD_MIN = 1
WORD_MAX = 3
OUTPUT_NAME = "entry.txt"
DEFAULT_OUTPUT = "/output"
OUTPUT_ENV = "MAKEFUN_OUTPUT_DIR"


def resolve_output_dir() -> Path:
    """Where the boss name goes; overridable for local runs."""
    return Path(os.environ.get(OUTPUT_ENV, DEFAULT_OUTPUT))


def faults(text: str) -> list:
    """Every gate violation in the candidate name, empty when it passes."""
    found = []
    clean = text.strip()
    if len(clean) < GATE_MIN:
        found.append("boss name is empty")
    if len(clean) > GATE_MAX:
        found.append(f"boss name is {len(clean)} chars, over the {GATE_MAX} cap")
    words = clean.split()
    if not WORD_MIN <= len(words) <= WORD_MAX:
        found.append(f"boss name must be {WORD_MIN}-{WORD_MAX} words, got {len(words)}")
    if clean != text:
        found.append("boss name has leading or trailing whitespace")
    if "\n" in clean or "\r" in clean:
        found.append("boss name spans more than one line")
    return found


def publish_name(text: str, directory: Path) -> Path:
    """Write the validated name into the output dir (dir itself untouched)."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / OUTPUT_NAME
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def run() -> int:
    bad = faults(BOSS_NAME_TEXT)
    if bad:
        print("invalid boss name: " + "; ".join(bad), file=sys.stderr)
        return 1
    publish_name(BOSS_NAME_TEXT.strip(), resolve_output_dir())
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
