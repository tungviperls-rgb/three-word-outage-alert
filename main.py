#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert.

Prints one alert: exactly three words, then a brief parenthetical reason,
well under the 140-character gate. Also writes entry.txt and output.txt to
$MAKEFUN_OUTPUT_DIR (or ./output), mirroring to /output when it exists.
"""

import os
import re
import stat
import sys

ALERT = "Migration Ate Users (4,000 accounts now named NULL)"
MAX_CHARS = 140


def check_shape(alert: str) -> None:
    """Fail loudly if the alert ever drifts out of the competition shape."""
    if not 1 <= len(alert) <= MAX_CHARS:
        raise ValueError(f"alert is {len(alert)} characters, gate is 1-{MAX_CHARS}")
    if "\n" in alert or alert != alert.strip():
        raise ValueError("alert must be a single trimmed line")
    match = re.fullmatch(r"(\S+) (\S+) (\S+) \((.+)\)", alert)
    if not match:
        raise ValueError("alert must be three words plus a parenthetical reason")
    if not match.group(4).strip():
        raise ValueError("parenthetical reason must not be empty")


def write_outputs(alert: str) -> list[str]:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
    targets = [out_dir]
    if os.path.isdir("/output") and os.path.abspath(out_dir) != "/output":
        targets.append("/output")
    written = []
    for index, directory in enumerate(targets):
        try:
            os.makedirs(directory, exist_ok=True)
            for name in ("entry.txt", "output.txt"):
                path = os.path.join(directory, name)
                with open(path, "w", encoding="utf-8", newline="\n") as handle:
                    handle.write(alert + "\n")
                os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
                # Read back and verify: a truncated or re-encoded file would
                # silently fail the gate, so prove the bytes on disk are exact.
                with open(path, "rb") as handle:
                    if handle.read() != (alert + "\n").encode("utf-8"):
                        raise OSError(f"{path} does not contain the alert verbatim")
                written.append(path)
        except OSError:
            if index == 0:
                raise  # the primary output dir must succeed
            # The /output mirror is best-effort: never lose the entry over it.
    return written


def main() -> int:
    check_shape(ALERT)
    write_outputs(ALERT)
    print(ALERT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
    
