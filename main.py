import os
import re
from pathlib import Path

STORY = (
    "All the way up, the lift groaned like it was carrying more than me. "
    "When the panel lit 9, impossible in our eight floors, something beside me whispered that we were home."
)


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if len(cleaned) > 200:
        raise ValueError("entry must be at most 200 characters")
    terminators = re.findall(r"[.!?]", cleaned)
    if len(terminators) != 2:
        raise ValueError("entry must contain exactly two sentences")
    parts = [part.strip() for part in re.split(r"[.!?]", cleaned) if part.strip()]
    if len(parts) != 2:
        raise ValueError("entry must contain exactly two sentences")
    if not cleaned.endswith((".", "!", "?")):
        raise ValueError("entry must end with sentence punctuation")
    return True


def main():
    validate(STORY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(STORY, encoding="utf-8")
    read_back = entry_path.read_text(encoding="utf-8")
    validate(read_back)
    if read_back != STORY:
        raise ValueError("read-back does not match the intended entry")


if __name__ == "__main__":
    main()
