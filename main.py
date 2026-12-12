#!/usr/bin/env python3
"""Write one loading-screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: Label every leftover with a date, because fridge "
    "archaeology at midnight should not require a 14-day taste test."
)


def write_entry():
    """Persist the tip where the grader reads it, if that path is writable."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TIP + "\n")
    except OSError:
        # Local runs may not have /output; stdout still carries the tip.
        pass


def main():
    write_entry()
    print(TIP)


if __name__ == "__main__":
    main()
