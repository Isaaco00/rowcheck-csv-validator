"""Read-only preflight for a specified sample product schema."""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

DEFAULT = dict(sku='SKU', price='Price', title='Title')


def inspect(source, fields):
    seen = {}
    with source.open(encoding='utf-8-sig', newline='') as handle:
        rows = csv.reader(handle, strict=True)
        header = next(rows, [])
        if len(header) != len(set(header)) or set(header) != set(fields.values()):
            yield 1, 'header mismatch', 'Use each once: ' + ', '.join(fields.values())
            return
        while True:
            line = rows.line_num + 1
            try:
                values = next(rows)
            except StopIteration:
                return
            except csv.Error:
                yield line, 'invalid CSV', 'Check closing quotes and separators'
                return
            if len(values) != len(header):
                yield line, 'column count', 'Quote commas and check for missing fields'
                continue
            row = dict(zip(header, values))
            sku, price = (row[fields[k]].strip() for k in ('sku','price'))
            if not sku:
                yield line, 'missing SKU', 'Provide a unique text identifier'
            elif sku in seen:
                yield line, 'duplicate SKU', f'Compare with row {seen[sku]} and assign a unique SKU'
            else:
                seen[sku] = line
            if not price:
                yield line, 'missing price', 'Enter an amount such as 12.50'
            elif not re.fullmatch(r'[0-9]+(?:\.[0-9]{1,2})?', price):
                yield line, 'invalid decimal', 'Use unsigned digits with up to two decimal places'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--mapping', type=Path)
    parser.add_argument('--report', type=Path, help='New file only')
    args = parser.parse_args()
    try:
        fields = json.loads(args.mapping.read_text(encoding='utf-8-sig')) if args.mapping else DEFAULT
        if (not isinstance(fields,dict) or fields.keys()!=DEFAULT.keys()
                or not all(isinstance(x,str) and x.strip() for x in fields.values())
                or len(set(fields.values()))!=3):
            raise ValueError('Map sku, title and price to three distinct column names')
        issues = list(inspect(args.source,fields))
        if args.report:
            with args.report.open('x',encoding='utf-8',newline='') as dest:
                writer = csv.writer(dest)
                writer.writerow(('row','problem','suggestion'))
                writer.writerows(issues)
        for line,problem,fix in issues:
            print(f'Row {line} | {problem} | {fix}')
        print(f'{args.source.name} | {len(issues)} issue(s)')
        return int(bool(issues))
    except (OSError, ValueError, csv.Error) as exc:
        print(f'Cannot validate: {exc}',file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
