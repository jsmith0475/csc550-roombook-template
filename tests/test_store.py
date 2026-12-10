"""Starter tests. These pass on the template as given.

Run all tests:  python -m pytest
"""

from roombook.store import Store


def test_new_store_has_no_rooms():
    store = Store(":memory:")
    assert store.count_rooms() == 0


def test_store_creates_tables():
    store = Store(":memory:")
    names = {r["name"] for r in store.conn.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table'")}
    assert {"rooms", "reservations", "closures"} <= names
