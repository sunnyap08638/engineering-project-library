"""Compares UTF-8 payload sizes with reproducible gzip output and tests a caller-supplied byte budget."""
import gzip


def analyze(data):
    budget = data["budget_bytes"]
    if type(budget) is not int or budget < 0:
        raise ValueError("nonnegative budget required")
    result = []
    for name, content in sorted(data["assets"].items()):
        raw = content.encode("utf-8")
        packed = gzip.compress(raw, compresslevel=9, mtime=0)
        result.append({"asset": name, "raw_bytes": len(raw), "smaller": len(packed)<len(raw),
                       "fits": len(packed)<=budget})
    return result
