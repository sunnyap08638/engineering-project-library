"""Classifies retried API requests as new, replayed or conflicting using a canonical JSON payload fingerprint."""
import hashlib
import json


def analyze(data):
    ledger, outcomes = {}, []
    for row in data["requests"]:
        encoded = json.dumps(row["payload"], sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
        digest = hashlib.sha256(encoded).hexdigest()
        key = row["key"]
        if key not in ledger:
            ledger[key] = digest
            outcomes.append("new")
        elif ledger[key] == digest:
            outcomes.append("replay")
        else:
            outcomes.append("conflict")
    return outcomes
