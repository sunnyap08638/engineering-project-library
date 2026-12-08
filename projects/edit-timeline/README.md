# Video Edit Decision Timeline

Converts source clip ranges into a continuous frame timeline and formats non-drop-frame timecodes.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Integer frame rates use non-drop-frame timecode. Source ranges exclude the out frame.

## Example result

```json
{
  "frames": 29,
  "edits": [
    {
      "source": "A",
      "record_in": "00:00:00:00",
      "record_out": "00:00:01:00"
    },
    {
      "source": "B",
      "record_in": "00:00:01:00",
      "record_out": "00:00:01:05"
    }
  ]
}
```
