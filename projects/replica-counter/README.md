# Replica Counter Merge

Merges grow-only counter replicas component by component and computes their converged value.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Each replica snapshot holds nonnegative integer components. Replaying a snapshot leaves the merged result unchanged.

## Example result

```json
{
  "components": {
    "a": 3,
    "b": 4
  },
  "value": 7
}
```
