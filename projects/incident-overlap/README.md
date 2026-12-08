# Incident Overlap Finder

Finds incidents affecting the same service simultaneously and calculates overlap duration.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Intervals are half-open. Two incidents that meet at an endpoint have zero overlap and are excluded.

## Example result

```json
[
  {
    "first": "A",
    "second": "B",
    "overlap": 6
  }
]
```
