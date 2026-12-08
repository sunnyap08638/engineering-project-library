# Connected Component Inventory

Groups a device inventory into connected components, including isolated devices.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Connections are undirected inventory relationships. Results are sorted to make repeated exports comparable.

## Example result

```json
[
  [
    "a",
    "b",
    "c"
  ],
  [
    "x"
  ]
]
```
