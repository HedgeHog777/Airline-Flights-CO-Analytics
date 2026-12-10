"""Abstract base class shared by all flight types."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import date
from math import isfinite


@dataclass(frozen=True, slots=True)
class Flight(ABC):
    flight_no: str
    origin: str
    destination: str
    flight_date: date
    distance_km: float
    load: float
    delay_min: float

    def __post_init__(self) -> None:
        if not self.flight_no.strip():
            raise ValueError("flight_no must not be empty")
        if not self.origin.strip() or not self.destination.strip():
            raise ValueError("origin and destination must not be empty")
        if self.origin.strip().upper() == self.destination.strip().upper():
            raise ValueError("origin and destination must be different")
        for field_name in ("distance_km", "load", "delay_min"):
            value = getattr(self, field_name)
            if not isfinite(float(value)):
                raise ValueError(f"{field_name} must be a finite number")
        if self.distance_km <= 0:
            raise ValueError("distance_km must be greater than zero")
        if self.load < 0:
            raise ValueError("load must not be negative")

    @abstractmethod
    def co2_kg(self) -> float:
        """Return estimated CO2 emissions for this flight."""

    @abstractmethod
    def is_on_time(self) -> bool:
        """Return whether this flight meets its punctuality threshold."""
