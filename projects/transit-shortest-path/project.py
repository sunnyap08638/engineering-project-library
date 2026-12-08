"""Finds a minimum-duration route through a directed transit graph using Dijkstra's algorithm."""
from collections import defaultdict
from heapq import heappop, heappush


def analyze(data):
    graph = defaultdict(list)
    for origin, destination, minutes in data["edges"]:
        if type(minutes) is not int or minutes < 0:
            raise ValueError("nonnegative integer durations required")
        graph[origin].append((destination, minutes))
    start, end = data["start"], data["end"]
    distance, parent, queue = {start: 0}, {}, [(0, start)]
    while queue:
        cost, node = heappop(queue)
        if cost != distance[node]:
            continue
        if node == end:
            route = [node]
            while route[-1] != start:
                route.append(parent[route[-1]])
            return {"minutes": cost, "route": route[::-1]}
        for neighbor, minutes in graph[node]:
            new = cost + minutes
            if new < distance.get(neighbor, float("inf")):
                distance[neighbor] = new
                parent[neighbor] = node
                heappush(queue, (new, neighbor))
    return None
