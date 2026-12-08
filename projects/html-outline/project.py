"""Extracts document headings, normalizes nested text and flags skipped heading levels."""
from html.parser import HTMLParser


def analyze(data):
    class Outline(HTMLParser):
        def __init__(self):
            super().__init__()
            self.rows, self.parts, self.level, self.previous = [], [], 0, 0
        def handle_starttag(self, tag, attrs):
            if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
                self.level, self.parts = int(tag[1]), []
        def handle_data(self, text):
            if self.level:
                self.parts.append(text)
        def handle_endtag(self, tag):
            if self.level and tag == "h" + str(self.level):
                self.rows.append({"level": self.level, "text": " ".join("".join(self.parts).split()),
                                  "skipped": self.level > self.previous+1})
                self.previous, self.level = self.level, 0
    parser = Outline()
    parser.feed(data["html"])
    parser.close()
    return parser.rows
