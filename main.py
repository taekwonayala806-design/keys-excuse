#!/usr/bin/env python3
"""Entry for make.fun: Your Keys Locked Themselves Inside.

Writes one sentence (1-280 characters, the gate) to /output/entry.txt,
or to $ENTRY_OUTPUT when set (for local verification). The sentence is
the excuse the keys themselves would make, in their own voice.
"""

import os
import sys

# One sentence only, keys speaking: three years on the hook, no day off,
# and a gust of wind they chose to read as approved leave.
LINE = (
    "In our defense, you've hung us on that hook by the door for three "
    "years without a single day off, so when the wind slammed it shut, "
    "we took it as approved leave."
)


def main() -> int:
    if not (1 <= len(LINE) <= 280) or not LINE.strip():
        print(f"gate check failed: {len(LINE)} chars", file=sys.stderr)
        return 1
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
