# JSON Pointer Resolver

Resolves escaped JSON Pointer paths across arrays and objects and reports missing paths individually.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

An empty pointer selects the document root. Array indices must be canonical unsigned decimal integers.

## Example result

```json
[
  {
    "pointer": "/a~1b/0/~0",
    "value": null
  },
  {
    "pointer": "/a~1b/01",
    "missing": true
  }
]
```
