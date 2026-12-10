#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh status update an AI agent would give at the daily
standup to /output/entry.txt (gate: 1-160 characters, UTF-8).
"""

import os

ENTRY = (
    "Shipped the API, working on rate limits, blocked by my own retry loop, "
    "which has retried 47 times and still believes the 48th will work."
)


def main():
    # Gate: the entry must be 1-160 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, gate is 1-160"
    out = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    # Read-back self-check: the file the grader reads must be exactly ENTRY.
    with open(out, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
