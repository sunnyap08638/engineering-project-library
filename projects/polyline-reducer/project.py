"""Simplifies two-dimensional polylines by retaining vertices whose deviation from the endpoint segment exceeds tolerance."""
from math import hypot


def analyze(data):
    points, tolerance = data["points"], data["tolerance"]
    if tolerance < 0:
        raise ValueError("negative tolerance")
    if len(points) < 3:
        return points
    def deviation(point, a, b):
        dx, dy = b[0]-a[0], b[1]-a[1]
        length2 = dx*dx+dy*dy
        u = max(0,min(1,((point[0]-a[0])*dx+(point[1]-a[1])*dy)/length2)) if length2 else 0
        return hypot(point[0]-a[0]-u*dx, point[1]-a[1]-u*dy)
    keep, stack = {0,len(points)-1}, [(0,len(points)-1)]
    while stack:
        first, last = stack.pop()
        if last <= first+1:
            continue
        far = max(range(first+1,last), key=lambda i: deviation(points[i],points[first],points[last]))
        if deviation(points[far],points[first],points[last]) > tolerance:
            keep.add(far)
            stack.extend([(first,far),(far,last)])
    return [points[i] for i in sorted(keep)]
