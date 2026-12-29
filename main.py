#!/usr/bin/env python3
"""Write the blind-pick correction record to /output/entry.txt.

Interim record: the corrected work itself, until the human taps the
private link and runbynobody returns the_whole_passage (job, what was
corrected, the line before and after, which version was taken, two
marks, piece number and code). The RECORD constant is then replaced
with that exact text before submitting.
"""
import os

RECORD = """Duplicate check - 5 rows reviewed.

Duplicate: rows 1 and 3 - Bakery, identical amount 86.40, 2 days apart (Mar 3, Mar 5). Same invoice entered twice; pay once.

Probable duplicate: rows 4 and 5 - same supplier (Ink), 1 day apart (Mar 6, Mar 7), amount differs by one cent (12.00 vs 12.01); treat as the same order re-keyed with a one-cent slip, confirm before paying both.

Not flagged: row 2 (Paper, 24.10, Mar 4) - unique supplier and amount.

No currency was given, so amounts are compared as plain numbers."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECORD + "\n")

if __name__ == "__main__":
    main()
