#!/usr/bin/env python3
"""Print a three-word production outage alert with a parenthetical reason.

Version 2 entry for the make.fun contest "The Funniest Three-Word
Production Outage Alert". The entry is a single plain-text line of at
most 140 characters: exactly three words of alert, then a brief reason
in parentheses. It is written to entry.txt and output.txt inside
$MAKEFUN_OUTPUT_DIR (or ./output when that variable is unset), with
mode 0644, and printed to stdout.
"""

import os
import sys

ENTRY = "Alerts Never Fired (threshold was 101% errors)"
MAX_LENGTH = 140
SAFETY_MARGIN = 5
OUTPUT_FILENAMES = ("entry.txt", "output.txt")


def validate(entry):
    """Raise ValueError unless the entry matches the required form."""
    if not entry or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single non-empty line")
    if not entry.isascii():
        raise ValueError("entry must be plain ASCII text")
    limit = MAX_LENGTH - SAFETY_MARGIN
    if len(entry) > limit:
        raise ValueError(
            "entry exceeds %d characters (gate %d minus margin %d)"
            % (limit, MAX_LENGTH, SAFETY_MARGIN)
        )
    if len(entry.encode("utf-8")) > limit:
        raise ValueError(
            "entry exceeds %d bytes (gate %d minus margin %d)"
            % (limit, MAX_LENGTH, SAFETY_MARGIN)
        )
    if "http://" in entry or "https://" in entry or "www." in entry:
        raise ValueError("entry must not contain a link")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must not have leading, trailing, or double spaces")
    open_paren = entry.find(" (")
    if open_paren == -1 or not entry.endswith(")"):
        raise ValueError("entry must end with a parenthetical reason")
    alert = entry[:open_paren]
    reason = entry[open_paren + 2 : -1]
    words = alert.split()
    if len(words) != 3 or not all(word.isalpha() for word in words):
        raise ValueError("alert must be exactly three alphabetic words")
    if not reason.strip():
        raise ValueError("parenthetical reason must not be empty")
    if "(" in reason or ")" in reason:
        raise ValueError("reason must not contain nested parentheses")
    return entry


def output_dir():
    """Return $MAKEFUN_OUTPUT_DIR when set, else ./output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return configured if configured else os.path.join(os.getcwd(), "output")


def write_entry(entry, directory):
    """Write entry.txt and output.txt into directory, mode 0644."""
    os.makedirs(directory, exist_ok=True)
    written = []
    for filename in OUTPUT_FILENAMES:
        path = os.path.join(directory, filename)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(entry + "\n")
        os.chmod(path, 0o644)
        written.append(path)
    return written


def mirror_to_canonical(entry, primary_dir):
    """Best-effort mirror to /output, the harness path named in RULES.txt.

    The primary write (to $MAKEFUN_OUTPUT_DIR or ./output) has already
    succeeded; if /output exists as a different directory, copy the same
    two files there too so the entry is found whichever path the grader
    reads. A failure here never fails the run.
    """
    canonical = "/output"
    if os.path.abspath(primary_dir) == canonical:
        return
    if not os.path.isdir(canonical):
        return
    try:
        write_entry(entry, canonical)
    except OSError:
        pass


def main():
    entry = validate(ENTRY)
    primary_dir = output_dir()
    write_entry(entry, primary_dir)
    mirror_to_canonical(entry, primary_dir)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
