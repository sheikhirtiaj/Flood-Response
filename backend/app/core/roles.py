"""Canonical application roles."""
from enum import Enum


class UserRole(str, Enum):
    RESIDENT = "resident"
    VOLUNTEER = "volunteer"
    ADMIN = "admin"
