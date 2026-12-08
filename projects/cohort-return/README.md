# Signup Cohort Retention

Measures next-month activity by signup cohort with distinct-user counts.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Months are consecutive integer indices. Repeated activity in the return month counts once.

## Example result

```json
[
  {
    "cohort": 11,
    "signed_up": 2,
    "retained": 1
  },
  {
    "cohort": 12,
    "signed_up": 1,
    "retained": 1
  }
]
```
