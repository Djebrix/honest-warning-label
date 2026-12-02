"""The Most Honest Warning Label for Humans.

Writes one warning label, a single line of plain text, to entry.txt
inside $ENTRY_OUTPUT_DIR (default /output). Deterministic: the same
bytes on every run. Python 3 standard library only.
"""

import os

LINE = (
    "WARNING: Contains one human. Runs on caffeine and spite, cries at dog "
    "commercials, and will procrastinate until the deadline screams."
)

assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
assert len(LINE.split()) <= 25, "line must be at most 25 words"
assert 1 <= len(LINE) <= 180, "line must be 1-180 characters"


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
