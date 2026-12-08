"""Validates CSV headers, required values and integer fields and reports failing record numbers."""
import csv
import io


def analyze(data):
    schema = data["columns"]
    reader = csv.reader(io.StringIO(data["csv"], newline=""), strict=True)
    if next(reader, None) != [c["name"] for c in schema]:
        raise ValueError("header mismatch")
    issues = []
    for record, values in enumerate(reader, 1):
        if len(values) != len(schema):
            issues.append([record, "*", "width"])
            continue
        for field, value in zip(schema, values):
            if not value and field["required"]:
                issues.append([record, field["name"], "missing"])
            elif value and field["type"] == "integer":
                try:
                    int(value)
                except ValueError:
                    issues.append([record, field["name"], "integer"])
    return issues
