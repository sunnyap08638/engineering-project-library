# Editorial Schedule Adherence

Classifies planned releases by comparing scheduled dates with earliest publication records.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Days are integer calendar indices. An absent publication is reported as pending.

## Example result

```json
[
  {
    "item": "A",
    "delta_days": 1,
    "status": "late"
  },
  {
    "item": "B",
    "delta_days": -1,
    "status": "early"
  },
  {
    "item": "C",
    "delta_days": 0,
    "status": "on time"
  },
  {
    "item": "D",
    "delta_days": null,
    "status": "pending"
  }
]
```
