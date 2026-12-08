"""Find earliest task completion times and the critical path in a dependency DAG."""
from graphlib import TopologicalSorter, CycleError


def analyze(data):
    tasks = data["tasks"]
    graph = {name: sorted(set(task["depends_on"])) for name, task in tasks.items()}
    for name, dependencies in graph.items():
        if set(dependencies) - tasks.keys():
            raise ValueError("unknown dependency")
        duration = tasks[name]["minutes"]
        if type(duration) is not int or duration <= 0:
            raise ValueError("minutes must be a positive integer")
    finish, parent = {}, {}
    try:
        for name in TopologicalSorter(graph).static_order():
            deps = graph[name]
            prev = max(deps, key=lambda item: finish[item], default=None)
            parent[name] = prev
            finish[name] = (finish[prev] if prev is not None else 0) + tasks[name]["minutes"]
    except CycleError as exc:
        raise ValueError("cyclic dependencies") from exc
    node = max(sorted(finish), key=finish.get, default=None)
    critical = []
    while node is not None:
        critical.append(node)
        node = parent[node]
    return {"finish_minutes": finish, "critical_path": critical[::-1]}
