# Spelling Candidate Ranker

Ranks spelling candidates by Levenshtein distance using a rolling dynamic-programming row.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Insertions, deletions and substitutions cost one. Equal-distance candidates are ordered alphabetically.

## Example result

```json
[
  {
    "word": "cart",
    "distance": 0
  },
  {
    "word": "cat",
    "distance": 1
  },
  {
    "word": "dart",
    "distance": 1
  }
]
```
