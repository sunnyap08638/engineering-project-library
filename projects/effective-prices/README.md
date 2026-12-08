# Effective-Date Price Lookup

Resolves the latest eligible historical price for each order line and flags missing prices.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Each SKU has at most one price per effective day. A price becomes eligible on its effective day.

## Example result

```json
[
  {
    "line": "A",
    "price_cents": 9
  },
  {
    "line": "B",
    "price_cents": null
  },
  {
    "line": "C",
    "price_cents": 12
  }
]
```
