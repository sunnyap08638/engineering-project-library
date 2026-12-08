"""Sessionize event time in SQLite with window functions."""
import sqlite3
from contextlib import closing


def analyze(data):
    gap = data["gap_seconds"]
    if type(gap) is not int or gap <= 0:
        raise ValueError("gap_seconds must be a positive integer")
    rows = [(e["user"], e["at"]) for e in data["events"]]
    if any(not isinstance(user, str) or type(at) is not int for user, at in rows):
        raise ValueError("events need a user and integer timestamp")
    with closing(sqlite3.connect(":memory:")) as db:
        db.row_factory = sqlite3.Row
        db.execute("CREATE TABLE events (user TEXT, at INTEGER)")
        db.executemany("INSERT INTO events VALUES (?, ?)", rows)
        query = """
            WITH previous AS (
                SELECT rowid AS id, user, at,
                       LAG(at) OVER (PARTITION BY user ORDER BY at, rowid) AS prev
                FROM events
            ), labeled AS (
                SELECT *, SUM(CASE WHEN prev IS NULL OR at - prev > ? THEN 1 ELSE 0 END)
                    OVER (PARTITION BY user ORDER BY at, id ROWS UNBOUNDED PRECEDING) AS session
                FROM previous
            )
            SELECT user, session, MIN(at) AS start, MAX(at) AS end, COUNT(*) AS events
            FROM labeled GROUP BY user, session ORDER BY user, session
        """
        return [dict(row) for row in db.execute(query, (gap,))]
