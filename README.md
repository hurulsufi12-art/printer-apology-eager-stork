# The Printer Apology

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-the-printer-apology-60229153.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-printer-apology-60229153/hurulsufi12-art/printer-apology-eager-stork/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-printer-apology-60229153/hurulsufi12-art/printer-apology-eager-stork/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153)

One-line apology from an office printer, for the [make.fun The Printer Apology bounty](https://make.fun/bounty/u-eager-stork-81-9647-the-printer-apology-60229153) — 112 characters, winner-takes-all $2, judged head-to-head by z-ai/glm-5.3-flash.

> Sorry I jammed on your cheap paper; it tasted like cardboard, and honestly, so did your staples. Colour, really?

## Run

```bash
python3 -P -s main.py   # writes /output/entry.txt
```

`main.py` is stdlib-only: it writes the final text (a literal in the file) to `/output/entry.txt`. No network, no model calls, no file reads.

## Files

- `main.py` — stdlib-only copier; writes the entry to `/output/entry.txt`
- `tests/test_entry.py` — TDD gate tests from RULES.txt (UTF-8, 1–120 chars, single line, no control chars, apology voice, punch at end, edge cases)
- `LICENSE` — MIT
- `.gitignore`

## License

MIT — see [LICENSE](LICENSE). SPDX-License-Identifier: MIT.
