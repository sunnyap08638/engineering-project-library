# Activity Streak Finder

Identifies uninterrupted runs of active weeks for each account.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Week identifiers must be consecutive integers across year boundaries. Multiple events in one week count once.

## Example result

```json
[
  {
    "account": "A",
    "first_week": 1,
    "last_week": 2,
    "weeks": 2
  },
  {
    "account": "A",
    "first_week": 4,
    "last_week": 4,
    "weeks": 1
  },
  {
    "account": "B",
    "first_week": 9,
    "last_week": 9,
    "weeks": 1
  }
]
```
