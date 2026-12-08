"""Remaps grayscale pixels using a cumulative histogram to expand tonal range."""
from collections import Counter


def analyze(data):
    image = data["pixels"]
    width = len(image[0]) if image else 0
    counts = Counter()
    for row in image:
        if len(row) != width or any(type(x) is not int or not 0 <= x <= 255 for x in row):
            raise ValueError("invalid grayscale matrix")
        counts.update(row)
    if len(counts) <= 1:
        return image
    minimum = counts[min(counts)]
    total, cumulative, table = sum(counts.values()), 0, {}
    for value in sorted(counts):
        cumulative += counts[value]
        table[value] = round(255*(cumulative-minimum)/(total-minimum))
    return [[table[x] for x in row] for row in image]
