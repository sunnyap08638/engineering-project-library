"""Schedules arriving tasks on the earliest available worker and measures queue delays."""
from heapq import heappop, heappush


def analyze(data):
    workers = data["workers"]
    if type(workers) is not int or workers < 1:
        raise ValueError("positive worker count required")
    pool = [(0, i) for i in range(workers)]
    assignments, last = [], 0
    for job, arrival, duration in data["jobs"]:
        if arrival < last or duration <= 0:
            raise ValueError("invalid arrival or duration")
        free, worker = heappop(pool)
        start = max(free, arrival)
        assignments.append({"job": job, "worker": worker, "start": start, "wait": start-arrival})
        heappush(pool, (start+duration, worker))
        last = arrival
    return assignments
