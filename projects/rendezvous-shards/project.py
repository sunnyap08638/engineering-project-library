"""Maps keys to shards and reports which keys move after a shard membership change."""
import hashlib
import json


def analyze(data):
    def owner(key, shards):
        def score(shard):
            pair = json.dumps([key, shard], ensure_ascii=False, separators=(",", ":"))
            return hashlib.sha256(pair.encode()).digest(), shard
        return max(shards, key=score)
    before, after = data["before"], data["after"]
    if not before or not after:
        raise ValueError("both shard sets must be nonempty")
    return [{"key": key, "from": old, "to": new}
            for key in sorted(set(data["keys"]))
            for old, new in [(owner(key, before), owner(key, after))]
            if old != new]
