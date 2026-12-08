# Minimum Cable Layout

Selects minimum-cost cable links for a connected site plan using Kruskal's algorithm.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Sites are connected by undirected candidate links. Disconnected inputs raise an error instead of reporting a partial layout.

## Example result

```json
{
  "cost": 3,
  "links": [
    [
      "a",
      "b"
    ],
    [
      "b",
      "c"
    ]
  ]
}
```
