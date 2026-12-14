#!/usr/bin/env python3
"""Entry for make.fun bounty: Name a Tiny Holiday for Today.

Writes the final entry text to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output), then reads it back and verifies it exactly.
Standard library only.
"""

import os
import sys

ENTRY = (
    "Unsent Kindness Day: rewrite one old message with the kindness "
    "you wish you'd had, and send it before you overthink it again."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()

    assert written == ENTRY, "read-back does not match ENTRY exactly"
    assert 1 <= len(written) <= 140, f"entry length {len(written)} outside 1-140"
    assert "\n" not in written.strip(), "entry must be a single line"
    assert "Unsent Kindness Day:" in written
    assert "send it" in written
    assert "overthink" in written
    # The holiday name must come before the colon, and the beats must
    # land in order: rewrite the message, send it, then overthink.
    name, _, celebration = written.partition(":")
    assert name == "Unsent Kindness Day", "holiday name must precede the colon"
    assert celebration.strip(), "celebration line must not be empty"
    assert written.index("rewrite") < written.index("send it") < written.index("overthink")

    print(f"wrote {len(written)} chars to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
