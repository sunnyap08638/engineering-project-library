# Telemetry Gap Detector

Locates missing sampling intervals by comparing consecutive device timestamps with the configured cadence.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Timestamps are integer seconds. Duplicate samples are collapsed. A gap must be greater than one cadence.

## Example result

```json
[
  {
    "device": "a",
    "gap_start": 5,
    "gap_end": 12,
    "seconds": 7
  }
]
```
