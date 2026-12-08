# Ordered Checkout Funnel

Counts sessions reaching cart and checkout after a recorded product view.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Only events strictly after the preceding stage qualify. Each session contributes at most once per stage.

## Example result

```json
[
  {
    "viewed": 2,
    "carted": 1,
    "paid": 1
  }
]
```
