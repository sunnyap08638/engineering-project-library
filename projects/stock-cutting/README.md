# Stock Cutting Optimizer

Chooses a maximum-value combination of repeatable cuts for a fixed stock length.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Lengths are positive integer units. Unused stock has zero value and saw kerf is outside the model.

## Example result

```json
{
  "value": 10,
  "cuts": [
    3,
    3
  ],
  "unused": 1
}
```
