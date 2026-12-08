# JSON Field Type Profiler

Profiles top-level fields across JSON records and reports observed types and missing-value counts.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Boolean values and numeric values are distinguished. Missing keys are counted separately from explicit null values.

## Example result

```json
{
  "a": {
    "types": {
      "integer": 1,
      "boolean": 1
    },
    "missing": 1
  },
  "b": {
    "types": {
      "null": 1
    },
    "missing": 2
  }
}
```
