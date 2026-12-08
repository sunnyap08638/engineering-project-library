# Shared Meeting Availability

Finds common free intervals by clipping and merging attendees' busy times inside a search window.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Intervals are half-open and use one shared integer time axis. Only free windows meeting the requested duration are returned.

## Example result

```json
[
  [
    4,
    8
  ]
]
```
