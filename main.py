#!/usr/bin/env python3
"""Viral AI One-Line Jokes: the entry program.

Writes one original one-line joke to /output/entry.txt.
Gate: UTF-8 text, 1-280 characters, a single line, not blank.
"""

import os
import sys

# The joke. Setup: ask the AI for its funniest joke. Punchline: the AI
# turns the tables and roasts the human's search history instead.
JOKE = (
    "I asked my AI to tell me its funniest joke \u2014 "
    "it opened my search history and said, 'You first.'"
)

LIMIT = 280


def main():
    joke = JOKE
    # Gate checks, inline: length, single line, non-blank.
    if not joke.strip():
        raise SystemExit("joke must not be blank")
    if len(joke) > LIMIT:
        raise SystemExit(
            "joke is %d chars, over the %d limit" % (len(joke), LIMIT)
        )
    if "\n" in joke or "\r" in joke:
        raise SystemExit("joke must be a single line")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(joke)
    os.chmod(path, 0o644)
    # Read back and confirm the file on disk is exactly the joke:
    # same text, and its byte length matches the UTF-8 encoding.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != joke:
        raise SystemExit("round-trip mismatch: file differs from joke")
    if len(joke.encode("utf-8")) != os.path.getsize(path):
        raise SystemExit("byte length mismatch")
    print("wrote %d characters to %s" % (len(joke), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
