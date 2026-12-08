# Journal Balance Checker

Flags journal entries whose debit and credit totals differ.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Input amounts are integer cents. The signed difference identifies which side is larger.

## Example result

```json
[
  {
    "journal": "X",
    "debits": 60,
    "credits": 50,
    "difference": 10
  }
]
```
