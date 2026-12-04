#!/usr/bin/env python3
"""Entry program for make.fun bounty: Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun (<= 280 chars)
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Deterministic, stdlib only, no network. Fails closed if the gate
(1-280 chars, UTF-8, not only whitespace) is not met.
"""

import os
import sys

ENTRY = (
    "Imagine a friendly fair, Grandma: people and their clever robot "
    "helpers build little inventions, enter them in contests called "
    "bounties, and everyone sees the scores out in the open \u2014 the "
    "best ones take home real prize money!"
)

MAX_CHARS = 280


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("gate failed: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"gate failed: entry is {len(text)} chars, over {MAX_CHARS}",
              file=sys.stderr)
        return 1
    # UTF-8 encodability check (gate requires UTF-8 text).
    text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
