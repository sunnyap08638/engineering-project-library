# Postfix Expression Evaluator

Evaluates postfix arithmetic expressions with exact rational numbers and reports malformed stack operations.

From this directory, run the example and fixture tests with Python 3.9 or later.

```sh
python3 run.py
python3 run.py example.json
python3 -m unittest -v
```

Use the included example as the input schema. The fixtures use synthetic data.

## How it works

The four arithmetic operators consume two operands; subtraction and division preserve operand order. Fractions are serialized as strings.

## Example result

```json
"1/4"
```
