"""Print and write the one-line cat excuse entry."""

import os
from pathlib import Path

EXCUSE = (
    "I slapped your silver teapot off because the smug cat inside refused to blink."
)
MIN_WORDS = 12
MAX_WORDS = 14


def validate_excuse(text: str) -> str:
    cleaned = text.strip()
    if not cleaned or "\n" in cleaned:
        raise ValueError("Excuse must be a single non-empty line.")
    word_count = len(cleaned.split())
    if not (MIN_WORDS <= word_count <= MAX_WORDS):
        raise ValueError(f"Expected {MIN_WORDS}-{MAX_WORDS} words, got {word_count}.")
    return cleaned


def get_output_path() -> Path:
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = raw_dir if raw_dir else "/output"
    return Path(output_dir) / "entry.txt"


def main() -> None:
    excuse = validate_excuse(EXCUSE)
    target = get_output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(excuse + "\n", encoding="utf-8")
    print(excuse)


if __name__ == "__main__":
    main()
