# Distributed Event Clock

Assigns Lamport timestamps to local, send and receive events in a synthetic distributed trace.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

The trace must place each send before its receive. Receiving advances the local clock beyond the maximum of the two observed clocks.

## Example result

```json
[
  [
    "a",
    1
  ],
  [
    "a",
    2
  ],
  [
    "b",
    3
  ],
  [
    "b",
    4
  ]
]
```
