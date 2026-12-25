# RowCheck · CSV preflight

## Clean a product CSV

Import a catalogue with SKU and Price columns. Keep extra columns, fix whitespace and currency formatting, and quarantine every duplicate before importing. Review store-specific headers separately.

Download [workbench.html](workbench.html) and open it in a current browser. Replace the example, review the results and use the export button or Print / PDF. Save project stores inputs in local JSON. Keep files private and reselect any media when reopening. No upload or server sync. The original demo remains available independently.


[Brief](BRIEF.md) · [Run log](BUILD-LOG.md) · [Checks](QA.md) · [Portfolio](UPWORK.md)

Use Python 3.12.16 and the standard library. From the repository root run

```sh
python rowcheck.py samples/good.csv
python rowcheck.py samples/broken.csv --report findings.csv
python rowcheck.py samples/alternate.csv --mapping samples/map.json
python test.py
```

The second command intentionally returns 1. Use a fresh report filename each time. Exit 0 means no detected issues, 1 means data issues and 2 means invocation, file or configuration error. Review the [sample report](evidence/brokenFalse.csv) alongside the [source](samples/broken.csv). Fix a working copy, then rerun.

The sample schema has exactly SKU, Title and Price, in any order. Edit [the mapping](samples/map.json) to rename all three columns. Use UTF-8 with optional BOM, commas and double quotes. SKU comparison trims outside whitespace, preserves case and treats 0007 and 7 separately. Title must be present as a column but its values are unchecked. Prices allow zero and up to two decimal digits after a dot. Row numbers are physical starting lines, including the header. A header mismatch stops field checks.

For a Squarespace workflow, copy these three columns to a staging CSV as text. Apply corrections back to the complete working template. Check the [official import instructions](https://support.squarespace.com/hc/en-us/articles/115000378108-Importing-products-from-a-csv) and use a private test store before importing anything. This simplified schema is for review only. Variants, required store fields, price rules, currency, SKU uniqueness across existing products and platform acceptance remain unverified. No credentials or site changes. Discard reports to roll back.
