"""Computes one-vs-rest precision, recall and support per label from multiclass predictions."""
from collections import Counter


def analyze(data):
    actual, predicted = data["actual"], data["predicted"]
    if len(actual) != len(predicted):
        raise ValueError("length mismatch")
    pairs = Counter(zip(actual,predicted))
    gold, guess = Counter(actual), Counter(predicted)
    result = {}
    for label in sorted(gold.keys() | guess.keys()):
        tp = pairs[(label,label)]
        result[label] = {"support": gold[label], "precision": round(tp/guess[label],4) if guess[label] else None,
                         "recall": round(tp/gold[label],4) if gold[label] else None}
    return result
