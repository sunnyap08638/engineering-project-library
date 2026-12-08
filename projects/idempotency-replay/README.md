# Idempotent Request Ledger

Classifies retried API requests as new, replayed or conflicting using a canonical JSON payload fingerprint.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

The first payload establishes a key. JSON object ordering does not change its fingerprint.

## Example result

```json
[
  "new",
  "replay",
  "conflict"
]
```
