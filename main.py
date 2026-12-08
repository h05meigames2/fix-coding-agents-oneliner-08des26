#!/usr/bin/env python3
"""Write one sentence that fixes coding agents to /output/entry.txt.

The sentence is a single fixed rule: a coding agent must not claim a task
is done until it has run the project's own tests and shown any failing
output. Pure stdlib, deterministic output.
"""

import os
import sys
import tempfile

SENTENCE = (
    "Before you say a task is done, run the project's own tests and "
    "paste any failing output; never claim success for code you only "
    "read, not ran."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 200
FILE_MODE = 0o644


def main() -> int:
    length = len(SENTENCE)
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        print(
            f"error: sentence length {length} is outside the allowed "
            f"range {MIN_LENGTH}-{MAX_LENGTH} characters",
            file=sys.stderr,
        )
        return 1
    os.makedirs("/output", exist_ok=True)
    # Atomic write: temp file in the same directory, then rename into
    # place, so a failed run never leaves a partial entry.txt.
    fd, tmp_path = tempfile.mkstemp(
        dir="/output", prefix=".entry.txt.", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
        os.chmod(tmp_path, FILE_MODE)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(OUTPUT_PATH, FILE_MODE)
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
