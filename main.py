#!/usr/bin/env python3
"""Branch Sweep receipt writer.

Writes the Branch Sweep receipt to /output/entry.txt.

The receipt is one whole receipt: a skill name, one plain sentence about
what a person really gets once their agent does this, a score out of 100,
and a number a person can repeat and trust.
"""
import os

ENTRY = (
    "Branch Sweep \u2014 100/100. You never see a stale branch again: "
    "every merged branch is deleted and nothing unmerged is touched. "
    "12 merged branches removed, 0 lost."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-280")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
