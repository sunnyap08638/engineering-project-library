# Experiment Conversion Summary

Compares observed conversion rates with the control arm and reports percentage-point differences.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Each input row represents one participant with a binary conversion. The output measures observed rates only.

## Example result

```json
[
  {
    "arm": "control",
    "n": 2,
    "pct": 50,
    "delta_points": 0
  },
  {
    "arm": "variant",
    "n": 2,
    "pct": 100,
    "delta_points": 50
  }
]
```
