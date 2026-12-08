"""Parses JUnit-style XML into passed, failed, errored and skipped case totals with failure names."""
from xml.etree import ElementTree


def analyze(data):
    try:
        root = ElementTree.fromstring(data["xml"])
    except ElementTree.ParseError as exc:
        raise ValueError("invalid XML") from exc
    counts = dict(passed=0, failed=0, errored=0, skipped=0)
    problems = []
    for case in root.iter("testcase"):
        status = "passed"
        for element, label in [("error","errored"), ("failure","failed"), ("skipped","skipped")]:
            if case.find(element) is not None:
                status = label
                break
        counts[status] += 1
        if status in ("failed","errored"):
            problems.append(case.get("name", ""))
    return {"counts": counts, "problems": problems}
