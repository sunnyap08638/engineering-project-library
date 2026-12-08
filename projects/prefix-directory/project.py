"""Builds a trie of directory names and returns alphabetical suggestions for a prefix."""


def analyze(data):
    trie = {}
    for name in data["names"]:
        node = trie
        for char in name:
            node = node.setdefault(char, {})
        node[None] = True
    prefix, limit = data["prefix"], data["limit"]
    if type(limit) is not int or limit < 0:
        raise ValueError("invalid limit")
    node = trie
    for char in prefix:
        if char not in node:
            return []
        node = node[char]
    stack, result = [(prefix, node)], []
    while stack and len(result) < limit:
        word, node = stack.pop()
        if None in node:
            result.append(word)
        for char in sorted((key for key in node if key is not None), reverse=True):
            stack.append((word + char, node[char]))
    return result
