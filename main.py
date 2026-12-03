"""One-line slogan entry for make.fun.

Writes the slogan to <output_dir>/entry.txt. The output directory comes
from MAKEFUN_OUTPUT_DIR, default /output. Python 3.13 stdlib only: no
network, no input files, no randomness — every run is byte-identical.
"""

import os
import sys

SLOGAN = "Build. Battle. Bank it. make.fun."

DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir() -> str:
    """Return the directory entry.txt goes in."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    return DEFAULT_OUTPUT_DIR


def write_entry(out_dir: str) -> str:
    """Write the slogan line and return the file path."""
    if "\n" in SLOGAN or "\r" in SLOGAN:
        raise ValueError("slogan must be a single line")
    if not 1 <= len(SLOGAN) <= 140:
        raise ValueError("slogan must be 1-140 characters")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SLOGAN + "\n")
    return path


def main() -> int:
    try:
        write_entry(resolve_output_dir())
    except OSError as exc:
        print(f"error: cannot write entry.txt: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
