# Video Completion Distribution

Classifies playback sessions by the fraction of video duration reached and counts completions.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

The furthest playback position is a progress proxy and does not imply uninterrupted watch time. Replays stay within the same session.

## Example result

```json
[
  {
    "video": "v",
    "sessions": 3,
    "reached_half": 2,
    "completed": 1
  }
]
```
