# Endpoint Latency Percentiles

Calculates nearest-rank p95 and p50 request latency by endpoint using SQL window functions.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Values are milliseconds. The nearest-rank definition selects observed measurements without interpolation.

## Example result

```json
[
  {
    "endpoint": "/feed",
    "p50": 3,
    "p95": 8
  },
  {
    "endpoint": "/ping",
    "p50": 2,
    "p95": 2
  }
]
```
