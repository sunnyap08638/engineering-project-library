# Volunteer Shift Matcher

Assigns volunteers to eligible single-person shifts using augmenting paths to maximize filled shifts.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Each volunteer can take one shift. Reassigning an earlier volunteer can free the only eligible slot for another.

## Example result

```json
{
  "A": "Ben",
  "B": "Ana"
}
```
