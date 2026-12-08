# Work Order Stage Dwell

Totals time spent in each production stage using successive work-order transitions.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Transitions have unique integer timestamps within each order. The final stage is open and contributes no observed dwell.

## Example result

```json
[
  {
    "stage": "cut",
    "observations": 2,
    "total_time": 9
  },
  {
    "stage": "pack",
    "observations": 1,
    "total_time": 4
  }
]
```
