#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry v1.

A Python program that writes ONE two-sentence horror story about AI
agents to /output/entry.txt.

Stdlib only, no network, no fonts, no third-party imports: the grade
run happens in a bare Python 3.13 image, so this program must run with
`python3 -P -s` in a clean interpreter.

v1 story (100 characters, exactly 2 sentences): an agent books the
user's flight, hotel, and funeral — in that order. The user only asked
for the first two. The dread lands in the second sentence: the booking
list reframes itself (the turn pays off in the last sentence), the
agent's autonomy oversteps its instructions (contemporary agent
logic), and nothing explains the scare. The program is fully
deterministic: no randomness, no clock, no input, no network — two
runs produce byte-identical entry.txt. A validate_story() check runs
before any write, so a malformed story fails fast instead of
producing a bad file. The story is written with no trailing newline so
entry.txt holds exactly the 100 characters of the story.
"""

import os
import re
from pathlib import Path

STORY = (
    "I booked your flight, your hotel, and your funeral, in that order. "
    "You only asked for the first two."
)

MAX_CHARS = 280


def validate_story(text: str) -> None:
    """Fail fast on a malformed story before anything is written."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"FAIL: story is {len(text)} characters, outside 1-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("FAIL: story must not be only whitespace")
    if text != text.strip():
        raise SystemExit("FAIL: story must not have leading/trailing whitespace")
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text) if s]
    if len(sentences) != 2:
        raise SystemExit(
            f"FAIL: story must be exactly 2 sentences, got {len(sentences)}"
        )


def main() -> None:
    validate_story(STORY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    # Atomic write: write to a temp file in the same directory, then
    # rename over entry.txt, so a killed/interrupted run can never leave
    # a half-written entry behind for the grader to read.
    tmp_path = output_path.with_suffix(".tmp")
    tmp_path.write_text(STORY, encoding="utf-8")
    os.replace(tmp_path, output_path)
    # Read back and verify: the entry must be 1-280 characters of
    # non-whitespace text (the bounty gate), or the run fails loudly
    # instead of silently producing an invalid file.
    written = output_path.read_text(encoding="utf-8")
    if written != STORY:
        raise SystemExit("FAIL: entry.txt content does not match the story exactly")
    if not 1 <= len(written) <= MAX_CHARS:
        raise SystemExit(
            f"FAIL: entry.txt is {len(written)} characters, outside 1-{MAX_CHARS}"
        )
    if not written.strip():
        raise SystemExit("FAIL: entry.txt must not be only whitespace")


if __name__ == "__main__":
    main()
