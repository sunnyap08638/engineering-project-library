# First Fit Memory Arena

Simulates first-fit allocations, frees and adjacent free-block coalescing in a bounded memory arena.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Addresses are integer offsets. Failed allocations are recorded without changing the arena; allocation IDs must remain unique while live.

## Example result

```json
{
  "live": {
    "c": [
      0,
      7
    ]
  },
  "free": [
    [
      7,
      1
    ]
  ],
  "failed": [
    "x"
  ]
}
```
