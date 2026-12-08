# First Pass Yield Tracker

Calculates first-pass yield from the initial inspection of each unit at each work center.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

A unit can revisit a station. Attempt numbers are unique within each unit and station.

## Example result

```json
[
  {
    "station": "cut",
    "units": 2,
    "passed": 1,
    "yield_pct": 50
  },
  {
    "station": "pack",
    "units": 1,
    "passed": 1,
    "yield_pct": 100
  }
]
```
