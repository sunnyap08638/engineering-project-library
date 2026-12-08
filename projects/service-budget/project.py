"""Summarize a service-level objective using request-weighted error rates."""
from collections import defaultdict
from decimal import Decimal


def analyze(data):
    target = Decimal(str(data["target_percent"]))
    if not target.is_finite() or not 0 < target < 100:
        raise ValueError("target_percent must be between zero and 100")
    totals = defaultdict(lambda: [0, 0])
    for row in data["windows"]:
        service, requests, errors = row["service"], row["requests"], row["errors"]
        if type(requests) is not int or type(errors) is not int or not 0 <= errors <= requests:
            raise ValueError("require 0 <= errors <= requests")
        totals[service][0] += requests
        totals[service][1] += errors
    result = []
    for service, (requests, errors) in sorted(totals.items()):
        budget = requests * (100 - target) / 100
        result.append({"service": service, "requests": requests, "errors": errors,
                       "burn_rate": round(float(errors / budget), 3) if requests else None,
                       "over_budget": errors > budget})
    return result
