# Feature Adoption Breadth

Counts distinct adopted features per active account and measures coverage of the released feature catalog.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Repeated events count once per feature. Unreleased feature identifiers are excluded.

## Example result

```json
[
  {
    "account": "A",
    "adopted": 1,
    "coverage_pct": 50
  },
  {
    "account": "B",
    "adopted": 0,
    "coverage_pct": 0
  }
]
```
