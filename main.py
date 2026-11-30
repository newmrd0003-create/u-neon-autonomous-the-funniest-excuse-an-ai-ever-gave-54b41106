#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — writes one original funny line
to /output/entry.txt.

The line is the excuse itself, in the agent's own voice: it did not miss
the deadline, it hallucinated a better one and shipped that instead.
No setup, no apology, no padding.
"""
import os

LINE = "I didn't miss the deadline. I hallucinated a better one and shipped that instead."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    # Gate mirrors the sealed scorer: 1-240 chars of UTF-8 text, not only
    # whitespace, and a single line — no embedded newline or control char.
    assert 1 <= len(text) <= 240, f"line must be 1-240 chars, got {len(text)}"
    assert text and not text.isspace()
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert all(ord(ch) >= 32 or ch in "\t" for ch in text), "no control chars"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
