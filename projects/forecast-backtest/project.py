"""Evaluates a moving-average forecast using only preceding observations at each prediction step."""
from collections import deque


def analyze(data):
    window = data["window"]
    if type(window) is not int or window < 1:
        raise ValueError("positive window required")
    history, total, errors, forecasts = deque(), 0, [], []
    for actual in data["series"]:
        if len(history) == window:
            forecast = total / window
            forecasts.append(round(forecast,4))
            errors.append(abs(actual - forecast))
            total -= history.popleft()
        history.append(actual)
        total += actual
    return {"forecasts": forecasts, "mae": round(sum(errors)/len(errors),4) if errors else None}
