# Rolling-Origin Forecast Evaluator

Evaluates a moving-average forecast using only preceding observations at each prediction step.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

The window is fixed and the horizon is one observation. Mean absolute error is undefined until at least one prediction exists.

## Example result

```json
{
  "forecasts": [
    3,
    6
  ],
  "mae": 2.5
}
```
