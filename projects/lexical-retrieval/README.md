# TF-IDF Document Retriever

Ranks documents using token frequency and smoothed inverse document frequency for query terms.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Text is case-folded and tokenized into words. Repeating a query term does not increase its weight, and document IDs resolve tied scores.

## Example result

```json
[
  "A",
  "B"
]
```
