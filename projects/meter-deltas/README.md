# Reset-Aware Meter Consumption

Derives interval consumption from cumulative meter readings and flags counter resets.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Each meter has one reading per timestamp. A decrease means the meter reset to zero; consumption before that reset is unknown.

## Example result

```json
[
  {
    "meter": "A",
    "t": 1,
    "observed_units": 5,
    "reset": 0
  },
  {
    "meter": "A",
    "t": 2,
    "observed_units": 2,
    "reset": 1
  },
  {
    "meter": "A",
    "t": 3,
    "observed_units": 1,
    "reset": 0
  }
]
```
