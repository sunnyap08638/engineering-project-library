# Event Sequence Gap Audit

Finds missing ranges in partitioned event sequences and reports the number of absent IDs.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Only interior gaps are observable. The first and last event IDs define each partition's measured extent.

## Example result

```json
[
  {
    "stream": "a",
    "first_missing": 6,
    "last_missing": 8,
    "count": 3
  }
]
```
