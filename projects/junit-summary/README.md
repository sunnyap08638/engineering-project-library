# JUnit Result Summarizer

Parses JUnit-style XML into passed, failed, errored and skipped case totals with failure names.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

A testcase counts once. Error takes precedence over failure or skipped when exporters include several status elements.

## Example result

```json
{
  "counts": {
    "passed": 1,
    "failed": 1,
    "errored": 0,
    "skipped": 1
  },
  "problems": [
    "b"
  ]
}
```
