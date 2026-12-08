# Classifier Error Breakdown

Computes one-vs-rest precision, recall and support per label from multiclass predictions.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Undefined ratios return null. Labels that occur only in predictions are included.

## Example result

```json
{
  "a": {
    "support": 2,
    "precision": 0.5,
    "recall": 0.5
  },
  "b": {
    "support": 1,
    "precision": null,
    "recall": 0
  },
  "c": {
    "support": 0,
    "precision": 0,
    "recall": null
  }
}
```
