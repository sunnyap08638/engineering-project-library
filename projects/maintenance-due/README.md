# Equipment Service Queue

Builds a maintenance queue from current operating hours and the latest recorded service reading.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

The service clock starts at zero for new equipment. Due units are ordered by hours past their interval.

## Example result

```json
[
  {
    "asset": "A",
    "overdue_hours": 5
  },
  {
    "asset": "B",
    "overdue_hours": 0
  }
]
```
