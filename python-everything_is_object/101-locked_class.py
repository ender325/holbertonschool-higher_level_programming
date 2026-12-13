#!/usr/bin/python3
"""Class that only allows the instance attribute first_name."""


class LockedClass:
    """Stops the user from creating any attribute except first_name."""
    __slots__ = ["first_name"]
