# Sprite Atlas Shelf Packer

Places ordered sprite rectangles on shelves within a fixed atlas width and reports coordinates and used height.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Sprites retain their input order and orientation. Each new shelf begins below the tallest sprite on the preceding shelf.

## Example result

```json
{
  "height": 5,
  "positions": [
    {
      "name": "a",
      "x": 0,
      "y": 0
    },
    {
      "name": "b",
      "x": 5,
      "y": 0
    },
    {
      "name": "c",
      "x": 0,
      "y": 4
    }
  ]
}
```
