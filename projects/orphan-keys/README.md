# Reference Integrity Audit

Reports child records whose parent keys are absent from a reference dataset.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Uses an anti-join so duplicate parent keys do not duplicate results.

## Example result

```json
[
  {
    "record": "2",
    "parent": "B"
  }
]
```
