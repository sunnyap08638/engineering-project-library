"""Groups a device inventory into connected components, including isolated devices."""
from collections import deque


def analyze(data):
    graph = {node: set() for node in data["nodes"]}
    for a, b in data["links"]:
        if a not in graph or b not in graph:
            raise ValueError("unknown node")
        graph[a].add(b)
        graph[b].add(a)
    seen, groups = set(), []
    for start in sorted(graph):
        if start in seen:
            continue
        queue, group = deque([start]), []
        seen.add(start)
        while queue:
            node = queue.popleft()
            group.append(node)
            for neighbor in graph[node] - seen:
                queue.append(neighbor)
                seen.add(neighbor)
        groups.append(sorted(group))
    return groups
