# Silence Interval Detector

Extracts contiguous quiet sample runs meeting a minimum duration and amplitude threshold.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Endpoints are sample indices with an exclusive stop. Runs at either edge of the clip are retained.

## Example result

```json
[
  [
    0,
    2
  ],
  [
    5,
    7
  ]
]
```
