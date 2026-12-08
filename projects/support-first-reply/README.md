# Support First Reply Timer

Measures elapsed time from ticket opening to the first agent reply and counts tickets awaiting a response.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Only human-agent replies on or after opening count. Internal notes and customer messages are ignored.

## Example result

```json
[
  {
    "ticket": "A",
    "minutes_to_reply": 5,
    "status": "answered"
  },
  {
    "ticket": "B",
    "minutes_to_reply": null,
    "status": "waiting"
  }
]
```
