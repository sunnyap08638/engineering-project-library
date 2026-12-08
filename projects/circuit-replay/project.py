"""Replays a service failure trace through closed, open and half-open circuit states."""


def analyze(data):
    limit, cooldown = data["threshold"], data["cooldown"]
    if limit < 1 or cooldown < 1:
        raise ValueError("positive threshold and cooldown required")
    until, failures, log, last = None, 0, [], -1
    for t, success in data["calls"]:
        if t < last:
            raise ValueError("timestamps must be ordered")
        last = t
        if until is not None and t < until:
            log.append("skipped")
            continue
        probe = until is not None
        log.append("probe" if probe else "called")
        failures = 0 if success else failures + 1
        until = t + cooldown if failures >= limit else None
    return {"actions": log, "open_until": until}
