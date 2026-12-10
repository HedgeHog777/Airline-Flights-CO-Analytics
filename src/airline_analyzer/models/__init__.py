"""Domain models for airline flights."""

from .base import Flight
from .flights import CargoFlight, DomesticFlight, InternationalFlight
from .factory import FlightFactory

__all__ = [
    "Flight",
    "DomesticFlight",
    "InternationalFlight",
    "CargoFlight",
    "FlightFactory",
]
