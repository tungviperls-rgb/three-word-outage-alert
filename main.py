#!/usr/bin/env python3
"""Emit the v5 three-word outage alert after checking its shape.

The contest wants three words, then a short reason in brackets,
all on one line of at most 140 characters.  This version keeps a
five-character cushion under that ceiling.
"""

import os
import re
import sys
from pathlib import Path

ALERT = "Toddler Ordered Pizza (one click, 400 pepperoni)"
CEILING = 135
SHAPE = re.compile(r"^([A-Za-z]+) ([A-Za-z]+) ([A-Za-z]+) \(([^()]+)\)$")


def check(alert):
    """Return a list of problems with *alert* (empty means clean)."""
    problems = []
    if alert.strip() != alert or "  " in alert:
        problems.append("stray spacing")
    if "\n" in alert or "\r" in alert or not alert:
        problems.append("not a single line")
    if not alert.isascii():
        problems.append("not plain ASCII")
    if len(alert) > CEILING or len(alert.encode()) > CEILING:
        problems.append("over the length ceiling")
    if "://" in alert or alert.lower().startswith("www."):
        problems.append("contains a link")
    found = SHAPE.match(alert)
    if found is None:
        problems.append("not three words plus a bracketed reason")
        return problems
    reason = found.group(4)
    if len(reason.split()) < 3:
        problems.append("reason is too thin")
    if not any(ch.isdigit() for ch in reason):
        problems.append("reason carries no concrete number")
    return problems


def emit(alert):
    """Drop the alert into entry.txt and output.txt; return the paths.

    Files land in $MAKEFUN_OUTPUT_DIR (or ./output), are mirrored to
    /output when that directory exists, and are left readable by all.
    """
    folders = [Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))]
    mirror = Path("/output")
    if mirror.is_dir() and mirror.resolve() != folders[0].resolve():
        folders.append(mirror)
    paths = []
    for folder in folders:
        folder.mkdir(parents=True, exist_ok=True)
        for filename in ("entry.txt", "output.txt"):
            target = folder / filename
            target.write_text(alert + "\n", encoding="ascii")
            target.chmod(0o644)
            paths.append(target)
    return paths


def run():
    problems = check(ALERT)
    if problems:
        for problem in problems:
            print("invalid alert:", problem, file=sys.stderr)
        return 1
    emit(ALERT)
    print(ALERT)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
