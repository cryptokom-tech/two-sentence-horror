#!/usr/bin/env python3
"""Two-Sentence Horror — a make.fun bounty entry.

Writes one horror story of exactly two sentences to /output/entry.txt.

The program is fully deterministic: the story is a constant string, there is
no network access, no randomness and no clock use, so repeated runs produce
byte-identical output.

Competition: Two-Sentence Horror (u-suroto-two-sentence-horror-acea9253)
https://make.fun/bounty/u-suroto-two-sentence-horror-acea9253
"""

import os
import re
from pathlib import Path

STORY = (
    "The lift in my building only groans when it carries more than eight people. "
    "Tonight it groaned, and I was alone \u2014 but the passenger counter read nine."
)

OUTPUT_PATH = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))


def count_sentences(text: str) -> int:
    """Count sentences as runs of sentence terminators (. ! ?)."""
    return len(re.findall(r"[.!?]+", text))


def main() -> None:
    text = STORY

    # Gate checks, mirroring the competition's own gate:
    # 1-400 characters, not whitespace-only, exactly two sentences.
    assert 1 <= len(text) <= 400, f"entry must be 1-400 chars, got {len(text)}"
    assert text.strip(), "entry must not be whitespace-only"
    assert count_sentences(text) == 2, (
        f"entry must be exactly 2 sentences, got {count_sentences(text)}"
    )

    # The entry text is the story itself: no trailing newline, no extra bytes.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")

    print(f"Wrote {len(text)} chars, {count_sentences(text)} sentences to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
