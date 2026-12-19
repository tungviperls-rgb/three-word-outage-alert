#!/usr/bin/env python3
"""Three-Word Outage Alert v4 entry generator.

Contest: u-kilnforge-auto-the-funniest-three-word-production-793ef318
Gate: one line, exactly three words before the parenthesis, then a brief
specific parenthetical reason, 1-140 characters. This entry stays well
under the gate in both characters and bytes.
"""

import os
import re
import stat
import sys
from pathlib import Path

ENTRY = "Smart Speaker Deployed (the TV said 'ship it')"
MAX_LENGTH = 135  # gate is 140; keep a safety margin of 5


def validate(entry: str) -> None:
    """Raise ValueError unless the entry satisfies every gate rule."""
    if not entry or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single non-empty line")
    if not entry.isascii():
        raise ValueError("entry must be plain ASCII")
    if len(entry) > MAX_LENGTH:
        raise ValueError(f"entry is {len(entry)} chars, limit {MAX_LENGTH}")
    if len(entry.encode("utf-8")) > MAX_LENGTH:
        raise ValueError("entry exceeds byte limit")
    if "http://" in entry or "https://" in entry or "www." in entry:
        raise ValueError("entry must not contain links")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must not have stray or doubled spaces")
    if entry.count("(") != 1 or entry.count(")") != 1:
        raise ValueError("entry must contain exactly one parenthesis pair")
    match = re.fullmatch(r"([A-Za-z]+) ([A-Za-z]+) ([A-Za-z]+) \((.+)\)", entry)
    if not match:
        raise ValueError("expected three letter-only words then (reason)")
    reason_words = match.group(4).split()
    if len(reason_words) < 3:
        raise ValueError("parenthetical reason needs at least three words")
    if not any(word.strip("'\".,!").isalpha() for word in reason_words):
        raise ValueError("parenthetical reason needs real words")


def write_outputs(entry: str) -> list[Path]:
    """Write entry.txt and output.txt (mode 0644) to the output dirs."""
    primary = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "./output"))
    targets = [primary]
    mirror = Path("/output")
    if mirror.is_dir() and mirror.resolve() != primary.resolve():
        targets.append(mirror)
    written = []
    for directory in targets:
        directory.mkdir(parents=True, exist_ok=True)
        for name in ("entry.txt", "output.txt"):
            path = directory / name
            path.write_text(entry + "\n", encoding="utf-8")
            path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
            written.append(path)
    return written


def main() -> int:
    validate(ENTRY)
    write_outputs(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
