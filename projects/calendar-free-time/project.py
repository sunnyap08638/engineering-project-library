"""Finds common free intervals by clipping and merging attendees' busy times inside a search window."""


def analyze(data):
    start, stop = data["window"]
    minimum = data["minimum"]
    if start >= stop or minimum <= 0:
        raise ValueError("invalid search window or duration")
    blocked = []
    for attendee in data["calendars"]:
        for a,b in attendee:
            if a >= b:
                raise ValueError("invalid busy interval")
            if a < stop and b > start:
                blocked.append((max(start,a),min(stop,b)))
    cursor, free = start, []
    for a,b in sorted(blocked):
        if a-cursor >= minimum:
            free.append([cursor,a])
        cursor = max(cursor,b)
    if stop-cursor >= minimum:
        free.append([cursor,stop])
    return free
