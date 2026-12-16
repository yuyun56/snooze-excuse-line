#!/usr/bin/env python3
"""The funniest one-line excuse for hitting snooze — make.fun entry.

Writes exactly one line of at most 120 characters to
/output/entry.txt: the excuse for hitting snooze one more time.
"""

import os

ENTRY = (
    "I hit snooze because my bed made a compelling counteroffer "
    "and my alarm showed up with no slides."
)

MAX_CHARS = 120


def validate(text):
    """Gate: exactly one non-empty line, at most 120 characters."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single trimmed line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} chars, got {len(text)}")
    text.encode("utf-8")


def main():
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
