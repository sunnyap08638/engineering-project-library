# Record Survivorship Resolver

Selects a canonical record per entity using source priority, recency and a stable record identifier.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Lower priority numbers win. Newest timestamp wins within a priority and the record ID breaks remaining ties.

## Example result

```json
[
  {
    "entity": "A",
    "record": "r1",
    "value": "winner"
  },
  {
    "entity": "B",
    "record": "r4",
    "value": "other"
  }
]
```
