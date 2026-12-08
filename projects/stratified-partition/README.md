# Deterministic Stratified Splitter

Creates reproducible per-class train and test partitions using stable item hashes.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Within each class the lowest seeded digest values enter the test set. The class quota is rounded down, so a small class can contribute zero test items.

## Example result

```json
{
  "train": [],
  "test": [
    "a",
    "b",
    "c"
  ]
}
```
