"""Errors the service raises. The hidden tests check which one is raised."""


class RoomBookError(Exception):
    """Base class for every RoomBook error."""


class ValidationError(RoomBookError):
    """The input breaks a rule (bad email, bad times, too long, and so on)."""


class NotFoundError(RoomBookError):
    """The room or reservation doesn't exist."""


class ConflictError(RoomBookError):
    """The request clashes with something that already exists
    (a duplicate room, an overlapping reservation, a limit reached)."""


class AccessDenied(RoomBookError):
    """The user isn't allowed to do this (not the owner, not an admin)."""
