# Map Polyline Simplifier

Simplifies two-dimensional polylines by retaining vertices whose deviation from the endpoint segment exceeds tolerance.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Distances are Euclidean in the input coordinate system. Endpoints are preserved, including coincident endpoints.

## Example result

```json
[
  [
    0,
    0
  ],
  [
    2,
    0
  ],
  [
    2,
    2
  ]
]
```
