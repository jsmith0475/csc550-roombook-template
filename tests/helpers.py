"""Helpers for writing time-based tests (Session 12).

Tests always pass `now=` so they give the same answer on any day.
"""

from datetime import datetime, timedelta

NOW = datetime(2027, 3, 1, 7, 0)   # a fixed "current time": 7 AM, Mon Mar 1, 2027


def at(day, hour, minute=0):
    """A time `day` days after NOW's date, at hour:minute. at(1, 10) is Mar 2 at 10:00."""
    return datetime(NOW.year, NOW.month, NOW.day, hour, minute) + timedelta(days=day)
