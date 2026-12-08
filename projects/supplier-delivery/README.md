# Supplier Delivery Scorecard

Scores vendors on on-time deliveries and positive lateness across completed shipments.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Shipment days are ordinal integers. An early delivery contributes zero days late.

## Example result

```json
[
  {
    "vendor": "V1",
    "delivered": 2,
    "on_time": 1,
    "worst_late_days": 1
  },
  {
    "vendor": "V2",
    "delivered": 1,
    "on_time": 1,
    "worst_late_days": 0
  }
]
```
