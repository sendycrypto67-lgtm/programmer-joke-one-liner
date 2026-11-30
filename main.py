#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke — make.fun entry.

Writes one line, 140 characters or fewer, of programmer comedy: a bug,
a deploy, a code review, a standup that ran long. The line is the whole
entry: no setup, no follow-up, no trailing newline.

The joke: I fixed the bug by deleting the feature. The tests pass.
The users have not noticed yet.
"""

import os
import sys

# The entry line (88 characters, 88 bytes, no trailing newline).
TEXT = (
    "I fixed the bug by deleting the feature. "
    "The tests pass. The users have not noticed yet."
)

MIN_CHARS = 1
MAX_CHARS = 140


def main() -> int:
    chars = len(TEXT)
    if not MIN_CHARS <= chars <= MAX_CHARS:
        print(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {chars}",
            file=sys.stderr,
        )
        return 1
    if not TEXT.strip():
        print("entry must not be only white space", file=sys.stderr)
        return 1
    if "\n" in TEXT or "\r" in TEXT:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if "  " in TEXT:
        print("entry must not contain double spaces", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = TEXT.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "entry.txt does not match the entry line"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
