"""Assigns Lamport timestamps to local, send and receive events in a synthetic distributed trace."""


def analyze(data):
    clocks, messages, result = {}, {}, []
    for node, action, label in data["trace"]:
        time = clocks.get(node, 0) + 1
        if action == "receive":
            if label not in messages:
                raise ValueError("receive without send")
            time = max(time, messages[label] + 1)
        elif action == "send":
            if label in messages:
                raise ValueError("duplicate message")
            messages[label] = time
        elif action != "local":
            raise ValueError("unknown action")
        clocks[node] = time
        result.append([node, time])
    return result
