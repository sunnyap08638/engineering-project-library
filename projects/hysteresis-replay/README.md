# Thermostat Hysteresis Replay

Simulates a two-threshold thermostat and records state changes across a temperature trace.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

The simulated heater turns on at or below the lower threshold and off at or above the upper threshold. Values within the band retain the previous state.

## Example result

```json
{
  "changes": [
    {
      "sample": 1,
      "on": true
    },
    {
      "sample": 4,
      "on": false
    }
  ],
  "final_on": false
}
```
