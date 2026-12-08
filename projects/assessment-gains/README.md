# Paired Assessment Gains

Pairs pre- and post-assessment scores within each learner and reports changes for complete pairs.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

One score per learner and phase is assumed. Learners with only one assessment are excluded.

## Example result

```json
[
  {
    "learner": "A",
    "pre": 3,
    "post": 7,
    "gain": 4
  },
  {
    "learner": "C",
    "pre": 5,
    "post": 4,
    "gain": -1
  }
]
```
