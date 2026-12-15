import os

TEXT = """Excel 365 (comma locale) - one-cell rollup: messy orders to per-customer totals.
Paste in D2 (A=name, B=amount, headers in row 1):
=LET(u,UNIQUE(FILTER(A2:A,A2:A<>"")),HSTACK(u,MAP(u,LAMBDA(x,COUNTIF(A2:A,x))),MAP(u,LAMBDA(x,SUMIF(A2:A,x,B2:B)))))

Example A:B -> spills D:F (Name|Orders|Total)
Ana|120 -> Ana|2|150
Ben|80 -> Ben|2|100
Ana|30 -> Cia|1|50
(blank)|(blank)
Ben|20
Cia|50

When: weekly/month-end exports repeat names over 1,000s of rows. This replaces the pivot, helper columns and drag-down SUMIFs, updates as rows land, no refresh - about an hour of rebuild gone. Swap A/B for your columns, same start row.
Checklist:
- #SPILL!: D:F below/right occupied; clear it.
- #NAME?: old Excel lacks UNIQUE/MAP; use Microsoft 365.
- Total too low: text amounts are ignored by SUMIF; convert to numbers (Data>Text to Columns>Finish).
- Row vanished: blank-name rows are excluded, amount too; fill name or delete row.
- Header as customer: keep data from row 2, headers in row 1.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
