"""RoomBook service: the rules of the system. This is the file you build.

Every function takes a Store as its first argument and returns plain
dictionaries, so the instructor's hidden tests can check your work.
The exact contract (names, arguments, return values, errors) is in
docs/PROJECT-SPEC.md (one section is added each sprint).
Don't rename these functions.

Room dict:        {"room_id", "name", "capacity"}
Reservation dict: {"id", "room_id", "user", "start", "end", "status"}
  start and end are datetime objects; status is one of
  "booked", "cancelled", "checked_in", "released".
"""

from roombook.errors import (  # noqa: F401  (you'll use these)
    AccessDenied,
    ConflictError,
    NotFoundError,
    ValidationError,
)

OPEN_HOUR = 8      # rooms open at 08:00
CLOSE_HOUR = 22    # and close at 22:00


# ---- Sprint 0 -------------------------------------------------------------

def add_room(store, room_id, name, capacity):
    raise NotImplementedError("Sprint 0")


def list_rooms(store):
    raise NotImplementedError("Sprint 0")


# ---- Sprint 1 -------------------------------------------------------------

def book(store, room_id, user, start, end, now=None):
    raise NotImplementedError("Sprint 1")


def get_reservation(store, res_id):
    raise NotImplementedError("Sprint 1")


# ---- Sprint 2 -------------------------------------------------------------

def my_reservations(store, user, now=None):
    raise NotImplementedError("Sprint 2")


def cancel(store, res_id, user, now=None):
    raise NotImplementedError("Sprint 2")


# ---- Sprint 3 -------------------------------------------------------------

def find_available(store, start, end, min_capacity=1):
    raise NotImplementedError("Sprint 3")


def search_rooms(store, text):
    raise NotImplementedError("Sprint 3")


def close_room(store, room_id, start, end, admin):
    raise NotImplementedError("Sprint 3")


# ---- Sprint 4 -------------------------------------------------------------

def check_in(store, res_id, user, now=None):
    raise NotImplementedError("Sprint 4")


def release_no_shows(store, now=None):
    raise NotImplementedError("Sprint 4")


def utilization(store, room_id, day):
    raise NotImplementedError("Sprint 4")
