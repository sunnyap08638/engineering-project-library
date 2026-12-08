# Queue Backlog Timeline

Reconstructs queue depth and peak backlog from timestamped arrivals and departures.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Starts at zero. Events with the same timestamp are combined before applying the cumulative sum.

## Example result

```json
[
  {
    "queue": "a",
    "t": 1,
    "depth": 4,
    "peak": 4
  },
  {
    "queue": "a",
    "t": 2,
    "depth": 3,
    "peak": 4
  },
  {
    "queue": "a",
    "t": 3,
    "depth": 5,
    "peak": 5
  }
]
```
