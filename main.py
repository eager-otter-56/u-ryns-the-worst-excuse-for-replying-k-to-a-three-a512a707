#!/usr/bin/env python3
"""Entry for make.fun: The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes the one-line excuse to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
The excuse: a full, heartfelt reply existed — until its author spotted the word
'Dad' where the recipient's name should have been and burned the evidence.
"""
import os

TEXT = (
    "I read all three paragraphs twice and wrote a 212-word reply, heartfelt, "
    "point by point \u2014 then spotted 'Dad' where your name should be, torched "
    "the whole thing, and sent 'k' as my alibi."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280, f"entry must be 1-280 chars, got {len(TEXT)}"
    assert TEXT.strip() == TEXT and "\n" not in TEXT, "entry must be one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
