"""Simulates a two-threshold thermostat and records state changes across a temperature trace."""


def analyze(data):
    low, high = data["low"], data["high"]
    if low >= high:
        raise ValueError("thresholds must be ordered")
    state = data["initial_on"]
    changes = []
    for tick, reading in enumerate(data["readings"]):
        following = True if reading <= low else False if reading >= high else state
        if state != following:
            changes.append({"sample": tick, "on": following})
        state = following
    return {"changes": changes, "final_on": state}
