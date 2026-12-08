"""Simulates burst capacity and sustained request admission with a deterministic token bucket."""


def analyze(data):
    capacity, rate = data["capacity"], data["refill"]
    if min(capacity, rate) < 0:
        raise ValueError("negative capacity or refill")
    tokens, previous, admitted = capacity, 0, []
    for t, cost in data["requests"]:
        if t < previous or cost < 0:
            raise ValueError("invalid event order or cost")
        tokens = min(capacity, tokens + (t-previous)*rate)
        accepted = cost <= tokens
        if accepted:
            tokens -= cost
        admitted.append(accepted)
        previous = t
    return {"admitted": admitted, "remaining": tokens}
