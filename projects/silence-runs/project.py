"""Extracts contiguous quiet sample runs meeting a minimum duration and amplitude threshold."""


def analyze(data):
    minimum, threshold = data["minimum_samples"], data["threshold"]
    if type(minimum) is not int or minimum <= 0 or threshold < 0:
        raise ValueError("invalid detector settings")
    runs, start = [], None
    samples = data["samples"]
    for i in range(len(samples)+1):
        quiet = i < len(samples) and abs(samples[i]) <= threshold
        if quiet and start is None:
            start = i
        elif not quiet and start is not None:
            if i-start >= minimum:
                runs.append([start,i])
            start = None
    return runs
