"""Run the project with a JSON file or the included example."""
import json
import sys
from pathlib import Path
from project import analyze

if __name__ == "__main__":
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("example.json")
    print(json.dumps(analyze(json.loads(source.read_text())), indent=2))
