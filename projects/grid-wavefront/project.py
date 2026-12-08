"""Computes the shortest walkable distance from any loading dock to every aisle cell."""
from collections import deque


def analyze(data):
    grid = data["grid"]
    if not grid:
        return []
    width = len(grid[0])
    if any(len(row) != width or set(row) - set(".#D") for row in grid):
        raise ValueError("invalid grid")
    dist = [[None] * width for row in grid]
    queue = deque()
    for r, row in enumerate(grid):
        for c, value in enumerate(row):
            if value == "D":
                queue.append((r, c))
                dist[r][c] = 0
    while queue:
        r, c = queue.popleft()
        for y, x in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
            if 0 <= y < len(grid) and 0 <= x < width and grid[y][x] != "#" and dist[y][x] is None:
                dist[y][x] = dist[r][c] + 1
                queue.append((y, x))
    return dist
