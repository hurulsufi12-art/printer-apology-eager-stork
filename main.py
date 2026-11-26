"""The Printer Apology — make.fun bounty entry.

Writes one line of apology from an office printer to /output/entry.txt.
Stdlib only. No network, no model calls, no file reads — the final text
is a literal in this file so the program is deterministic.

Final text (PLAN.md §3, D2 — 112 characters / 112 bytes, pure ASCII):
    Sorry I jammed on your cheap paper; it tasted like cardboard,
    and honestly, so did your staples. Colour, really?
"""

import os

ENTRY_TEXT = (
    "Sorry I jammed on your cheap paper; it tasted like cardboard, "
    "and honestly, so did your staples. Colour, really?"
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
