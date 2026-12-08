# Room Capacity Conflict Monitor

Sweeps reservation start and end events to find intervals where simultaneous attendance exceeds room capacity.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Attendance is constant within each half-open booking. Boundary events are summed before computing occupancy, so back-to-back bookings never double count.

## Example result

```json
[
  {
    "room": "lab",
    "start": 2,
    "stop": 5,
    "occupancy": 7,
    "excess": 1
  }
]
```
