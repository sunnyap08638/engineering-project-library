# Circuit Breaker Replay

Replays a service failure trace through closed, open and half-open circuit states.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Calls during cooldown are skipped. At expiry one probe determines whether the circuit resets or opens again.

## Example result

```json
{
  "actions": [
    "called",
    "called",
    "skipped",
    "probe",
    "called"
  ],
  "open_until": null
}
```
