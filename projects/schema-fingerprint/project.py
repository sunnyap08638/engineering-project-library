"""Profiles top-level fields across JSON records and reports observed types and missing-value counts."""
from collections import Counter, defaultdict


def analyze(data):
    names = {str:"string", int:"integer", float:"number", bool:"boolean", list:"array", dict:"object", type(None):"null"}
    counts = defaultdict(Counter)
    records = data["records"]
    for row in records:
        if not isinstance(row, dict):
            raise ValueError("expected object record")
        for key, value in row.items():
            counts[key][names[type(value)]] += 1
    return {key: {"types": dict(sorted(types.items())), "missing": len(records)-sum(types.values())}
            for key, types in sorted(counts.items())}
