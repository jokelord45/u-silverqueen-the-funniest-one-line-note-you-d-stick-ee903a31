"""Write one bathroom-mirror sticky note to /output/entry.txt.

The note is a single line, kept inside the 1-140 character gate.
It is written as UTF-8 with no trailing newline so the file content
is exactly the note itself.
"""

import os
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# Revision: the first draft explained the joke ("success story",
# "starts today") instead of landing it. Tightened to one visual
# gag -- a "before photo" that somehow already has main-character
# energy -- plus a bathroom-specific action (brush those teeth),
# so the warm twist arrives in the last four words.
NOTE = (
    "You look like a before photo with main-character energy — "
    "brush those teeth and let the after photo happen."
)


def main() -> None:
    assert 1 <= len(NOTE) <= 140, f"note length {len(NOTE)} outside 1-140 gate"
    os.makedirs(OUTPUT_PATH.parent, exist_ok=True)
    OUTPUT_PATH.write_text(NOTE, encoding="utf-8")


if __name__ == "__main__":
    main()
