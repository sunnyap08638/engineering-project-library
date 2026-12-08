# Stockout Episode Tracker

Identifies consecutive zero-stock observations and reports the start and length of each daily stockout.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

One stock count per SKU per day is assumed. An unobserved day ends a run.

## Example result

```json
[
  {
    "sku": "A",
    "start_day": 1,
    "end_day": 2,
    "days": 2
  },
  {
    "sku": "A",
    "start_day": 4,
    "end_day": 4,
    "days": 1
  },
  {
    "sku": "A",
    "start_day": 6,
    "end_day": 6,
    "days": 1
  }
]
```
