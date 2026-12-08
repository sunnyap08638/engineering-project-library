# Rendezvous Shard Placement

Maps keys to shards and reports which keys move after a shard membership change.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

The highest SHA-256 score of a serialized key and shard wins. Distinct key-shard pairs serialize unambiguously.

## Example result

```json
[
  {
    "key": "a",
    "from": "s1",
    "to": "s2"
  },
  {
    "key": "b",
    "from": "s1",
    "to": "s2"
  }
]
```
