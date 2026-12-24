# Reproduction

Run python test.py from the repository root. [Terminal evidence](evidence/terminal.txt)

|Input|Expected and observed|Report|
|---|---|---|
|BOM, quoted comma and quotes, 0007 vs 7|0, clean|[CSV](evidence/goodFalse.csv)|
|Multiline name, duplicate, missing and malformed prices|1, lines 4, 4, 5 and 6|[CSV](evidence/brokenFalse.csv)|
|Unknown headers|1, line 1|[CSV](evidence/alternateFalse.csv)|
|Same file with mapping|0, clean|[CSV](evidence/alternateTrue.csv)|

All byte comparisons passed. Attempting to use the source as report returned 2 and preserved its bytes. Negative fixtures behaved as specified. No store import attempted.
