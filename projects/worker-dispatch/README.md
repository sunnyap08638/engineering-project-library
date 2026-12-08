# Earliest Available Worker Dispatcher

Schedules arriving tasks on the earliest available worker and measures queue delays.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Jobs are processed in input order with nondecreasing arrival times. Worker ID breaks availability ties.

## Example result

```json
[
  {
    "job": "a",
    "worker": 0,
    "start": 0,
    "wait": 0
  },
  {
    "job": "b",
    "worker": 1,
    "start": 0,
    "wait": 0
  },
  {
    "job": "c",
    "worker": 1,
    "start": 3,
    "wait": 2
  }
]
```
