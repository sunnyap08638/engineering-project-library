"""Finds the highest-value set of nonoverlapping bookings with weighted interval scheduling."""
from bisect import bisect_right


def analyze(data):
    jobs = sorted(data["bookings"], key=lambda j: (j["stop"], j["start"], j["id"]))
    ends = [j["stop"] for j in jobs]
    best, previous, take = [0], [], []
    for i, job in enumerate(jobs):
        if job["stop"] <= job["start"]:
            raise ValueError("invalid interval")
        prior = bisect_right(ends, job["start"], 0, i)
        value = best[prior] + job["value"]
        take.append(value > best[-1])
        previous.append(prior)
        best.append(max(best[-1], value))
    chosen, i = [], len(jobs)
    while i:
        if take[i - 1]:
            chosen.append(jobs[i - 1]["id"])
            i = previous[i - 1]
        else:
            i -= 1
    return {"value": best[-1], "bookings": chosen[::-1]}
