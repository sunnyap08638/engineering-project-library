# Dock Turnaround Breakdown

Separates yard waiting time from loading time and ranks docks by average turnaround.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Times are integer minutes measured on one clock. Only complete, chronologically valid visits are included.

## Example result

```json
[
  {
    "dock": "A",
    "visits": 2,
    "wait": 3,
    "loading": 5,
    "turnaround": 8
  },
  {
    "dock": "B",
    "visits": 1,
    "wait": 1,
    "loading": 4,
    "turnaround": 5
  }
]
```
