#!/usr/bin/env python3
"""Write the one-line ramen recipe entry to /output/entry.txt."""

import os
import sys

ENTRY = "Simmer 400ml chicken-kombu-ginger broth 30 min, add 2 tbsp shoyu-mirin tare, 120g thin noodles boiled 90s, chashu, 6.5-min ajitama and scallions, and bloom black-garlic mayu in the empty bowl first."


def validate(entry: str) -> None:
    """Enforce the gate: 1-200 characters, exactly one sentence."""
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if not entry.endswith(".") or entry.count(".") != 2:
        # One sentence-ending period, plus the decimal point in "6.5-min".
        raise ValueError("entry must be one sentence ending with a period")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def main() -> int:
    validate(ENTRY)
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
