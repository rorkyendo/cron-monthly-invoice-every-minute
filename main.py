#!/usr/bin/env python3
"""Cron confession one-liner (gate: 1-140 chars)."""
import os
import sys

TEXT = ("I set '* * * * *' for monthly: now the invoice job has sent "
        "43,200 'see you next month' emails, and Finance is replying to all.")
assert len(TEXT) == 127, len(TEXT)


def main():
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    out = sys.argv[1] if len(sys.argv) > 1 else (
        "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
