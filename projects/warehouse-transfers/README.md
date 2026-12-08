# Warehouse Transfer Balancer

Balances inter-warehouse transfers and reports net quantity changes by site and SKU.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Each movement creates an equal outbound and inbound posting. Amounts are reported in stock units.

## Example result

```json
[
  {
    "site": "A",
    "sku": "x",
    "net": -5
  },
  {
    "site": "B",
    "sku": "x",
    "net": 3
  },
  {
    "site": "C",
    "sku": "x",
    "net": 2
  },
  {
    "site": "C",
    "sku": "y",
    "net": 0
  }
]
```
