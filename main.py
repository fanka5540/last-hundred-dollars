#!/usr/bin/env python3
"""Emit the last-hundred-dollars contest entry.

The whole entry is one sentence. This program saves that
sentence to /output/entry.txt, with a trailing newline, so the
judge can read exactly what was entered.
"""

from pathlib import Path

ENTRY = "Fifty for a secondhand bike so I can stop paying the bus to be late, forty for groceries that aren't instant noodles, and ten kept in my shoe for the day everything goes wrong."


def run() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    run()
