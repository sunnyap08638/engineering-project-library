# Subscription Revenue Movements

Classifies recurring revenue transitions as new, expansion, contraction or churn.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Amounts are cents per period. Inputs contain one snapshot per account per measured period; the first prior value is zero.

## Example result

```json
[
  {
    "account": "A",
    "period": 1,
    "change": 10,
    "movement": "new"
  },
  {
    "account": "A",
    "period": 2,
    "change": 5,
    "movement": "expansion"
  },
  {
    "account": "A",
    "period": 3,
    "change": -3,
    "movement": "contraction"
  },
  {
    "account": "A",
    "period": 5,
    "change": -12,
    "movement": "churn"
  }
]
```
