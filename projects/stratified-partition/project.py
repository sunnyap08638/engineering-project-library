"""Creates reproducible per-class train and test partitions using stable item hashes."""
from collections import defaultdict
import hashlib
import json


def analyze(data):
    percent, seed = data["test_percent"], data["seed"]
    if type(percent) is not int or not 0 <= percent <= 100:
        raise ValueError("invalid percentage")
    groups, seen, train, test = defaultdict(list), set(), [], []
    for item, label in data["items"]:
        if item in seen:
            raise ValueError("duplicate item")
        seen.add(item)
        raw = json.dumps([seed,item], ensure_ascii=False).encode()
        groups[label].append((hashlib.sha256(raw).digest(),item))
    for group in groups.values():
        ordered = [item for _,item in sorted(group)]
        count = len(group)*percent//100
        test.extend(ordered[:count])
        train.extend(ordered[count:])
    return {"train": sorted(train), "test": sorted(test)}
