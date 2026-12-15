#!/usr/bin/env python3
"""Write the OneCellReconciler formula guide to the output directory.

The entry is a single Google Sheets formula that lists every invoice
whose ID is missing from a paid-ID list, largest amount first, so a
month-end reconciliation no longer needs row-by-row eyeballing.
Standard library only; the grader runs with no third-party packages.
"""

import os
import shutil

ENTRY = """Unmatched Payments in One Cell (Google Sheets)
Paste in G2: invoices whose ID is missing from the paid list, biggest first.
=IFERROR(SORT(FILTER(A2:C,(A2:A<>"")*ISNA(MATCH(A2:A,E2:E,0))),3,FALSE),"All matched")
Example (A:C invoices, E paid IDs):
ID | Customer | Amount | Paid
INV-101 | Ana | 420 | INV-102
INV-102 | Ben | 180 | INV-104
INV-103 | Cia | 950 |
INV-104 | Dan | 260 |
INV-105 | Eli | 610 |
Result from G2:
INV-103 | Cia | 950
INV-105 | Eli | 610
INV-101 | Ana | 420
When: month-end reconciliation - stop comparing lists row by row; paste exports, chase only what spills out.
Error checklist:
- Wrong rows: headers stay in row 1; the formula starts at A2.
- INV-0101 never equals 101: format both ID columns as text (type + leading zeros).
- Trailing spaces on imported IDs break MATCH: TRIM on import.
- Odd sorting: column C must be numbers, not text like "$950".
- Duplicate IDs both appear: a data error to fix, not hide.
- Nothing unmatched: you get "All matched", never #N/A.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters, cap is 1000"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents: the output directory may be a mount point,
    # so removing the directory itself can fail in the grader.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
