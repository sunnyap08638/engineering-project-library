# Log Template Burst Comparison

Compares per-template event counts across two observation windows and ranks increases.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

The input identifies comparable windows as before or after. Templates first seen in the later window have a zero baseline.

## Example result

```json
[
  {
    "template": "A",
    "prior": 1,
    "recent": 2,
    "increase": 1
  },
  {
    "template": "B",
    "prior": 0,
    "recent": 1,
    "increase": 1
  }
]
```
