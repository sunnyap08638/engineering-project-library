# Pipeline Freshness Audit

Compares the latest successful pipeline run against a per-dataset freshness target.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

The caller supplies a check timestamp for each dataset. Missing success history is a distinct status.

## Example result

```json
[
  {
    "dataset": "A",
    "age": 6,
    "status": "stale"
  },
  {
    "dataset": "B",
    "age": 5,
    "status": "fresh"
  },
  {
    "dataset": "C",
    "age": null,
    "status": "missing"
  }
]
```
