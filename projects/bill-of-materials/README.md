# Bill of Materials Explosion

Expands multilevel assembly quantities and combines repeated leaf components across branches.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Quantities multiply along each path. Inputs represent an acyclic assembly graph with positive component quantities.

## Example result

```json
[
  {
    "part": "bolt",
    "units": 14
  },
  {
    "part": "cap",
    "units": 2
  }
]
```
