"""Replays an access trace against a bounded LRU cache and reports hits, misses and evictions."""
from collections import OrderedDict


def analyze(data):
    capacity = data["capacity"]
    if type(capacity) is not int or capacity < 0:
        raise ValueError("invalid capacity")
    cache, evicted, hits = OrderedDict(), [], 0
    for key in data["keys"]:
        if key in cache:
            hits += 1
            cache.move_to_end(key)
        elif capacity:
            cache[key] = None
            if len(cache) > capacity:
                evicted.append(cache.popitem(last=False)[0])
    return {"hits": hits, "misses": len(data["keys"]) - hits, "evicted": evicted, "oldest_first": list(cache)}
