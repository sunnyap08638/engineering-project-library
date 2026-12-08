"""Produces a content-based change set for text assets across two release manifests."""
import hashlib


def analyze(data):
    def fingerprints(assets):
        return {path: hashlib.sha256(text.encode("utf-8")).digest() for path, text in assets.items()}
    before, after = fingerprints(data["before"]), fingerprints(data["after"])
    return {"added": sorted(after.keys()-before.keys()), "removed": sorted(before.keys()-after.keys()),
            "modified": sorted(k for k in before.keys() & after.keys() if before[k] != after[k])}
