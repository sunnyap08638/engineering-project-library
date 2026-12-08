# HTML Heading Outline Audit

Extracts document headings, normalizes nested text and flags skipped heading levels.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

A heading jump is measured against the previous heading, starting at level zero. This is a structural check.

## Example result

```json
[
  {
    "level": 1,
    "text": "Build Tools",
    "skipped": false
  },
  {
    "level": 3,
    "text": "Usage & Help",
    "skipped": true
  }
]
```
