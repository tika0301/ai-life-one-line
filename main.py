#!/usr/bin/env python3
"""One-liner entry: real laughs from life with an AI assistant.

The joke: the assistant has quietly taken over naps and apologies, and
now even checks emotional availability before booking a meeting.
Gate is 140 characters; the line below is 115.
"""

from pathlib import Path

LINE = (
    "My AI assistant schedules my naps, drafts my apologies, and just "
    "asked if I'm emotionally available for a 3pm sync."
)
OUTPUT_PATH = Path("/output/entry.txt")


def emit() -> None:
    """Print the line and best-effort write it where the harness reads."""
    print(LINE)
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    emit()
