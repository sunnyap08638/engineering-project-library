# Grayscale Histogram Equalizer

Remaps grayscale pixels using a cumulative histogram to expand tonal range.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Input is a rectangular matrix of 8-bit integers. A uniform image is returned unchanged.

## Example result

```json
[
  [
    0,
    0
  ],
  [
    128,
    255
  ]
]
```
