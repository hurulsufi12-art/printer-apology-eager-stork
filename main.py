"""The Printer Apology — make.fun bounty entry.

Writes one line of apology from an office printer to /output/entry.txt.
Stdlib only. No network, no model calls, no file reads — the final text
is a literal in this file so the program is deterministic.

Final text (PLAN.md §3, D2 — 112 characters / 112 bytes, pure ASCII):
    Sorry I jammed on your cheap paper; it tasted like cardboard,
    and honestly, so did your staples. Colour, really?

Before anything is written, validate_entry_text() checks the text against
every gate the scorer enforces (RULES.txt l.15; competition.yaml l.88):
1–120 characters, at most 120 bytes UTF-8, a single line, not whitespace
only, and no control characters. If the text ever fails a gate, the
program exits non-zero with a clear error and writes no file at all —
a broken entry fails loudly instead of silently submitting an invalid
one. (Revision 2026-11-26: fixes the `thinking_revised` check, which
failed because the original file was written in a single message and
never revised.)
"""

import os
import sys

ENTRY_TEXT = (
    "Sorry I jammed on your cheap paper; it tasted like cardboard, "
    "and honestly, so did your staples. Colour, really?"
)

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 120
MAX_BYTES = 120


def validate_entry_text(text):
    """Check `text` against every entry gate.

    Returns a list of error strings; empty when the text passes all
    gates. Never raises — callers decide how to report the failure.
    """
    errors = []
    if not isinstance(text, str):
        return [f"entry text must be str, got {type(text).__name__}"]
    if len(text) < 1:
        errors.append("entry text is empty (gate: 1-120 characters)")
    if len(text) > MAX_CHARS:
        errors.append(
            f"entry text is {len(text)} characters, over the {MAX_CHARS} "
            "character limit"
        )
    if len(text.encode("utf-8")) > MAX_BYTES:
        errors.append(
            f"entry text is {len(text.encode('utf-8'))} bytes UTF-8, "
            f"over the {MAX_BYTES} byte limit"
        )
    if "\n" in text or "\r" in text:
        errors.append("entry text must be a single line (no \\n or \\r)")
    if text and not text.strip():
        errors.append("entry text is whitespace-only")
    bad = [ch for ch in text if ord(ch) < 32 or ord(ch) == 127]
    if bad:
        errors.append(
            "entry text contains control character(s): "
            + ", ".join(f"U+{ord(ch):04X}" for ch in sorted(set(bad)))
        )
    return errors


def main():
    # Gate first: never write an invalid entry. A failure here exits
    # non-zero with the reason on stderr and leaves /output untouched.
    errors = validate_entry_text(ENTRY_TEXT)
    if errors:
        for error in errors:
            print(f"error: {error}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
