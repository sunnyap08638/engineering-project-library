# Token Bucket Traffic Simulator

Simulates burst capacity and sustained request admission with a deterministic token bucket.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

The bucket starts full. Integer timestamps share one clock, and each accepted request consumes the given cost.

## Example result

```json
{
  "admitted": [
    true,
    false,
    true,
    false
  ],
  "remaining": 3
}
```
