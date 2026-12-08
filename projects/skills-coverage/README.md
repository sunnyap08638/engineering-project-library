# Team Skill Coverage Matrix

Compares required skill coverage with a roster of qualified team members and reports staffing gaps.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Each person counts once per skill. The inputs describe a synthetic team.

## Example result

```json
[
  {
    "skill": "CAD",
    "minimum": 2,
    "covered": 1,
    "gap": 1
  },
  {
    "skill": "QA",
    "minimum": 1,
    "covered": 0,
    "gap": 1
  },
  {
    "skill": "SQL",
    "minimum": 1,
    "covered": 1,
    "gap": 0
  }
]
```
