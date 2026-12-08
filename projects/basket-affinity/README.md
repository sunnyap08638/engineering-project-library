# Market Basket Pairs

Counts product pairs purchased together across distinct shopping baskets.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

A self-join on deduplicated basket items counts each unordered pair once per basket.

## Example result

```json
[
  {
    "first": "A",
    "second": "B",
    "baskets": 2
  },
  {
    "first": "A",
    "second": "C",
    "baskets": 1
  },
  {
    "first": "B",
    "second": "C",
    "baskets": 1
  }
]
```
