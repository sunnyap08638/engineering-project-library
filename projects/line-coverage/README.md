# Executable Line Coverage Merger

Merges executed lines across test shards and lists uncovered executable lines per file.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Only lines in the provided executable-line map contribute to the denominator. An empty executable set yields a null percentage.

## Example result

```json
{
  "a": {
    "covered": 2,
    "missing": [
      3
    ],
    "percent": 66.67
  },
  "b": {
    "covered": 0,
    "missing": [],
    "percent": null
  }
}
```
