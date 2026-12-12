#!/usr/bin/env python3
"""Write the honest restart-required popup entry.

The program is intentionally tiny and deterministic: no randomness, no
clock, no network — the same one line, byte for byte, on every run.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Restart required to update: we fixed three bugs, added nine, "
    "and moved the button you liked — your 47 open tabs are collateral damage."
)


def main() -> int:
    """Write ENTRY_TEXT deterministically and echo it to stdout."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Fixed UTF-8 bytes with exactly one trailing newline, every run.
    (output_dir / "entry.txt").write_bytes((ENTRY_TEXT + "\n").encode("utf-8"))
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
