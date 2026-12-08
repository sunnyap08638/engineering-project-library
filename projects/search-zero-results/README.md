# Search Coverage Audit

Ranks normalized search phrases by zero-result frequency and reports the number of affected sessions.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Queries are trimmed and case-folded using SQLite lower. Empty search phrases are discarded.

## Example result

```json
[
  {
    "term": "cap",
    "failures": 3,
    "sessions": 2
  },
  {
    "term": "bolt",
    "failures": 1,
    "sessions": 1
  }
]
```
