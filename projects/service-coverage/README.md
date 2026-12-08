# Service Ownership Coverage

Audits active service ownership and highlights missing or ambiguous primary assignments.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Retired services are excluded. Duplicate copies of the same primary assignment count as one owner.

## Example result

```json
[
  {
    "service": "B",
    "primaries": 2
  },
  {
    "service": "C",
    "primaries": 0
  }
]
```
