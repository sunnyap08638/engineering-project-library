# Telemetry Frame Checksum Reader

Checks the declared payload size and CRC-32 of hex-encoded telemetry frames.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Frames contain a two-byte big-endian length, payload bytes, and a four-byte big-endian CRC-32 of the payload. The CRC detects accidental corruption.

## Example result

```json
[
  "valid",
  "checksum mismatch"
]
```
