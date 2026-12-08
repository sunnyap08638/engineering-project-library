# Compression Budget Comparator

Compares UTF-8 payload sizes with reproducible gzip output and tests a caller-supplied byte budget.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Each payload is compressed independently at level nine with a fixed timestamp. The summary reports whether compression helps and whether the compressed bytes fit.

## Example result

```json
[
  {
    "asset": "a",
    "raw_bytes": 2,
    "smaller": false,
    "fits": true
  },
  {
    "asset": "b",
    "raw_bytes": 100,
    "smaller": true,
    "fits": true
  }
]
```
