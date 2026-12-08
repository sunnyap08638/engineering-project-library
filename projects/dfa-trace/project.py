"""Traces a deterministic finite automaton over symbol sequences and reports the first undefined transition."""


def analyze(data):
    state, steps = data["start"], [data["start"]]
    transitions = data["transitions"]
    for i, symbol in enumerate(data["symbols"]):
        available = transitions.get(state, {})
        if symbol not in available:
            return {"states": steps, "accepted": False, "blocked_at": i}
        state = available[symbol]
        steps.append(state)
    return {"states": steps, "accepted": state in data["accept"], "blocked_at": None}
