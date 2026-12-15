#!/usr/bin/env python3
"""One Spreadsheet Formula That Saves an Hour — make.fun entry for
u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.

Writes the formula guide to /output/entry.txt and prints it to stdout.
Python 3 standard library only, deterministic, no network.

The guide centres on one Excel 365 cell that turns thousands of raw order
rows into a ranked per-customer totals report, replacing the monthly
pivot-table / copy-paste / re-sort cycle. The example result (Citra 200,
Ana 150, Budi 80) was verified by simulating FILTER/UNIQUE/MAP/SUMIF/SORT
over the sample rows; the text is 993 of the 1000 gate characters.
"""
import os
from pathlib import Path

ENTRY = """One cell turns 10,000 raw order rows into a ranked totals report (Excel 365). Customers in A, amounts in B; paste anywhere empty:

=LET(c,FILTER(A2:A10000,A2:A10000<>""),a,FILTER(B2:B10000,A2:A10000<>""),u,UNIQUE(c),SORT(HSTACK(u,MAP(u,LAMBDA(x,SUMIF(c,x,a)))),2,-1))

Example input (A | B): Ana|120, Budi|80, Ana|30, Citra|200
It spills: Citra|200, Ana|150, Budi|80 — every customer once, totals summed, biggest first, and it updates itself as new rows land.

When to use it: the monthly sales report you rebuild by pivot table, copy-paste and re-sorting; this replaces that hour, forever.

Error checklist:
- #SPILL! — cells below/right of the formula are not empty; clear them.
- A total looks short — some amounts are stored as text and SUMIF silently skips them; convert column B to numbers.
- #NAME? — old Excel without LET/MAP/LAMBDA; needs Microsoft 365.
- One customer appears twice — "Ana " vs "Ana": UNIQUE treats spelling/spacing variants as different people; clean column A first."""


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / "entry.txt"
        out.write_text(ENTRY, encoding="utf-8")
        out.chmod(0o644)
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
