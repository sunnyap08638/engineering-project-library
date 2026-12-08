"""Ranks documents using token frequency and smoothed inverse document frequency for query terms."""
from collections import Counter
from math import log
import re


def analyze(data):
    def tokens(text):
        return re.findall(r"\w+", text.casefold())
    docs = {name: Counter(tokens(text)) for name,text in data["documents"].items()}
    terms = set(tokens(data["query"]))
    weights = {term: log((1+len(docs))/(1+sum(term in doc for doc in docs.values())))+1 for term in terms}
    scores = []
    for name, doc in docs.items():
        size = sum(doc.values())
        score = sum(doc[t]*weights[t] for t in sorted(terms))/size if size else 0
        if score > 0:
            scores.append((-score,name))
    return [name for _,name in sorted(scores)]
