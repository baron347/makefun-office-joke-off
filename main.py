#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes exactly one original office-life joke, in a single sentence, to
``entry.txt`` inside the output directory.

Output directory resolution:
  1. ``$MAKEFUN_OUTPUT_DIR`` when set (the make.fun program/v1 harness),
  2. otherwise ``/output``.

Standard library only. No network, no randomness, no clock, no environment
dependence beyond the output directory: the same joke is written on every
run, byte for byte.
"""

import os

JOKE = (
    "I asked HR for a raise and they threw me a pizza party, so now I "
    "technically earn in pepperoni and my landlord refuses to accept "
    "that as rent."
)


def validate_entry(text: str) -> None:
    """Gate: 1-199 characters, exactly one sentence, no surrounding space."""
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if text.strip() != text or text.count(".") != 1:
        raise ValueError("entry must be a single sentence")


def main() -> None:
    validate_entry(JOKE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write exactly the joke, no trailing newline: the file content IS the
    # joke, so its character count is the joke's character count (142).
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
