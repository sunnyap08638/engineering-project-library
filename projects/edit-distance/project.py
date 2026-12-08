"""Ranks spelling candidates by Levenshtein distance using a rolling dynamic-programming row."""


def analyze(data):
    def distance(left, right):
        row = list(range(len(right) + 1))
        for i, a in enumerate(left, 1):
            following = [i]
            for j, b in enumerate(right, 1):
                following.append(min(following[-1] + 1, row[j] + 1, row[j-1] + (a != b)))
            row = following
        return row[-1]
    ranked = sorted((distance(data["query"], word), word) for word in set(data["candidates"]))
    return [{"word": word, "distance": count} for count, word in ranked]
