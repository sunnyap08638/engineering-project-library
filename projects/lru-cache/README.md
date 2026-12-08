# LRU Cache Replay

Replays an access trace against a bounded LRU cache and reports hits, misses and evictions.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Each access inserts or refreshes one key. Capacity zero records only misses.

## Example result

```json
{
  "hits": 1,
  "misses": 3,
  "evicted": [
    "b"
  ],
  "oldest_first": [
    "a",
    "c"
  ]
}
```
