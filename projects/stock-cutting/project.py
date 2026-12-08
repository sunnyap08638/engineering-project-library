"""Chooses a maximum-value combination of repeatable cuts for a fixed stock length."""


def analyze(data):
    length, prices = data["length"], {int(k): v for k, v in data["prices"].items()}
    if type(length) is not int or length < 0 or any(k <= 0 for k in prices):
        raise ValueError("invalid stock length or cut size")
    best, first = [0] * (length + 1), [0] * (length + 1)
    for size in range(1, length + 1):
        for cut, price in sorted(prices.items()):
            if cut <= size and price + best[size-cut] > best[size]:
                best[size], first[size] = price + best[size-cut], cut
    remaining, cuts = length, []
    while first[remaining]:
        cut = first[remaining]
        cuts.append(cut)
        remaining -= cut
    return {"value": best[length], "cuts": cuts, "unused": remaining}
