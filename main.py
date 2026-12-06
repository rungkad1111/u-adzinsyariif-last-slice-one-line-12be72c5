#!/usr/bin/env python3
"""make.fun entry: Last Slice, One Line.

Writes the final one-liner, spoken by the last slice of pizza left in
the box, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Pure Python 3 standard library, no network, fully deterministic: every
run writes the exact same bytes. The line is 120 characters, inside the
competition's 1-140 character gate, and the runtime check enforces it.
"""

import os
import sys

ENTRY = (
    "The lid came down at 2 a.m., the fridge light went out, "
    "and I realised I was not dinner. I was the leftovers' leftovers."
)

MIN_LEN = 1
MAX_LEN = 140


def main() -> int:
    line = ENTRY.strip()
    length = len(line)
    if not MIN_LEN <= length <= MAX_LEN:
        print(
            f"entry is {length} characters, outside the "
            f"{MIN_LEN}-{MAX_LEN} gate",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    print(f"wrote {length} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
