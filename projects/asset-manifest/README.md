# Static Asset Manifest Comparator

Produces a content-based change set for text assets across two release manifests.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

SHA-256 fingerprints use UTF-8 bytes. A path present only on one side is classified as added or removed.

## Example result

```json
{
  "added": [
    "d"
  ],
  "removed": [
    "b"
  ],
  "modified": [
    "a"
  ]
}
```
