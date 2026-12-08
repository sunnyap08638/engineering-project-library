# Department Budget Variance

Compares departmental budgets with actual spending and includes departments present in only one ledger.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Totals are in cents. Positive variance means spending exceeded budget.

## Example result

```json
[
  {
    "dept": "A",
    "budget": 100,
    "spent": 115,
    "variance": 15
  },
  {
    "dept": "B",
    "budget": 50,
    "spent": 0,
    "variance": -50
  },
  {
    "dept": "C",
    "budget": 0,
    "spent": 5,
    "variance": 5
  }
]
```
