# Storage Growth Tracker

Computes changes in used storage and average daily growth between volume snapshots.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Each volume has at most one snapshot per day. A negative rate records reclaimed storage.

## Example result

```json
[
  {
    "volume": "v",
    "day": 5,
    "delta": 10,
    "per_day": 2.5
  },
  {
    "volume": "v",
    "day": 6,
    "delta": -2,
    "per_day": -2
  }
]
```
