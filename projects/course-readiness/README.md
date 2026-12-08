# Course Prerequisite Checker

Finds courses a learner has yet to complete for which all direct prerequisites are satisfied.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Requirements list direct prerequisites. Courses with no requirements are available unless already completed.

## Example result

```json
[
  {
    "learner": "x",
    "course": "B"
  },
  {
    "learner": "x",
    "course": "D"
  }
]
```
