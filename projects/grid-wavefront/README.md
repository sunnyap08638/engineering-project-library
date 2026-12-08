# Warehouse Aisle Distance Map

Computes the shortest walkable distance from any loading dock to every aisle cell.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

A dot is open floor, a hash is a wall, and D is a dock. Walls and unreachable cells return null.

## Example result

```json
[
  [
    0,
    1,
    1
  ],
  [
    1,
    null,
    0
  ]
]
```
