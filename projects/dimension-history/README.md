# Dimension Validity Builder

Builds effective intervals for dimension attributes and collapses consecutive repeated values.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Input change times are unique per entity. An open-ended final interval is represented by null.

## Example result

```json
[
  {
    "entity": "x",
    "value": "red",
    "valid_from": 1,
    "valid_until": 3
  },
  {
    "entity": "x",
    "value": "blue",
    "valid_from": 3,
    "valid_until": 4
  },
  {
    "entity": "x",
    "value": "red",
    "valid_from": 4,
    "valid_until": null
  }
]
```
