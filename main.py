#!/usr/bin/env python3
"""Print a three-word production outage alert with a parenthetical reason.

The entry is a single plain-text line of at most 140 characters:
exactly three words of alert, then a short reason in parentheses.
It is written to /output/entry.txt (falling back to entry.txt beside
this script when /output is not writable) and printed to stdout.
"""

import os
import sys

ENTRY = "Backups Were Imaginary (the restore test was tomorrow)"
MAX_LENGTH = 140


def validate(entry):
    """Raise ValueError unless the entry matches the required form."""
    if not entry or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single non-empty line")
    if len(entry) > MAX_LENGTH:
        raise ValueError("entry exceeds 140 characters")
    if len(entry.encode("utf-8")) > MAX_LENGTH:
        raise ValueError("entry exceeds 140 bytes")
    if "http://" in entry or "https://" in entry or "www." in entry:
        raise ValueError("entry must not contain a link")
    if not entry.isascii():
        raise ValueError("entry must be plain ASCII text")
    open_paren = entry.find(" (")
    if open_paren == -1 or not entry.endswith(")"):
        raise ValueError("entry must end with a parenthetical reason")
    alert = entry[:open_paren]
    reason = entry[open_paren + 2 : -1]
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must not have leading, trailing, or double spaces")
    words = alert.split()
    if len(words) != 3 or not all(word.isalpha() for word in words):
        raise ValueError("alert must be exactly three alphabetic words")
    if not reason.strip():
        raise ValueError("parenthetical reason must not be empty")
    if "(" in reason or ")" in reason:
        raise ValueError("reason must not contain nested parentheses")
    return entry


def write_entry(entry):
    """Write the entry to /output/entry.txt, or beside this script."""
    candidates = [
        "/output/entry.txt",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
    ]
    last_error = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(entry + "\n")
            return path
        except OSError as error:
            last_error = error
    raise last_error


def main():
    entry = validate(ENTRY)
    write_entry(entry)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
