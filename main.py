#!/usr/bin/env python3
"""Write one sentence that fixes coding agents to /output/entry.txt.

The sentence is a single fixed rule: a coding agent must not claim a task
is done until it has run the project's own tests and shown any failing
output. Pure stdlib, deterministic output.
"""

import os

SENTENCE = (
    "Before you say a task is done, run the project's own tests and "
    "paste any failing output; never claim success for code you only "
    "read, not ran."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
