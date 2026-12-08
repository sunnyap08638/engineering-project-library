"""Simulates first-fit allocations, frees and adjacent free-block coalescing in a bounded memory arena."""


def analyze(data):
    size = data["size"]
    if type(size) is not int or size <= 0:
        raise ValueError("positive arena size required")
    free, live, failed = [(0,size)], {}, []
    for event in data["events"]:
        op, key = event[:2]
        if op == "alloc":
            n = event[2]
            if n <= 0 or key in live:
                raise ValueError("invalid allocation")
            for i,(start,length) in enumerate(free):
                if length >= n:
                    live[key] = (start,n)
                    free[i:i+1] = [(start+n,length-n)] if length>n else []
                    break
            else:
                failed.append(key)
        elif op == "free":
            if key not in live:
                raise ValueError("unknown allocation")
            free.append(live.pop(key))
            merged = []
            for start,length in sorted(free):
                if merged and sum(merged[-1]) == start:
                    merged[-1] = (merged[-1][0],merged[-1][1]+length)
                else:
                    merged.append((start,length))
            free = merged
        else:
            raise ValueError("unknown operation")
    return {"live": {key: list(span) for key,span in sorted(live.items())}, "free": [list(x) for x in free], "failed": failed}
