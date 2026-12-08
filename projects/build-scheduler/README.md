# Build Dependency Scheduler

Computes earliest completion times and the critical path across parallel build tasks, with checks for cycles and missing dependencies.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.
