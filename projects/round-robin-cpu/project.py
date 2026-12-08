"""Simulates preemptive CPU scheduling and reports completed time slices and per-task waiting time."""
from collections import deque


def analyze(data):
    quantum = data["quantum"]
    if type(quantum) is not int or quantum < 1:
        raise ValueError("positive quantum required")
    tasks = data["tasks"]
    durations = dict(tasks)
    if len(durations) != len(tasks) or any(d <= 0 for d in durations.values()):
        raise ValueError("invalid task list")
    queue, timeline, waiting, t = deque(tasks), [], {}, 0
    while queue:
        name, left = queue.popleft()
        used = min(quantum, left)
        timeline.append([name, t, t + used])
        t += used
        if left > used:
            queue.append((name, left - used))
        else:
            waiting[name] = t - durations[name]
    return {"slices": timeline, "waiting": waiting}
