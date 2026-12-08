# Prefix Directory Index

Builds a trie of directory names and returns alphabetical suggestions for a prefix.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Matching is case-sensitive. Duplicate names are indexed once and the caller controls the result limit.

## Example result

```json
[
  "car",
  "cat"
]
```
