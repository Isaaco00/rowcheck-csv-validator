# Python CSV validator for Squarespace product preparation

Role — Portfolio owner and test brief author with AI-assisted Python implementation and QA.

Description — Read-only checks flag duplicate identifiers, missing prices, decimal errors and header mismatches with source lines and suggested corrections.

Skills — Squarespace, Python, CSV, Data Validation, Test Automation

Other Experience — Product spreadsheet quality checks

I specified a sample product review workflow that preserves SKU formatting and protects the original file during reporting.

## Case study

An inventory file can look clean in a spreadsheet while containing duplicate product codes or prices in mixed formats. I set the test requirements for RowCheck, a Python tool for checking a three-column staging file before preparing a complete Squarespace import.

A synthetic file includes a quoted title that spans two lines. The next record starts on line four. RowCheck flags both the duplicate SKU and missing price on that line. A second fixture checks that 0007 and 7 remain distinct. Another file fails until its supplier headings are mapped to the sample fields.

AI assisted with code, fixtures and test execution. The tests compare source bytes before and after processing. This is a local preflight demonstration and does not establish that a particular store will accept an import.
