"""Checks subtitle cue durations, overlaps and reading speed against a configurable threshold."""


def analyze(data):
    limit, prior_end, issues = data["max_chars_per_second"], None, []
    if limit <= 0:
        raise ValueError("positive speed threshold required")
    for i, (start, end, text) in enumerate(data["cues"], 1):
        if start < 0 or end <= start:
            issues.append([i, "invalid duration"])
            continue
        if prior_end is not None and start < prior_end:
            issues.append([i, "overlap"])
        if len("".join(text.split()))*1000 > limit*(end-start):
            issues.append([i, "fast"])
        prior_end = end if prior_end is None else max(prior_end, end)
    return issues
