# Caption Timing Auditor

Checks subtitle cue durations, overlaps and reading speed against a configurable threshold.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Cue times are integer milliseconds in file order. Reading speed counts non-whitespace Unicode characters per second.

## Example result

```json
[
  [
    2,
    "overlap"
  ],
  [
    2,
    "fast"
  ],
  [
    3,
    "invalid duration"
  ]
]
```
