# Split Shipment Tracker

Finds open order lines by reconciling ordered units with quantities shipped across multiple dispatches.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Shipment quantities are summed per order line. Fully shipped and overshipped lines drop off the open-items report.

## Example result

```json
[
  {
    "line": "A",
    "remaining": 2
  },
  {
    "line": "C",
    "remaining": 1
  }
]
```
