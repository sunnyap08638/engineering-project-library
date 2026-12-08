# Snapshot Change Capture

Classifies inserted, deleted and modified keys between two dataset snapshots.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Each snapshot contains a single value per key. Identical rows are excluded.

## Example result

```json
[
  {
    "key": "b",
    "before": "2",
    "after": "4",
    "action": "update"
  },
  {
    "key": "c",
    "before": "3",
    "after": null,
    "action": "delete"
  },
  {
    "key": "d",
    "before": null,
    "after": "5",
    "action": "insert"
  }
]
```
