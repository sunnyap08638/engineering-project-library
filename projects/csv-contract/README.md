# CSV Contract Validator

Validates CSV headers, required values and integer fields and reports failing record numbers.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

The header must match the column specification in order. Quoted commas and embedded newlines are handled by the CSV parser.

## Example result

```json
[
  [
    2,
    "qty",
    "integer"
  ],
  [
    3,
    "name",
    "missing"
  ]
]
```
