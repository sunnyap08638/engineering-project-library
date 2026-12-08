# Semantic Version Precedence Sorter

Sorts release identifiers by semantic version precedence, including mixed numeric and text prerelease identifiers.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Build metadata does not affect precedence. Equal-precedence versions retain input order.

## Example result

```json
[
  "0.9.9",
  "1.0.0-rc.2",
  "1.0.0-rc.10",
  "1.0.0"
]
```
