# Ticket Reopen Counter

Counts actual closed-to-open transitions while ignoring repeated status snapshots.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Each ticket has one status per event time. Initial open events are excluded from the reopen count.

## Example result

```json
[
  {
    "ticket": "x",
    "reopens": 1
  },
  {
    "ticket": "y",
    "reopens": 0
  }
]
```
