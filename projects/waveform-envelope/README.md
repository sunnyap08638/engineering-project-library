# Audio Waveform Envelope

Reduces sample data to per-window minimum, maximum and RMS amplitudes for waveform previews.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

The final partial window is included. Sample units are preserved in every statistic.

## Example result

```json
[
  {
    "start": 0,
    "min": -2,
    "max": 2,
    "rms": 2
  },
  {
    "start": 2,
    "min": 3,
    "max": 3,
    "rms": 3
  }
]
```
