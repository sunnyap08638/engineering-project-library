# Build Retry Outcome Analyzer

Identifies test cases that failed and passed within the same build across retries.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Outcomes are pass or fail. Mixed outcomes across different builds do not establish within-build flakiness.

## Example result

```json
[
  {
    "build": "1",
    "testcase": "cart",
    "attempts": 2
  }
]
```
