"""Reduces sample data to per-window minimum, maximum and RMS amplitudes for waveform previews."""
from math import sqrt


def analyze(data):
    size = data["window"]
    if type(size) is not int or size <= 0:
        raise ValueError("positive window required")
    samples = data["samples"]
    windows = []
    for start in range(0, len(samples), size):
        values = samples[start:start+size]
        rms = sqrt(sum(x*x for x in values) / len(values))
        windows.append({"start": start, "min": min(values), "max": max(values), "rms": round(rms, 4)})
    return windows
