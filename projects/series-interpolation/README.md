# Missing Reading Interpolator

Fills interior missing sensor readings using linear interpolation on actual timestamps.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Timestamps must strictly increase. Leading and trailing gaps remain null because they lack two observed bounds.

## Example result

```json
[
  null,
  10,
  12,
  16,
  18,
  null
]
```
