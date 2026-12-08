"""Sorts release identifiers by semantic version precedence, including mixed numeric and text prerelease identifiers."""
import re


def analyze(data):
    number = r"(?:0|[1-9][0-9]*)"
    identifier = r"[0-9A-Za-z-]+"
    pattern = rf"({number})[.]({number})[.]({number})(?:-({identifier}(?:[.]{identifier})*))?(?:[+]{identifier}(?:[.]{identifier})*)?"
    def precedence(version):
        match = re.fullmatch(pattern, version)
        if not match:
            raise ValueError("invalid version")
        major, minor, patch, pre = match.groups()
        parts = []
        for item in pre.split(".") if pre is not None else []:
            if item.isdigit() and item != str(int(item)):
                raise ValueError("invalid prerelease number")
            parts.append((0, int(item)) if item.isdigit() else (1, item))
        return int(major), int(minor), int(patch), pre is None, parts
    return sorted(data["versions"], key=precedence)
