"""Merges executed lines across test shards and lists uncovered executable lines per file."""


def analyze(data):
    result = {}
    for file, lines in sorted(data["executable"].items()):
        executable = set(lines)
        seen = set()
        for shard in data["shards"]:
            seen.update(shard.get(file, []))
        covered = executable & seen
        result[file] = {"covered": len(covered), "missing": sorted(executable-covered),
                        "percent": round(100*len(covered)/len(executable), 2) if executable else None}
    return result
