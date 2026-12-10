"""Concrete flight types and their assignment-specific rules."""

from dataclasses import dataclass
from typing import ClassVar

from .base import Flight


@dataclass(frozen=True, slots=True)
class DomesticFlight(Flight):
    MAX_LOAD: ClassVar[float] = 180
    CO2_FACTOR: ClassVar[float] = 0.15
    ON_TIME_LIMIT_MIN: ClassVar[float] = 15

    def __post_init__(self) -> None:
        super(DomesticFlight, self).__post_init__()
        if self.load > self.MAX_LOAD:
            raise ValueError(f"domestic passenger load exceeds {self.MAX_LOAD}")

    def co2_kg(self) -> float:
        return self.load * self.distance_km * self.CO2_FACTOR

    def is_on_time(self) -> bool:
        return self.delay_min <= self.ON_TIME_LIMIT_MIN


@dataclass(frozen=True, slots=True)
class InternationalFlight(Flight):
    MAX_LOAD: ClassVar[float] = 220
    CO2_FACTOR: ClassVar[float] = 0.11
    ON_TIME_LIMIT_MIN: ClassVar[float] = 15

    def __post_init__(self) -> None:
        super(InternationalFlight, self).__post_init__()
        if self.load > self.MAX_LOAD:
            raise ValueError(f"international passenger load exceeds {self.MAX_LOAD}")

    def co2_kg(self) -> float:
        return self.load * self.distance_km * self.CO2_FACTOR

    def is_on_time(self) -> bool:
        return self.delay_min <= self.ON_TIME_LIMIT_MIN


@dataclass(frozen=True, slots=True)
class CargoFlight(Flight):
    MAX_LOAD: ClassVar[float] = 100
    CO2_FACTOR: ClassVar[float] = 0.60
    ON_TIME_LIMIT_MIN: ClassVar[float] = 60

    def __post_init__(self) -> None:
        super(CargoFlight, self).__post_init__()
        if self.load > self.MAX_LOAD:
            raise ValueError(f"cargo load exceeds {self.MAX_LOAD} tonnes")

    def co2_kg(self) -> float:
        return self.load * self.distance_km * self.CO2_FACTOR

    def is_on_time(self) -> bool:
        return self.delay_min <= self.ON_TIME_LIMIT_MIN
