# Transit Route Pathfinder

Finds a minimum-duration route through a directed transit graph using Dijkstra's algorithm.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Edges have nonnegative integer durations. The result includes the actual route; an unreachable destination returns null.

## Example result

```json
{
  "minutes": 5,
  "route": [
    "A",
    "B",
    "C"
  ]
}
```
