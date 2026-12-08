"""Merges grow-only counter replicas component by component and computes their converged value."""


def analyze(data):
    merged = {}
    for snapshot in data["snapshots"]:
        for replica, count in snapshot.items():
            if type(count) is not int or count < 0:
                raise ValueError("invalid counter component")
            merged[replica] = max(merged.get(replica, 0), count)
    return {"components": dict(sorted(merged.items())), "value": sum(merged.values())}
