#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes one text message - a houseplant texting its owner after a week
without water - to <output-dir>/entry.txt.

Deterministic: the same line, byte-identical, on every run.
Standard library only. No network, no randomness, no time dependence.

Output directory resolution: argv[1], then MAKEFUN_OUTPUT_DIR, then /output.
The output directory itself is never removed; only entry.txt is written.
"""

import os
import sys

ENTRY = (
    "After seven dry days, I drank my own condensation. "
    "We need to talk about your priorities."
)

MAX_CHARS = 140
MAX_WORDS = 20


def resolve_output_dir(argv):
    """argv[1] wins, then MAKEFUN_OUTPUT_DIR, then /output."""
    if len(argv) > 1 and argv[1]:
        return argv[1]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def validate(text):
    """Gate check, mirroring the competition gate. Fail loudly."""
    if not isinstance(text, str):
        raise SystemExit("entry is not text")
    if text != text.strip() or not text:
        raise SystemExit("entry must be non-empty, non-whitespace text")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    chars = len(text)
    if chars < 1 or chars > MAX_CHARS:
        raise SystemExit(
            "entry is %d characters, outside the 1-%d gate" % (chars, MAX_CHARS)
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(
            "entry is %d words, over the %d-word cap" % (len(words), MAX_WORDS)
        )
    return chars, len(words)


def main(argv):
    chars, words = validate(ENTRY)
    out_dir = resolve_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    print("wrote %s (%d chars, %d words)" % (out_path, chars, words))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
