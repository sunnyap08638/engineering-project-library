# Shared Cost Allocator

Apportions a shared integer-cent cost by usage weight and distributes leftover cents by largest remainder.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Each pool has one nonnegative cost and nonnegative integer weights with a positive sum. Alphabetical team order breaks remainder ties.

## Example result

```json
[
  {
    "pool": "ops",
    "team": "A",
    "allocated": 4
  },
  {
    "pool": "ops",
    "team": "B",
    "allocated": 3
  },
  {
    "pool": "ops",
    "team": "C",
    "allocated": 3
  }
]
```
