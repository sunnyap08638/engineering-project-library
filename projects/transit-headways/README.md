# Transit Headway Monitor

Compares observed departure spacing with a route target and identifies bunched or delayed services.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

The first departure has no observed headway. Bunching means less than half the target; a gap exceeds one and a half times the target.

## Example result

```json
[
  {
    "route": "red",
    "t": 4,
    "headway": 4,
    "status": "bunched"
  },
  {
    "route": "red",
    "t": 14,
    "headway": 10,
    "status": "normal"
  },
  {
    "route": "red",
    "t": 30,
    "headway": 16,
    "status": "gap"
  }
]
```
