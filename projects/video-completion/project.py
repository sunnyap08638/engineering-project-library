"""Run the bundled analytical query against an in-memory SQLite database."""
import json
import math
import sqlite3
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCHEMA = json.loads((ROOT / "schema.json").read_text())


def analyze(data):
    if not isinstance(data, dict) or set(data) != set(SCHEMA):
        raise ValueError("supply exactly the tables listed in schema.json")
    with closing(sqlite3.connect(":memory:")) as db:
        db.row_factory = sqlite3.Row
        for table, fields in SCHEMA.items():
            definitions = ", ".join(f'"{key}" {kind}' for key, kind in fields.items())
            db.execute(f'CREATE TABLE "{table}" ({definitions})')
            params = ", ".join("?" for _ in fields)
            if not isinstance(data[table], list):
                raise ValueError(f"{table} must contain a list of records")
            for row in data[table]:
                if not isinstance(row, dict) or set(row) != set(fields):
                    raise ValueError(f"incorrect columns in {table}")
                for key, kind in fields.items():
                    value = row[key]
                    valid = (type(value) is str if kind == "TEXT" else
                             type(value) is int if kind == "INTEGER" else
                             type(value) in (int, float) and math.isfinite(value))
                    if not valid:
                        raise ValueError(f"invalid {kind} in {table}.{key}")
                db.execute(f'INSERT INTO "{table}" VALUES ({params})', [row[k] for k in fields])
        validation = ROOT / "validate.sql"
        if validation.is_file():
            issue = db.execute(validation.read_text()).fetchone()
            if issue is not None:
                raise ValueError(issue[0])
        return [dict(row) for row in db.execute((ROOT / "query.sql").read_text())]
