# Finite Automaton Trace Viewer

Traces a deterministic finite automaton over symbol sequences and reports the first undefined transition.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

Traces include the initial state. Empty input is accepted exactly when the initial state is an accepting state.

## Example result

```json
{
  "states": [
    "even",
    "odd",
    "even"
  ],
  "accepted": true,
  "blocked_at": null
}
```
