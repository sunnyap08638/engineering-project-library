# Invoice Payment Reconciliation

Reconciles invoice totals with partial payments and reports unpaid or overpaid balances in cents.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Aggregate payments before joining to invoices so split payments count once. A negative balance represents an overpayment.

## Example result

```json
[
  {
    "invoice": "A",
    "balance": 40
  },
  {
    "invoice": "B",
    "balance": -10
  },
  {
    "invoice": "C",
    "balance": 20
  }
]
```
