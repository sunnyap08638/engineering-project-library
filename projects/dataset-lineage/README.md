# Upstream Dataset Lineage

Traces direct and transitive upstream dependencies for requested datasets.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Recursive UNION eliminates repeated paths. The output excludes the requested dataset even in cyclic metadata.

## Example result

```json
[
  {
    "root": "dashboard",
    "upstream": "facts"
  },
  {
    "root": "dashboard",
    "upstream": "raw"
  }
]
```
