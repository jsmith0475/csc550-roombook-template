"""Database setup for RoomBook (SQLite). Provided; you shouldn't need to change it.

Use Store(":memory:") in tests and Store("roombook.db") in the app.
Datetimes are stored as ISO 8601 text, for example "2027-03-01T09:30:00".
"""

import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS rooms (
    room_id   TEXT PRIMARY KEY,
    name      TEXT NOT NULL,
    capacity  INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS reservations (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    room_id   TEXT NOT NULL REFERENCES rooms(room_id),
    user      TEXT NOT NULL,
    start     TEXT NOT NULL,
    end       TEXT NOT NULL,
    status    TEXT NOT NULL DEFAULT 'booked'
);
CREATE TABLE IF NOT EXISTS closures (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    room_id   TEXT NOT NULL REFERENCES rooms(room_id),
    start     TEXT NOT NULL,
    end       TEXT NOT NULL,
    closed_by TEXT NOT NULL
);
"""


class Store:
    """A connection to the RoomBook database, with the tables created."""

    def __init__(self, path=":memory:"):
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript(SCHEMA)
        self.conn.commit()

    def count_rooms(self):
        """An example of a safe query: values go in as parameters, never pasted
        into the SQL text. Follow this pattern in service.py."""
        row = self.conn.execute("SELECT COUNT(*) AS n FROM rooms WHERE capacity >= ?", (0,)).fetchone()
        return row["n"]

    def close(self):
        self.conn.close()
