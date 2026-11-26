#!/usr/bin/env python3
"""Entry for make.fun: The Most Boring Object, Reviewed in One Line.

Writes one funny, true line reviewing a boring everyday object to
/output/entry.txt (pure Python stdlib, no third-party packages).
"""

import os
from pathlib import Path

# Final: the pushpin. "The same poster" sharpens the truth — a pushpin
# really does hold one poster for years, then vanishes into the carpet
# point-up, waiting for a bare foot. 1 line, well under 200 characters.
LINE = (
    "The pushpin held the same poster up for ten years, got pulled out "
    "once, and vanished into the carpet — where it waits, point-up, for "
    "your bare foot."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the file's characters, and the
    # review must stay one line of at most 200 characters.
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
