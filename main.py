#!/usr/bin/env python3
"""The Friday Ship Lie-Off.

Writes one line, 140 characters or fewer: the most convincing lie a
developer tells themselves right before shipping on a Friday. The lie
here is temporal buck-passing with a straight face: the weekend is a
firewall, and Monday-me is a whole different person who can deal with
whatever breaks. No hedging, no throat clearing.
"""

import os
from pathlib import Path

ENTRY = (
    "Ship it Friday \u2014 if it breaks over the weekend, that's "
    "Monday-me's problem, and Monday-me is a whole different person."
)


def build_entry() -> str:
    text = ENTRY
    # Second-pass guard: exactly one sentence — no sentence-ending
    # punctuation may appear anywhere except the final character, so a
    # stray second sentence can never slip into the artifact.
    body = text.rstrip()
    if any(p in body[:-1] for p in (". ", "! ", "? ")):
        raise ValueError("entry must be exactly one sentence")
    return text


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) < 1 or len(text) > 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(text)}")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if "Friday" not in text:
        raise ValueError("entry must be about a Friday ship")


def main() -> None:
    text = build_entry()
    validate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
