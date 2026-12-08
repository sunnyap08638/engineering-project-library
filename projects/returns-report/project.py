"""Aggregate tabular JSON records using the report definition next to this module."""
import json
import math
from collections import defaultdict
from pathlib import Path

REPORT = json.loads(Path(__file__).with_name("report.json").read_text())


def analyze(data):
    groups = defaultdict(list)
    for row in data["records"]:
        group, value = row[REPORT["group_by"]], row[REPORT["measure"]]
        if not isinstance(group, str) or type(value) not in (int, float) or not math.isfinite(value):
            raise ValueError("records require a group label and finite numeric measure")
        groups[group].append(value)
    return [{REPORT["group_by"]: key, "count": len(values), "total": sum(values),
             "average": round(sum(values) / len(values), 3)}
            for key, values in sorted(groups.items())]
