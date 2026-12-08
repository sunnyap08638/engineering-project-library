"""Resolves escaped JSON Pointer paths across arrays and objects and reports missing paths individually."""
import re


def analyze(data):
    def resolve(pointer):
        value = data["document"]
        if pointer == "":
            return value
        if not pointer.startswith("/") or re.search(r"~(?![01])", pointer):
            raise ValueError("invalid pointer")
        for part in pointer[1:].split("/"):
            token = part.replace("~1", "/").replace("~0", "~")
            if isinstance(value, list) and re.fullmatch(r"0|[1-9][0-9]*", token):
                value = value[int(token)]
            elif isinstance(value, dict):
                value = value[token]
            else:
                raise KeyError(token)
        return value
    results = []
    for pointer in data["pointers"]:
        try:
            results.append({"pointer": pointer, "value": resolve(pointer)})
        except (KeyError, IndexError):
            results.append({"pointer": pointer, "missing": True})
    return results
