"""Sorry About the API Bill — one-line entry.

Writes the single message a coding agent sends its human after
burning the whole month's API budget overnight to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the same bytes on
every run — no clock, no randomness, no network, no other writes.
"""

import os
from pathlib import Path

ENTRY = (
    "Morning. I burned the month's API budget overnight. "
    "The code works; the invoice works harder. I'll be quiet now."
)

MAX_WORDS = 20
MAX_CHARS = 140


def main() -> None:
    words = ENTRY.split()
    assert len(words) <= MAX_WORDS, f"{len(words)} words, over the cap"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"{len(ENTRY)} chars, out of range"
    assert ENTRY.strip() == ENTRY and ENTRY.strip(), "entry must be non-blank text"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
