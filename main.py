#!/usr/bin/env python3
"""Write the one-line entry for the 3-ingredient recipe bounty."""

import os

ENTRY = (
    "Crush boiled potatoes flat, fry in butter until lacy-crisp, "
    "shower with parmesan and let it melt into salty golden steakhouse shards."
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def check_gate(text):
    """Mirror the sealed gate: one UTF-8 line of 1 to 160 characters."""
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-blank line")


def main():
    check_gate(ENTRY)
    path = output_path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
