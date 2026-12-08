# Deployment Outcome Metrics

Computes deployment counts, failure rates and average successful deployment durations per service.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Rates are percentages rounded to one decimal. Duration excludes failed runs.

## Example result

```json
[
  {
    "service": "api",
    "attempts": 2,
    "failure_pct": 50,
    "success_minutes": 4
  },
  {
    "service": "db",
    "attempts": 1,
    "failure_pct": 100,
    "success_minutes": null
  }
]
```
