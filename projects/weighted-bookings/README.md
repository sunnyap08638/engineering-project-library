# Weighted Booking Optimizer

Finds the highest-value set of nonoverlapping bookings with weighted interval scheduling.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Bookings use half-open time intervals. Ties retain the existing optimal schedule.

## Example result

```json
{
  "value": 7,
  "bookings": [
    "a",
    "b"
  ]
}
```
