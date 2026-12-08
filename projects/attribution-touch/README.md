# Conversion Touch Attribution

Links each conversion to its most recent eligible channel touch within a lookback window.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Ticks share one clock. For simultaneous touches, the smallest touch ID wins. Unattributed conversions remain visible.

## Example result

```json
[
  {
    "conversion": "C1",
    "channel": "email"
  },
  {
    "conversion": "C2",
    "channel": null
  }
]
```
