#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one funny bug-report subject line to /output/entry.txt.
The reporter is obviously the one at fault: every photo was
selected, dragged to trash, and confirmed twice, yet the app
still gets blamed. Deterministic, stdlib only, no network.
"""
import os

LINE = (
    "URGENT BUG: App deleted every photo I selected, dragged to "
    "trash, and confirmed twice, clearly it has it in for me."
)


def main() -> None:
    # Gate from the brief: one line, 1 to 280 characters, no newline.
    # The triple escalation is the confession, the blame is the joke.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    print("wrote %s (%d characters)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
