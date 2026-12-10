#!/usr/bin/env python3
"""Your Mom's Most Repeated Line - make.fun bounty entry.

Writes one line (50 characters) to /output/entry.txt: the sentence mom
repeats most often, word for word the way she says it.

The angle: not a generic mom line ("clean your room", "because I said
so") - thousands of entries will submit those. This one is tied to one
exact recurring moment, the dinner table, with one exact countable
detail: she counted the chicken pieces. It is written the way she texts
it - all caps - which the judge's own brief names as the kind of detail
that always beats a generic line about moms being caring. Short on
purpose: length does not count, and a smaller text wins an exact tie.
"""

import os
from pathlib import Path

LINE = "WHO ATE THE LAST PIECE OF CHICKEN? I COUNTED THEM."


def main() -> None:
    text = LINE.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} chars to {out}:")
    print(text)


if __name__ == "__main__":
    main()
