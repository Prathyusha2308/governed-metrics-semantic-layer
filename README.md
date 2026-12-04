# Governed Metrics Semantic Layer

Publish consistent gross, refund, and net sales measures from a receipt-line grain. Keep approved columns explicit and retain unmatched customers.

## Run

Use Python 3.12+ and SQLite 3.39+ (included with most Python 3.12 distributions). Run `python demo.py` inside this folder. The script checks its output before printing it. See [example output](example-output.txt). All data is synthetic.

## Verified sample results

Gross sales sum positive receipt-line amounts. Refunds sum the magnitude of negative amounts. Net sales equal gross sales minus refunds. The receipt count uses distinct receipt IDs.

| Segment | Gross cents | Refund cents | Net cents | Receipts |
|---|---:|---:|---:|---:|
| Member | 700 | 100 | 600 | 2 |
| Unassigned | 300 | 0 | 300 | 1 |

A receipt with no customer match remains in the unassigned segment, and the output excludes customer email.

## Scope

This local demo illustrates the transformation and its edge cases. Cloud deployment and orchestration are outside this demo.
