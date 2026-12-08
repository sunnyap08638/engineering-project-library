# Round Robin CPU Scheduler

Simulates preemptive CPU scheduling and reports completed time slices and per-task waiting time.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

All tasks arrive at tick zero. Initial queue order determines which task runs first.

## Example result

```json
{
  "slices": [
    [
      "A",
      0,
      2
    ],
    [
      "B",
      2,
      4
    ],
    [
      "A",
      4,
      5
    ]
  ],
  "waiting": {
    "B": 2,
    "A": 2
  }
}
```
