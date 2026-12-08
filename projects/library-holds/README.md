# Library Hold Queue

Assigns available copies of a title to waiting readers in request order.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Copy counts represent presently available copies. Hold IDs break ties when requests arrive at the same time.

## Example result

```json
[
  {
    "title": "atlas",
    "hold": "A",
    "position": 1,
    "ready": 1
  },
  {
    "title": "atlas",
    "hold": "B",
    "position": 2,
    "ready": 0
  },
  {
    "title": "atlas",
    "hold": "C",
    "position": 3,
    "ready": 0
  }
]
```
